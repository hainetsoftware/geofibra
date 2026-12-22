/* ==========================================================================
   Geo Fibra — Nearest Infrastructure Lookup (Comune di Collesalvetti)
   Pure client-side geocoding (OSM Nominatim) + geodesic distance calculation
   against window.FTTH_NETWORK_DATA without altering any existing data/logic.
   ========================================================================== */
(function () {
    const COLLESALVETTI_VIEWBOX = '10.30,43.67,10.58,43.50'; // left,top,right,bottom
    const NOMINATIM_URL = 'https://nominatim.openstreetmap.org/search';

    let proximityLayer = null;
    let pickMode = false;
    let lastOrigin = null;

    function toRad(deg) {
        return (deg * Math.PI) / 180;
    }

    function haversineMeters(lat1, lon1, lat2, lon2) {
        const R = 6371000;
        const dLat = toRad(lat2 - lat1);
        const dLon = toRad(lon2 - lon1);
        const a =
            Math.sin(dLat / 2) * Math.sin(dLat / 2) +
            Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) *
            Math.sin(dLon / 2) * Math.sin(dLon / 2);
        return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
    }

    // Distance from point (lat, lon) to segment (lat1, lon1)-(lat2, lon2) in meters
    // plus the closest point on the segment.
    function pointToSegmentDistance(lat, lon, lat1, lon1, lat2, lon2) {
        const cosLat = Math.cos(toRad(lat));
        const mPerLat = 111320;
        const mPerLon = 111320 * cosLat;

        const ax = (lon1 - lon) * mPerLon;
        const ay = (lat1 - lat) * mPerLat;
        const bx = (lon2 - lon) * mPerLon;
        const by = (lat2 - lat) * mPerLat;

        const dx = bx - ax;
        const dy = by - ay;
        const lenSq = dx * dx + dy * dy;

        let t = 0;
        if (lenSq > 0) {
            t = Math.max(0, Math.min(1, -(ax * dx + ay * dy) / lenSq));
        }

        const cx = ax + t * dx;
        const cy = ay + t * dy;
        const dist = Math.hypot(cx, cy);
        const closestLat = lat1 + t * (lat2 - lat1);
        const closestLon = lon1 + t * (lon2 - lon1);

        return { distance: dist, lat: closestLat, lon: closestLon };
    }

    function distanceToLineString(lat, lon, coords) {
        let best = { distance: Infinity, lat: coords[0][1], lon: coords[0][0] };
        for (let i = 0; i < coords.length - 1; i++) {
            const [lon1, lat1] = coords[i];
            const [lon2, lat2] = coords[i + 1];
            const res = pointToSegmentDistance(lat, lon, lat1, lon1, lat2, lon2);
            if (res.distance < best.distance) best = res;
        }
        return best;
    }

    function pointInRing(lat, lon, ring) {
        let inside = false;
        for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
            const [xi, yi] = ring[i]; // lon, lat
            const [xj, yj] = ring[j];
            const intersect =
                (yi > lat) !== (yj > lat) &&
                lon < ((xj - xi) * (lat - yi)) / (yj - yi + 1e-12) + xi;
            if (intersect) inside = !inside;
        }
        return inside;
    }

    function pointInPolygonGeometry(lat, lon, geometry) {
        if (!geometry) return false;
        if (geometry.type === 'Polygon') {
            return pointInRing(lat, lon, geometry.coordinates[0]);
        }
        if (geometry.type === 'MultiPolygon') {
            return geometry.coordinates.some((poly) => pointInRing(lat, lon, poly[0]));
        }
        return false;
    }

    function formatDistance(meters) {
        if (!Number.isFinite(meters)) return '–';
        if (meters < 1000) return Math.round(meters) + ' m';
        return (meters / 1000).toFixed(2).replace('.', ',') + ' km';
    }

    function isInsideCollesalvetti(item) {
        const addr = item.address || {};
        const fields = [
            addr.municipality,
            addr.town,
            addr.village,
            addr.city,
            addr.hamlet,
            item.display_name,
        ]
            .filter(Boolean)
            .join(' ')
            .toLowerCase();
        return fields.includes('collesalvetti') ||
            ['stagno', 'vicarello', 'guasticce', 'nugola', 'parrana', 'crespina'].some((f) =>
                fields.includes(f) && fields.includes('livorno')
            );
    }

    function computeNearest(lat, lon) {
        const features = (window.FTTH_NETWORK_DATA && window.FTTH_NETWORK_DATA.features) || [];
        const groups = {
            arlo: [],
            arl: [],
            centrali: [],
            tratte: [],
            pozzetti: [],
        };
        const coverage = {
            ok: [],
            industrial: [],
            no: [],
        };

        for (const feature of features) {
            const props = feature.properties || {};
            const geom = feature.geometry;
            if (!geom) continue;
            const cat = props.category || '';

            if (geom.type === 'Point') {
                const [fLon, fLat] = geom.coordinates;
                const d = haversineMeters(lat, lon, fLat, fLon);
                const entry = { feature, distance: d, lat: fLat, lon: fLon };
                if (cat === 'arlo') groups.arlo.push(entry);
                else if (cat === 'arl') groups.arl.push(entry);
                else if (cat.startsWith('centrale_')) groups.centrali.push(entry);
                else if (cat === 'legacy_manhole') groups.pozzetti.push(entry);
            } else if (geom.type === 'LineString' && Array.isArray(geom.coordinates) && geom.coordinates.length > 1) {
                const best = distanceToLineString(lat, lon, geom.coordinates);
                groups.tratte.push({ feature, distance: best.distance, lat: best.lat, lon: best.lon });
            } else if (geom.type === 'Polygon' || geom.type === 'MultiPolygon') {
                if (pointInPolygonGeometry(lat, lon, geom)) {
                    if (cat === 'copertura_ok') coverage.ok.push(feature);
                    else if (cat === 'zona_industriale') coverage.industrial.push(feature);
                    else if (cat === 'copertura_no') coverage.no.push(feature);
                }
            }
        }

        const sortByDist = (arr) => arr.sort((a, b) => a.distance - b.distance);
        sortByDist(groups.arlo);
        sortByDist(groups.arl);
        sortByDist(groups.centrali);
        sortByDist(groups.tratte);
        sortByDist(groups.pozzetti);

        return {
            coverage,
            arlo: groups.arlo.slice(0, 2),
            arl: groups.arl.slice(0, 1),
            centrali: groups.centrali.slice(0, 1),
            tratte: groups.tratte.slice(0, 2),
            pozzetti: groups.pozzetti.slice(0, 1),
        };
    }

    function ensureLayer() {
        if (!window.map) return null;
        if (!proximityLayer) {
            proximityLayer = L.layerGroup().addTo(window.map);
        }
        return proximityLayer;
    }

    function clearOverlay() {
        if (proximityLayer) proximityLayer.clearLayers();
    }

    function drawOverlay(lat, lon, label, result) {
        const layer = ensureLayer();
        if (!layer) return;
        layer.clearLayers();

        // Connector line to nearest ARLO (non-interactive to respect map click priority)
        if (result.arlo.length > 0) {
            const nearestArlo = result.arlo[0];
            L.polyline(
                [
                    [lat, lon],
                    [nearestArlo.lat, nearestArlo.lon],
                ],
                {
                    color: '#38bdf8',
                    weight: 2.2,
                    dashArray: '6 6',
                    opacity: 0.9,
                    interactive: false,
                }
            ).addTo(layer);
        }

        // Connector line to nearest trench if closer than nearest ARLO
        if (
            result.tratte.length > 0 &&
            (result.arlo.length === 0 || result.tratte[0].distance < result.arlo[0].distance)
        ) {
            const nearestLine = result.tratte[0];
            L.polyline(
                [
                    [lat, lon],
                    [nearestLine.lat, nearestLine.lon],
                ],
                {
                    color: '#34d399',
                    weight: 2,
                    dashArray: '3 5',
                    opacity: 0.85,
                    interactive: false,
                }
            ).addTo(layer);
        }

        const pinIcon = L.divIcon({
            className: 'proximity-pin-icon',
            html: '<span class="proximity-pin" aria-hidden="true"></span>',
            iconSize: [20, 20],
            iconAnchor: [10, 10],
        });

        L.marker([lat, lon], { icon: pinIcon, zIndexOffset: 900 })
            .bindTooltip(label, { direction: 'top', offset: [0, -10] })
            .addTo(layer);

        // Fit smoothly to address + nearest ARLO
        const points = [[lat, lon]];
        if (result.arlo.length > 0) points.push([result.arlo[0].lat, result.arlo[0].lon]);
        if (points.length === 2) {
            window.map.fitBounds(L.latLngBounds(points), { padding: [70, 70], maxZoom: 17 });
        } else {
            window.map.setView([lat, lon], 16);
        }
    }

    function createEl(tag, className, text) {
        const el = document.createElement(tag);
        if (className) el.className = className;
        if (text !== undefined && text !== null) el.textContent = String(text);
        return el;
    }

    function renderResultCard(title, swatchColor, items) {
        if (!items.length) return null;
        const card = createEl('section', 'proximity-card');
        const heading = createEl('h3');
        if (swatchColor) {
            const sw = createEl('span', 'map-swatch');
            sw.style.setProperty('--swatch', swatchColor);
            sw.setAttribute('aria-hidden', 'true');
            heading.appendChild(sw);
        }
        heading.appendChild(document.createTextNode(title));
        card.appendChild(heading);

        const list = createEl('div', 'proximity-list');
        for (const item of items) {
            const props = item.feature.properties || {};
            const btn = createEl('button', 'proximity-item');
            btn.type = 'button';

            const top = createEl('div', 'proximity-item-top');
            const name = createEl('span', 'proximity-item-name', props.name || 'Elemento');
            const dist = createEl('span', 'proximity-dist', formatDistance(item.distance));
            top.append(name, dist);

            const metaParts = [];
            if (props.frazione) metaParts.push(props.frazione);
            if (props.status_label) metaParts.push(props.status_label);
            if (props.wholesale && props.wholesale.element_id) {
                metaParts.push(
                    props.wholesale.element_id +
                    (props.wholesale.status ? ' · ' + props.wholesale.status : '')
                );
            }
            const meta = createEl('div', 'proximity-item-meta', metaParts.join(' · ') || 'Vedi dettagli sulla mappa');
            btn.append(top, meta);

            btn.addEventListener('click', () => {
                if (typeof window.selectMapFeature === 'function') {
                    window.selectMapFeature(item.feature, true);
                }
            });

            list.appendChild(btn);
        }
        card.appendChild(list);
        return card;
    }

    function renderResults(lat, lon, label, result) {
        const container = document.getElementById('proximity-results');
        if (!container) return;
        container.replaceChildren();

        // Origin & Coverage summary card
        const summary = createEl('section', 'proximity-card proximity-summary');
        const labelEl = createEl('div', 'proximity-origin-label', label);
        const coordsEl = createEl(
            'div',
            'proximity-origin-coords mono',
            lat.toFixed(5) + ', ' + lon.toFixed(5)
        );

        let covText = 'Fuori dai perimetri rilevati';
        let covTone = 'neutral';
        if (result.coverage.ok.length > 0) {
            covText = 'Area coperta FTTH';
            covTone = 'ok';
        } else if (result.coverage.industrial.length > 0) {
            const zName = result.coverage.industrial[0].properties.name || 'Zona Industriale';
            covText = 'Zona Industriale B2B · ' + zName;
            covTone = 'neutral';
        } else if (result.coverage.no.length > 0) {
            covText = 'Area attualmente non coperta';
            covTone = 'warn';
        }

        const badge = createEl('span', 'proximity-badge ' + covTone, covText);
        summary.append(labelEl, coordsEl, badge);
        container.appendChild(summary);

        const sections = [
            renderResultCard('Armadio fibra (ARLO) più vicino', '#2563eb', result.arlo),
            renderResultCard('Tratta FTTH / Cantiere più vicina', '#00796b', result.tratte),
            renderResultCard('Armadio rame (ARL) più vicino', '#111827', result.arl),
            renderResultCard('Centrale TLC più vicina', '#6b7280', result.centrali),
            renderResultCard('Pozzetto SIP/Telecom più vicino', '#64748b', result.pozzetti),
        ];

        for (const sec of sections) {
            if (sec) container.appendChild(sec);
        }

        const clearBtn = createEl('button', 'ui-button proximity-clear-btn', 'Rimuovi puntina dalla mappa');
        clearBtn.type = 'button';
        clearBtn.addEventListener('click', () => {
            clearOverlay();
            lastOrigin = null;
            container.replaceChildren();
            setStatus('Inserisci un indirizzo oppure clicca un punto sulla mappa.');
        });
        container.appendChild(clearBtn);
    }

    function setStatus(message, isError = false) {
        const status = document.getElementById('proximity-status');
        if (!status) return;
        status.textContent = message;
        status.classList.toggle('is-error', isError);
    }

    function analyzePoint(lat, lon, label) {
        lastOrigin = { lat, lon, label };
        const result = computeNearest(lat, lon);
        drawOverlay(lat, lon, label, result);
        renderResults(lat, lon, label, result);
        setStatus('Distanze calcolate in linea d’aria dal punto selezionato.');
    }

    async function geocodeAddress(query) {
        const clean = query.trim();
        if (!clean) {
            setStatus('Inserisci una via o un indirizzo di Collesalvetti.', true);
            return;
        }
        setStatus('Ricerca indirizzo in corso…');
        const q = /collesalvetti/i.test(clean) ? clean : clean + ', Collesalvetti';
        const url =
            NOMINATIM_URL +
            '?format=jsonv2&limit=5&countrycodes=it&addressdetails=1' +
            '&viewbox=' + COLLESALVETTI_VIEWBOX +
            '&bounded=1&q=' + encodeURIComponent(q);

        try {
            const response = await fetch(url, {
                headers: { 'Accept-Language': 'it' },
            });
            if (!response.ok) throw new Error('HTTP ' + response.status);
            const data = await response.json();
            const localMatches = Array.isArray(data) ? data.filter(isInsideCollesalvetti) : [];
            const chosen = localMatches[0] || (Array.isArray(data) ? data[0] : null);

            if (!chosen) {
                setStatus('Indirizzo non trovato a Collesalvetti. Prova senza civico oppure usa «Punto su mappa».', true);
                return;
            }

            const lat = Number.parseFloat(chosen.lat);
            const lon = Number.parseFloat(chosen.lon);
            const shortName = chosen.display_name
                .split(',')
                .slice(0, 3)
                .map((s) => s.trim())
                .join(', ');

            analyzePoint(lat, lon, shortName);
        } catch (err) {
            console.error('Errore geocodifica indirizzo:', err);
            setStatus('Impossibile contattare il servizio di geocodifica. Usa «Punto su mappa».', true);
        }
    }

    function setPickMode(enabled) {
        pickMode = enabled;
        const btn = document.getElementById('proximity-pick-map');
        if (btn) {
            btn.setAttribute('aria-pressed', String(enabled));
            btn.textContent = enabled ? 'Clicca sulla mappa… (Annulla)' : 'Punto su mappa';
        }
        const mapEl = document.getElementById('map');
        if (mapEl) mapEl.classList.toggle('is-picking-point', enabled);
        if (enabled) {
            setStatus('Clicca in un punto qualsiasi del Comune di Collesalvetti sulla mappa.');
        } else if (!lastOrigin) {
            setStatus('Inserisci un indirizzo oppure clicca un punto sulla mappa.');
        }
    }

    function initProximity() {
        const openBtns = document.querySelectorAll('[data-open-proximity]');
        const form = document.getElementById('proximity-form');
        const input = document.getElementById('proximity-address-input');
        const pickBtn = document.getElementById('proximity-pick-map');
        const exampleBtns = document.querySelectorAll('[data-proximity-example]');

        if (!form || !input) return;

        openBtns.forEach((btn) => {
            btn.addEventListener('click', () => {
                if (typeof window.showSidebarView === 'function') {
                    window.showSidebarView('proximity-panel');
                }
                input.focus();
            });
        });

        form.addEventListener('submit', (e) => {
            e.preventDefault();
            setPickMode(false);
            void geocodeAddress(input.value);
        });

        exampleBtns.forEach((btn) => {
            btn.addEventListener('click', () => {
                const value = btn.getAttribute('data-proximity-example') || '';
                input.value = value;
                setPickMode(false);
                void geocodeAddress(value);
            });
        });

        if (pickBtn) {
            pickBtn.addEventListener('click', () => {
                setPickMode(!pickMode);
            });
        }

        if (window.map) {
            window.map.on('click', (e) => {
                if (!pickMode) return;
                setPickMode(false);
                analyzePoint(e.latlng.lat, e.latlng.lng, 'Punto selezionato su mappa');
            });
        }
    }

    window.initProximity = initProximity;
})();
