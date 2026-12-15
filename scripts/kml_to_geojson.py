#!/usr/bin/env python3
"""
kml_to_geojson.py - Parser KML e generatore GeoJSON / data.js per la rete FTTH di Collesalvetti.
Supporta Snapshot 8 (rilievi del 20/11/2026), calcolo distanze Haversine, aree poligonali,
metadati ordinanze comunali e tag di stato/tracciamento standardizzati.
"""

import argparse
import csv
from datetime import datetime
from pathlib import Path
import xml.etree.ElementTree as ET
import json
import re
import math
import os

SNAPSHOT_DATES = {
    4: "2026-10-11",
    5: "2026-10-17",
    6: "2026-11-05",
    7: "2026-11-05",
    8: "2026-11-20",
    9: "2026-12-05",
    10: "2026-12-15",
}
LATEST_KML = "data/kml_snapshots/FTTH Collesalvetti_Snapshot10.kml"
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
WHOLESALE_REPORTS = {
    6: "ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261102.csv",
    7: "ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261102.csv",
    8: "ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261116.csv",
    9: "ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261123.csv",
    10: "ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261214.csv",
}
ORDINANCE_ARCHIVE = DATA_DIR / "ordinanze/ordinanze.json"
COLLESALVETTI_CANTIERE_2 = "cantiere 2 prog. esecutiva"
VIA_ROMA_ARLO = "0667475FB04339508B70"
VICARELLO_MAXI_ARLO = "0183371C5543A05D6F10"
VICARELLO_FEEDER_LINK = "0F7AC2521E43A0A470E7"
ESTRACOM_UNVERIFIED_ID = "0F1692BEA143B13B0348"
ASPHALT_RESTORED_IDS = {
    "0D01C4A3D9419D77F4F8",
    "08DB97EDC341BFC840B3",
    "02172672CE42615EB699",
    "0DE7916F26423746716E",
    "0AFA98819242FB416540",
}
LOWER_VALICO_ROUTE = "0DE7916F26423746716E"
COLLESALVETTI_CANTIERE_2_DONE_IDS = {
    LOWER_VALICO_ROUTE,
    "031048DE5942FB3FB694",
    "0AFA98819242FB416540",
    "00FDE72DB8435E807A3F",
    "070431457A435E825D6A",
}
VICARELLO_REEL_IDS = {"074AC561CE43777818A4", "08FD5A6F0D4377787C4F"}
CANTIERE_2_SURVEY = (
    "Survey 05/11/2026: Road spray paint markings and staged industrial Fender microduct reels "
    "already observed on-site. Tied to Municipal Ordinance PM n. 118/2026 (Aut. 28/2026), "
    "operative 16/11/2026 - 04/12/2026."
)

# Le associazioni ai placemark derivano dal rilievo locale. Il CSV censisce i CRO.
WHOLESALE_ELEMENTS = {
    "01D156648742616017BB": "LIVOITA0061",  # ARLO rotatoria Via Roma / Via Nenni
    "0D01C4A3D9419D77F4F8": "LIVOITA0061",  # Tratta secondaria Cantiere 1
    "08DB97EDC341BFC840B3": "LIVOITA0061",  # Tratta secondaria Cantiere 1
    "0A2895209441C56CED8C": "LIVOITA0060",  # S [27] ARLO
    "073CCE441A419DEDF933": "LIVOITA005Y",  # S [28] ARLO
    "01D91831AC4261623108": "LIVOITA005X",  # ARLO presso S [04] ARL
    "0F1AE3268141C0558FB7": "LIVOITA005Z",  # Scuole
    "03A16F4CC141C0599BFE": "LIVOITA005Z",  # Sanità
    "0183371C5543A05D6F10": "LIVOITA0065",  # Vicarello Maxi ARLO 384 (Case Rosa)
}
WHOLESALE_CENTRALS = {"58601M": "Collesalvetti", "58602A": "Stagno"}
ROLLOUT = {
    "LIVOITA0061": {
        "status": "in_vendibilita_imminente",
        "streets": ["Via del Valico a Pisa", "Via Peppino Impastato", "Via di Cerretello"],
        "operators_reported": 24,
    },
    "LIVOITA0060": {
        "status": "in_vendibilita_imminente",
        "streets": ["Via Curiel", "Via Gobetti", "Via Dante Alighieri"],
        "reported_active_address": "Via Curiel 19",
    },
}


def load_wholesale(filename):
    records = {}
    with (DATA_DIR / "wholesale" / filename).open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source, delimiter=";"):
            element_id = row["ID_ELEMENTO"]
            if row["COMUNE"] != "COLLESALVETTI" or row["TIPO"] != "CRO":
                continue
            status = row["STATO"]
            available = row["DATA_DISPONIBILITA"]
            if element_id in records or status not in {"ATTIVO", "PIANIFICATO"}:
                raise ValueError(f"Record CRO duplicato o stato sconosciuto: {element_id}")
            acl = row["CODICE_ACL"]
            records[element_id] = {
                "element_id": element_id,
                "acl": acl,
                "central_office": WHOLESALE_CENTRALS[acl],
                "status": status,
                "availability_date": datetime.strptime(available, "%Y%m%d").date().isoformat() if available else None,
            }
    return records

def haversine(coord1, coord2):
    lon1, lat1 = coord1[0], coord1[1]
    lon2, lat2 = coord2[0], coord2[1]
    R = 6371000
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def polygon_area_m2(coords):
    if len(coords) < 3:
        return 0
    R = 6371000
    area = 0.0
    for i in range(len(coords)):
        j = (i + 1) % len(coords)
        xi = math.radians(coords[i][0])
        yi = math.radians(coords[i][1])
        xj = math.radians(coords[j][0])
        yj = math.radians(coords[j][1])
        area += (xj - xi) * (2 + math.sin(yi) + math.sin(yj))
    area = abs(area * R * R / 2.0)
    return area

def clean_html(text):
    if not text:
        return ""
    text = text.replace("&nbsp;", " ")
    text = re.sub(r'<div>', '\n', text)
    text = re.sub(r'<br\s*/?>', '\n', text)
    text = re.sub(r'<[^>]+>', '', text)
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    return "\n".join(lines)

def extract_kml_styles(root, ns):
    styles = {}
    for cs in root.findall(".//gx:CascadingStyle", ns):
        cid = cs.get("{http://www.opengis.net/kml/2.2}id") or cs.get("id") or cs.get("kml:id")
        ls = cs.find(".//kml:LineStyle", ns)
        l_color = ls.find("kml:color", ns).text.strip() if ls is not None and ls.find("kml:color", ns) is not None else None
        styles[cid] = {"line_color": l_color}
    for sm in root.findall(".//kml:StyleMap", ns):
        smid = sm.get("{http://www.opengis.net/kml/2.2}id") or sm.get("id") or sm.get("kml:id")
        pairs = {}
        for p in sm.findall("kml:Pair", ns):
            key = p.find("kml:key", ns).text if p.find("kml:key", ns) is not None else ""
            url = p.find("kml:styleUrl", ns).text if p.find("kml:styleUrl", ns) is not None else ""
            pairs[key] = url
        styles[smid] = {"pairs": pairs}
    return styles

def categorize(name, geom_type, desc):
    n = name.strip()
    nl = n.lower()
    dl = desc.lower() if desc else ""
    
    frazione = "Altro"
    if n.startswith("C ") or "collesalvetti" in nl or "la chiusa" in nl:
        frazione = "Collesalvetti"
    elif n.startswith("V ") or "vicarello" in nl:
        frazione = "Vicarello"
    elif n.startswith("S ") or "stagno" in nl:
        frazione = "Stagno"
    elif n.startswith("G ") or "guasticce" in nl or "ex c.m.f." in nl:
        frazione = "Guasticce"
    elif "aiaccia" in nl or "aiaccia" in dl or "umbria" in nl or "umbria" in dl:
        frazione = "Stagno"

    category = "altro"
    icon = "box"
    color = "#888888"

    if "centrale comunale" in nl:
        category = "centrale_comunale"
        icon = "building-tower"
        color = "#e60000"
        frazione = "Collesalvetti"
    elif "centrale feeder" in nl:
        category = "centrale_feeder"
        icon = "building-tower"
        color = "#b22222"
        frazione = "Altro"
    elif "centrale di frazione" in nl:
        category = "centrale_frazione"
        icon = "building-small"
        color = "#ff6600"
    elif "ultimo tratto" in nl and "arlo" in nl:
        category = "cantiere_eseguito"
        icon = "fiber-cable"
        color = "#388e3c"
        frazione = "Vicarello"
    elif "arlo" in nl:
        category = "arlo"
        icon = "optical-cabinet"
        color = "#00f0ff"
    elif "arl" in nl:
        category = "arl"
        icon = "copper-cabinet"
        color = "#ff3366"
    elif nl in ("coppia di fibre", "coppie di fibre") and geom_type == "Point":
        category = "materials_depot"
        icon = "cable-reel"
        color = "#f59e0b"
        frazione = "Collesalvetti"
    elif "pozzetto sip" in nl or "pozzetto telecom" in nl:
        category = "legacy_manhole"
        icon = "manhole"
        color = "#64748b"
        frazione = "Vicarello"
    elif "dorsale interna case rosa" in nl:
        category = "internal_backbone_prep"
        icon = "fiber-cable"
        color = "#8b5cf6"
        frazione = "Vicarello"
    elif "fibre dal pozzetto ai pte" in nl:
        category = "pte_drop"
        icon = "fiber-cable"
        color = "#bc47ab"
        frazione = "Vicarello"
    elif "corrugati" in nl:
        category = "infrastruttura"
        icon = "conduit"
        color = "#ffd700"
    elif "scuole" in nl:
        category = "rete_scuole"
        icon = "school"
        color = "#303f9f"  # Sincronizzato con stile KML #ff9f3f30 -> #303f9f
        frazione = "Collesalvetti"
    elif "sanità" in nl or "sanita" in nl:
        category = "rete_sanita"
        icon = "hospital"
        color = "#303f9f"  # Sincronizzato con stile KML #ff9f3f30 -> #303f9f
        frazione = "Collesalvetti"
    elif "infratel" in nl:
        category = "infratel"
        icon = "infratel"
        color = "#ffaa00"
    elif "backbone" in nl:
        category = "tratta_backbone"
        icon = "fiber-cable"
        color = "#9b59b6"
        frazione = "Stagno"
    elif geom_type == "LineString" and (
        nl == COLLESALVETTI_CANTIERE_2 or "cantiere 1 progettazione esecutiva" in nl
    ):
        category = "cantiere_progettazione_esecutiva"
        icon = "traffic-cone"
        color = "#007cf5"
        frazione = "Collesalvetti"
    elif "cantiere 2 eseguito" in nl:
        category = "cantiere_eseguito"
        icon = "traffic-cone"
        color = "#27ae60"
        frazione = "Stagno"
    elif "cantiere 2" in nl:
        category = "cantiere_programmato"
        icon = "traffic-cone"
        color = "#ffd700"  # Oro per Cantiere 2 Stagno in completamento
        frazione = "Stagno"
    elif "cantiere 1 non eseguito" in nl:
        category = "cantiere_non_eseguito"
        icon = "traffic-cone"
        color = "#e67e22"
        frazione = "Collesalvetti"
    elif "cantiere 1 eseguito" in nl or "cantiere 1 aggiunto" in nl:
        category = "cantiere_eseguito"
        icon = "traffic-cone"
        color = "#27ae60"  # Verde per tratte completate
        frazione = "Collesalvetti"
    elif "cantiere 1" in nl:
        category = "cantiere_imminente"
        icon = "traffic-cone"
        color = "#ff8c00"
        frazione = "Collesalvetti"
    elif "cantiere 4 eseguito" in nl:
        category = "cantiere_eseguito"
        icon = "traffic-cone"
        color = "#27ae60"
        frazione = "Stagno"
    elif "cantiere 4" in nl:
        category = "cantiere_programmato"
        icon = "traffic-cone"
        color = "#f39c12"  # Arancio per Cantiere 4 Stagno pianificato
        frazione = "Stagno"
    elif "cantiere 3" in nl:
        category = "cantiere_programmato"
        icon = "traffic-cone"
        color = "#f39c12"  # Arancio per Cantiere 3 Stagno autorizzato
        frazione = "Stagno"
    elif "cantiere" in nl:
        category = "cantiere"
        icon = "traffic-cone"
        color = "#ff8c00"
        if frazione == "Altro":
            frazione = "Collesalvetti"
    elif "tratta stagno" in nl:
        category = "tratta_stagno"
        icon = "fiber-cable"
        color = "#00c3ff"
        frazione = "Stagno"
    elif "zona industriale" in nl and geom_type == "Polygon":
        category = "zona_industriale"
        icon = "polygon-commercial"
        color = "#de37ff"
    elif "z.i." in nl and geom_type == "LineString":
        category = "cantiere_commerciale"
        icon = "traffic-cone"
        color = "#de37ff"
    elif "non coperta" in nl:
        category = "copertura_no"
        icon = "polygon-no"
        color = "#ef4444"
        if frazione == "Altro" and ("stagno" in nl or "095490c3ee4270e4b838" in nl):
            frazione = "Stagno"
    elif "coperta" in nl:
        category = "copertura_ok"
        icon = "polygon-ok"
        color = "#10b981"
        if frazione == "Altro" and ("stagno" in nl or "0f2da583d541c062fa84" in nl):
            frazione = "Stagno"

    return category, frazione, icon, color


def classify_network_segment(category):
    """Map GIS category to one of the 5 network_segment tiers."""
    if category in {"zona_industriale", "cantiere_commerciale"}:
        return "ftth_commercial"
    if category in {"rete_scuole", "rete_sanita"}:
        return "ftth_institutional"
    if category in {"infratel", "tratta_backbone"}:
        return "backbone_transport"
    if category in {
        "centrale_comunale",
        "centrale_frazione",
        "centrale_feeder",
        "arl",
        "legacy_manhole",
        "materials_depot",
        "infrastruttura",
    }:
        return "passive_support"
    return "ftth_residential"

def parse_kml(kml_path):
    match = re.search(r"snapshot(\d+)\.kml$", os.fspath(kml_path), re.I)
    snapshot_number = int(match[1]) if match else None
    snapshot_date = SNAPSHOT_DATES.get(snapshot_number)
    wholesale_source = WHOLESALE_REPORTS.get(snapshot_number)
    wholesale_records = load_wholesale(wholesale_source) if wholesale_source else None
    rollout = json.loads((DATA_DIR / "commercial_availability.json").read_text(encoding="utf-8")) if snapshot_number is not None and snapshot_number >= 8 else None
    tree = ET.parse(kml_path)
    root = tree.getroot()
    ns = {"kml": "http://www.opengis.net/kml/2.2", "gx": "http://www.google.com/kml/ext/2.2"}
    
    kml_styles = extract_kml_styles(root, ns)
    placemarks = root.findall(".//kml:Placemark", ns)
    features = []
    with ORDINANCE_ARCHIVE.open(encoding="utf-8") as archive:
        ordinances = {record["id"]: record for record in json.load(archive)}
    
    for idx, p in enumerate(placemarks):
        pid = p.get("id", f"pm_{idx}")
        name_el = p.find("kml:name", ns)
        name = name_el.text.strip() if name_el is not None and name_el.text else f"Elemento #{idx+1}"
        
        desc_el = p.find("kml:description", ns)
        raw_desc = desc_el.text if desc_el is not None and desc_el.text else ""
        clean_desc = clean_html(raw_desc)
        
        look_at = None
        look_el = p.find("kml:LookAt", ns)
        if look_el is not None:
            look_at = {}
            for tag in ["longitude", "latitude", "altitude", "heading", "tilt", "range"]:
                tel = look_el.find(f"kml:{tag}", ns)
                if tel is not None and tel.text:
                    look_at[tag] = float(tel.text)

        geom = None
        geom_type = None
        length_m = 0
        area_m2 = 0
        
        point_el = p.find("kml:Point", ns)
        line_el = p.find("kml:LineString", ns)
        poly_el = p.find("kml:Polygon", ns)
        
        if point_el is not None:
            geom_type = "Point"
            coords_text = point_el.find("kml:coordinates", ns).text.strip()
            parts = [float(x) for x in coords_text.split(",") if x.strip()]
            lon, lat = parts[0], parts[1]
            ele = parts[2] if len(parts) > 2 else 0
            geom = {
                "type": "Point",
                "coordinates": [lon, lat, ele]
            }
        elif line_el is not None:
            geom_type = "LineString"
            coords_text = line_el.find("kml:coordinates", ns).text.strip()
            pts = []
            for item in coords_text.split():
                if not item.strip(): continue
                parts = [float(x) for x in item.split(",") if x.strip()]
                pts.append([parts[0], parts[1], parts[2] if len(parts) > 2 else 0])
            geom = {
                "type": "LineString",
                "coordinates": pts
            }
            for i in range(len(pts) - 1):
                length_m += haversine(pts[i], pts[i+1])
        elif poly_el is not None:
            geom_type = "Polygon"
            coords_text = poly_el.find(".//kml:LinearRing/kml:coordinates", ns).text.strip()
            pts = []
            for item in coords_text.split():
                if not item.strip(): continue
                parts = [float(x) for x in item.split(",") if x.strip()]
                pts.append([parts[0], parts[1], parts[2] if len(parts) > 2 else 0])
            geom = {
                "type": "Polygon",
                "coordinates": [pts]
            }
            area_m2 = polygon_area_m2(pts)
            
        category, frazione, icon, color = categorize(name, geom_type, clean_desc)
        collesalvetti_c2_done = pid in COLLESALVETTI_CANTIERE_2_DONE_IDS and name == "Cantiere 2 ESEGUITO"
        lower_valico_done = pid == LOWER_VALICO_ROUTE and name == "Cantiere 2 ESEGUITO"
        cantiere_4_survey_done = "cantiere 4" in name.lower() and "20/11: eseguito" in clean_desc.lower()
        if pid in VICARELLO_REEL_IDS:
            frazione = "Vicarello"
        if collesalvetti_c2_done:
            frazione = "Collesalvetti"
        elif cantiere_4_survey_done:
            category = "cantiere_eseguito"

        # Sincronizzazione dinamica dello stile da KML (es. colore LineStyle)
        style_el = p.find("kml:styleUrl", ns)
        # La progettazione esecutiva e i drop/dorsali Vicarello usano la palette della mappa.
        if category not in {"cantiere_progettazione_esecutiva", "pte_drop", "internal_backbone_prep"} and style_el is not None and style_el.text:
            surl = style_el.text.strip().replace("#", "")
            if surl in kml_styles:
                info = kml_styles[surl]
                target_norm = info.get("pairs", {}).get("normal", "").replace("#", "")
                if target_norm in kml_styles and kml_styles[target_norm].get("line_color"):
                    lc = kml_styles[target_norm]["line_color"]
                    if len(lc) == 8:
                        r, g, b = lc[6:8], lc[4:6], lc[2:4]
                        color = f"#{r}{g}{b}"
        
        # Gestione specifica delle Centrali
        if category == "centrale_comunale":
            name = "Centrale Comunale (Collesalvetti)"
            frazione = "Collesalvetti"
        elif category == "centrale_feeder":
            name = "Centrale Feeder (Livorno Nord)"
            frazione = "Altro"
        elif category == "centrale_frazione" and geom_type == "Point":
            lon, lat = geom["coordinates"][0], geom["coordinates"][1]
            if 43.605 < lat < 43.615 and 10.465 < lon < 10.475:
                frazione = "Vicarello"
                name = "Centrale di Frazione (Vicarello)"
            elif 43.590 < lat < 43.605 and 10.400 < lon < 10.415:
                frazione = "Guasticce"
                name = "Centrale di Frazione (Guasticce)"
            elif 43.580 < lat < 43.595 and 10.340 < lon < 10.360:
                frazione = "Stagno"
                name = "Centrale di Frazione (Stagno)"
            elif 43.570 < lat < 43.585 and 10.430 < lon < 10.445:
                frazione = "Nugola"
                name = "Centrale di Frazione (Nugola)"
            elif 43.532 < lat < 43.545 and 10.435 < lon < 10.450:
                frazione = "Parrana San Martino"
                name = "Centrale di Frazione (Parrana San Martino)"
            elif lat < 43.532:
                frazione = "Parrana San Giusto"
                name = "Centrale di Frazione (Parrana San Giusto)"

        # Nomi standardizzati e arricchiti per ARLO
        if pid == "01D156648742616017BB" and name == "C [] ARLO":
            name = "C [] ARLO (Futuro ARLO 01)"
        elif pid == "01D91831AC4261623108" and name == "S [] ARLO":
            name = "S [] ARLO (Senza etichetta - Affiancato ad ARL 04)"

        # Poligoni Copertura Stagno (Snapshot 5+)
        if "stagno" in name.lower() and geom_type == "Polygon" and category in {"copertura_ok", "copertura_no"}:
            frazione = "Stagno"
            if category == "copertura_ok":
                if snapshot_number is not None and snapshot_number >= 10:
                    clean_desc = "Area Coperta Stagno: estesa verso sud e ovest per includere Cantiere 3 e Cantiere 4, con confine orientale rifinito per escludere la Zona Industriale Stagno (Snapshot 10 - 15/12/2026)."
                else:
                    clean_desc = "Area Coperta Stagno: estesa verso sud e ovest per includere il comparto di Cantiere 3 e Cantiere 4 (Snapshot 5 - 17/10/2026)."
            elif category == "copertura_no":
                clean_desc = "Area NON Coperta Stagno: ridotta a stretta fascia orientale (10.3547 - 10.3576, Snapshot 5 - 17/10/2026)."

        # Metadata di tracciamento standardizzati (status, ordinanza, operatore, data)
        status_code = "attivo"
        status_label = "Attivo"
        ordinanza_str = None
        operatore_str = "FiberCop"
        data_rilevamento = snapshot_date

        if category == "materials_depot":
            status_label = "Deposito materiali attivo"
            if pid in VICARELLO_REEL_IDS:
                data_rilevamento = "2026-12-02"
        elif category == "legacy_manhole":
            operatore_str = "TIM / FiberCop"
            status_code = "riuso_esistente"
            status_label = "Pozzetto SIP/Telecom preesistente (riuso cavidotti)"
            data_rilevamento = "2026-12-02"
            if not clean_desc:
                clean_desc = f"{name} censito nel complesso Case Rosa (Via Giovanni Falcone, Vicarello) per il riuso dei cavidotti interrati esistenti."
        elif category == "internal_backbone_prep":
            operatore_str = "FiberCop"
            if snapshot_number is not None and snapshot_number >= 10:
                status_code = "civil_works_done"
                status_label = "Completato (Dorsale interna Case Rosa — ARLO 384 installato)"
                color = "#388e3c"
                data_rilevamento = "2026-12-12"
                if not clean_desc:
                    clean_desc = "Dorsale interna Case Rosa collegata al nuovo Maxi ARLO 384 (12/12/2026)."
            else:
                status_code = "splicing_blowing"
                status_label = "Soffiaggio / predisposizione dorsale interna (Case Rosa)"
                data_rilevamento = "2026-12-02"
                clean_desc = (
                    "Started December 2, 2026 inside the 'Case Rosa' condominium complex (Via Giovanni Falcone). "
                    "FiberCop is pre-deploying internal optical spines and splicing building PTEs via legacy "
                    "underground ducts without requiring municipal road-cut ordinances, ahead of the primary "
                    "feeder/ARLO connection in Vicarello."
                )
        elif category == "pte_drop":
            operatore_str = "FiberCop"
            if snapshot_number is not None and snapshot_number >= 10:
                status_code = "splicing_blowing"
                status_label = "Raccordo ottico pozzetto–PTE (Confermato)"
                color = "#388e3c"
                data_rilevamento = "2026-12-12"
            else:
                status_code = "splicing_blowing"
                status_label = "Raccordo ottico pozzetto–PTE (Case Rosa)"
                data_rilevamento = "2026-12-02"
            if not clean_desc:
                clean_desc = "Tratta secondaria dal pozzetto SIP/Telecom esistente al PTE condominiale (complesso Case Rosa, Via Giovanni Falcone, Vicarello)."
        elif category == "zona_industriale":
            operatore_str = "Estracom (Gruppo Estra)"
            status_code = "area_produttiva"
            status_label = "Zona Industriale — FTTH Commerciale"
            color = "#de37ff"
            if not clean_desc:
                clean_desc = f"{name}: distretto produttivo censito per infrastruttura FTTH Business / Commerciale."
        elif category == "cantiere_commerciale":
            operatore_str = "Estracom"
            color = "#de37ff"
            if pid == ESTRACOM_UNVERIFIED_ID:
                status_code = "planned_unverified"
                status_label = "Tratta pianificata (non verificata al sopralluogo 15/12)"
            else:
                status_code = "in_progress"
                status_label = "Lavori in corso (FTTH Business Estracom, dal 14/12/2026)"
        elif category == "arlo":
            operatore_str = "FiberCop"
            if frazione == "Vicarello" and pid == VICARELLO_MAXI_ARLO:
                status_code = "installato"
                status_label = "Installato (Maxi ARLO 384 — Previsto Gen-Feb 2027)"
                data_rilevamento = "2026-12-12"
            elif frazione == "Collesalvetti":
                status_code = "installato"
                status_label = "Installato (Opere civili completate - In attesa di soffiaggio fibra/PTE)"
                ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
                if pid == VIA_ROMA_ARLO:
                    ordinanza_str = None
                    if snapshot_number is not None and snapshot_number >= 9:
                        clean_desc = (
                            "Secondo ARLO 384 del capoluogo (C [14] ARLO), montato su plinto in calcestruzzo "
                            "il 20/11/2026 in Via Roma / Via del Valico a Pisa accanto a C [01] ARL. "
                            "Etichetta numerica ufficiale 14 verificata sul posto il 27/11/2026; "
                            "associato a CRO LIVOITA0062 (58601M, ATTIVO dal 09/11/2026)."
                        )
                    else:
                        clean_desc += ". Secondo ARLO 384 del capoluogo, montato su plinto in calcestruzzo in Via Roma, accanto a C [01] ARL. Numerazione esterna in attesa."
                elif pid == "01D156648742616017BB":
                    if snapshot_number is not None and snapshot_number >= 10:
                        status_code = "splicing_blowing"
                        status_label = "Giunzioni ottiche e collaudo in corso (Circet Italia)"
                        clean_desc = "Primo armadio ottico del capoluogo (C [] ARLO, futuro ARLO 01), situato alla rotatoria tra Via Roma, Via Nenni e Via Piero Ciampi. Tecnici Circet Italia al lavoro per giunzioni ottiche e collaudi su CRO LIVOITA0061 (Ord. 118/2026 completata e ripristinata)."
                    elif not clean_desc or "Primo ARLO" not in clean_desc:
                        clean_desc = "Primo armadio ottico del capoluogo (C [] ARLO, futuro ARLO 01), situato nell'aiuola/marciapiede della rotatoria tra Via Roma, Via Nenni e Via Piero Ciampi. Plinto gettato, cabinet montato, 4 pozzetti di smistamento FiberCop posati a corona della rotatoria e raccordati a cavidotti TIM preesistenti. Stato: Installato (Opere civili completate - In attesa di soffiaggio fibra/PTE)."
            elif frazione == "Stagno":
                status_code = "infrastrutturato"
                status_label = "Infrastrutturati / In fase di cablaggio e predisposizione secondaria"
                ordinanza_str = "Ordinanza P.M. n. 95/2026 (Reg. Gen. 102/104/2026)"
                if pid == "0CE71FCC7C42E8337724":
                    status_code = "installato"
                    status_label = "Installato (Opere civili completate)"
                    ordinanza_str = None
                    clean_desc = "Quarto armadio ottico FTTH censito a Stagno, installato nei primi giorni di novembre 2026 accanto al cabinet in rame S [07] ARL. Numero da verificare sul posto."
                elif pid == "01D91831AC4261623108":
                    clean_desc = "Armadio ottico FiberCop posato in affiancamento al rame S [04] ARL ([10.353902, 43.589311]) su Via Romita / angolo Via XXV Aprile (privo di etichetta numerica, futuro ARLO 04 - 3° ARLO censito a Stagno). Rilevato nel walk-in dell'11/10/2026. Durante il rilievo erano in chiusura 6 pozzetti del Cantiere 2. Stato: Infrastrutturati / In fase di cablaggio e predisposizione secondaria."
                elif not clean_desc:
                    clean_desc = f"Armadio ottico FiberCop {name} a Stagno. Stato: Infrastrutturati / In fase di cablaggio e predisposizione secondaria."
        elif category == "arl":
            operatore_str = "TIM / FiberCop"
            status_code = "attivo_rame"
            status_label = "Attivo (Rete Rame / FTTC)"
            if pid == "086A77D7C1419DA6C13B" and not clean_desc:
                clean_desc = "Frazione di Mortaiolo, per semplificazione accorpata a Vicarello — Colonnina e-distribuzione"
        elif category.startswith("centrale"):
            operatore_str = "TIM / FiberCop"
            status_code = "attivo"
            status_label = "Attivo (Centrale TLC)"
        elif category == "infratel":
            operatore_str = "Infratel / Open Fiber"
            status_code = "completato"
            status_label = "Completato (Infrastruttura BUL Infratel)"
        elif category in ["rete_scuole", "rete_sanita"]:
            operatore_str = "Fastweb / FiberCop"
            status_code = "completato"
            status_label = "Completato (Piano PA Connessa)"
        elif category == "tratta_backbone":
            operatore_str = "FiberCop"
            status_code = "completato"
            status_label = "Completato (Dorsale Fibra SP555)"
            ordinanza_str = "Autorizzazione Provinciale SP555 (Luglio 2026)"
        elif category == "tratta_stagno":
            operatore_str = "FiberCop"
            status_code = "completato"
            status_label = "Completato (Posa Fibra Maggio-Giugno 2026 - Ripristino definitivo manto stradale Ord. 112/2026)"

        # Arricchimento Cantieri da Ordinanze Ufficiali Albo Pretorio
        cantiere_info = None
        if collesalvetti_c2_done or name.lower() == COLLESALVETTI_CANTIERE_2:
            ordinance = ordinances["PM-COLLE-ORD-118-2026"]
            if collesalvetti_c2_done:
                status_code = "completato"
                status_label = "Completato (Opere civili)"
                color = "#388e3c"
                if lower_valico_done and not clean_desc:
                    clean_desc = "Via del Valico a Pisa, tratto basso: nuovo pozzetto prefabbricato FiberCop posato, calcestruzzo perimetrale in maturazione e minitrincea dei microtubi sigillata con malta cementizia."
                elif lower_valico_done:
                    clean_desc += ". Via del Valico a Pisa, tratto basso: nuovo pozzetto prefabbricato FiberCop posato, calcestruzzo perimetrale in maturazione e minitrincea dei microtubi sigillata con malta cementizia."
                elif not clean_desc:
                    clean_desc = "Tratta Cantiere 2 Collesalvetti completata al rilievo del 04/12/2026 (Ordinanza P.M. n. 118/2026)."
            else:
                status_code = "executive_design"
                status_label = "Progettazione esecutiva (Marcature e corrugati sul posto)"
                color = "#ffd700"
                if "rilievo del 04/12" not in clean_desc.lower():
                    clean_desc = "\n".join(filter(None, (clean_desc, CANTIERE_2_SURVEY)))
            ordinanza_str = f"Ordinanza P.M. n. {ordinance['numero_atto']} (Reg. Gen. 125/2026, Aut. 28/2026)"
            cantiere_info = {
                "id_ordinanza": ordinance["id"],
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": datetime.fromisoformat(ordinance["data_emissione"]).strftime("%d/%m/%Y"),
                "inizio_lavori": f"{ordinance['validita']['dal']}T08:00:00+01:00",
                "fine_lavori": f"{ordinance['validita']['al']}T18:00:00+01:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": ordinance["richiedente"],
                "vie_interessate": ordinance["localizzazione"]["strade"],
                "file_pdf": ordinance["file_pdf"]["url_path"],
                "stato_base": "eseguito" if collesalvetti_c2_done else "staged_for_digging",
                "note_slittamento": clean_desc if collesalvetti_c2_done else CANTIERE_2_SURVEY,
            }
            concession = ordinances.get("CONCESSIONE_SUOLO-COLLE-86-2026")
            if snapshot_number is not None and snapshot_number >= 8 and concession:
                cantiere_info["concessione"] = {
                    "numero": concession["numero_atto"],
                    "file_pdf": concession["file_pdf"]["url_path"],
                }
        elif "cantiere 4" in name.lower():
            ordinance = ordinances["PM-COLLE-ORD-110-2026"]
            completed = category == "cantiere_eseguito"
            status_code = "completato" if completed else "planned"
            status_label = "Completato (Opere civili)" if completed else "Pianificato (26/10 - 20/11)"
            ordinanza_str = "110/2026"
            operatore_str = "FiberCop"
            cantiere_info = {
                "id_ordinanza": ordinance["id"],
                "codice_ordinanza": "Ordinanza P.M. n. 110/2026 (Autorizzazione Tecnica n. 26/2026)",
                "data_ordinanza": "14/10/2026",
                "inizio_lavori": "2026-10-26T08:00:00+01:00",
                "fine_lavori": "2026-11-20T18:00:00+01:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Marx",
                    "Via Curiel (lato sud)",
                    "Via Gobetti",
                    "Via Don Verità",
                    "Via F.lli Cervi",
                    "Via La Malfa",
                    "Via Verga",
                    "Via Berlinguer"
                ],
                "file_pdf": ordinance["file_pdf"]["url_path"],
                "stato_base": "eseguito" if completed else "planned",
                "note_slittamento": "Nuova espansione comparto ovest Stagno (26/10 - 20/11/2026). Ordinanza PM n. 110/2026, Aut. Tecnica n. 26/2026."
            }
            survey_description = clean_desc
            clean_desc = "Cantiere 4 Stagno (Ordinanza PM n. 110/2026, Autorizzazione Tecnica n. 26/2026). Finestra: 26/10/2026 - 20/11/2026. Vie: Via Marx, Via Curiel (lato sud), Via Gobetti, Via Don Verità, Via F.lli Cervi, Via La Malfa, Via Verga, Via Berlinguer. Stato: Pianificato."
            if cantiere_4_survey_done:
                color = "#388e3c"
                clean_desc = survey_description
                if pid == "0766EAF8C74270D6924F":
                    cantiere_info["vie_interessate"] = ["Via Don Giovanni Verità"]
            elif completed:
                cantiere_info["vie_interessate"] = ["Via Karl Marx", "Via Gobetti", "Via Curiel"]
                clean_desc = "Opere civili completate nell’anello nord tra Via Karl Marx, Via Gobetti e Via Curiel (Ord. 110/2026)."
            elif pid == "0766EAF8C74270D6924F" and snapshot_number in (6, 7):
                cantiere_info["vie_interessate"] = ["Via Don Giovanni Verità"]
                clean_desc = "Ramo sud di Via Don Giovanni Verità ancora da scavare (Ord. 110/2026, finestra 26/10–20/11/2026)."
            if completed or snapshot_number in (6, 7):
                cantiere_info["note_slittamento"] = clean_desc
        elif "cantiere 2 eseguito" in name.lower():
            status_code = "completato"
            status_label = "Completato (Posa condotte ultimata)"
            ordinanza_str = "Ordinanza P.M. n. 95/2026 (Reg. Gen. 102/104/2026) + Proroga Ord. n. 111 del 16/10/2026"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "10/09/2026",
                "inizio_lavori": "2026-09-21T08:00:00+02:00",
                "fine_lavori": "2026-10-23T18:00:00+02:00",
                "inizio_lavori_effettivo": "2026-10-05T08:00:00+02:00",
                "fine_lavori_effettivo": "2026-10-23T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Romita sud",
                    "Via XXV Aprile"
                ],
                "file_pdf": "data/ordinanze/ordinanza_102_2026_stagno_cantiere2.pdf",
                "stato_base": "eseguito",
                "note_slittamento": "Tratta verificata come completata nell'ultimo walk-in su Via Romita sud e Via XXV Aprile (292,9 m). Posa condotte ultimata."
            }
            clean_desc = "Tratta completata Cantiere 2 Stagno (Via Romita sud / Via XXV Aprile, 292,9 m). Posa condotte ultimata al walk-in 11/10/2026. Ord. 104/2026 prorogata con Ord. 111/2026."
            if pid in {"0AD5AAF68741C10071CC", "04D8D17C9141C10125EB", "01393CA83D41C1030753"}:
                cantiere_info["vie_interessate"] = ["Via Romita sud", "Via De Gasperi", "Via Machiavelli", "Via XXV Aprile"]
                clean_desc = "Tratta del Cantiere 2 Stagno con opere civili completate, verificata nello Snapshot 6 (Ord. 104/2026 e proroga 111/2026)."
                cantiere_info["note_slittamento"] = clean_desc
        elif "cantiere 2" in name.lower():
            status_code = "in_completamento"
            status_label = "In completamento (Proroga al 23/10 Ord. 111/2026 - Posa condotte ultimata, 6 pozzetti in chiusura)"
            ordinanza_str = "Ordinanza P.M. n. 95/2026 (Reg. Gen. 102/104/2026) + Proroga Ord. n. 111 del 16/10/2026"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "16/10/2026",
                "inizio_lavori": "2026-09-21T08:00:00+02:00",
                "fine_lavori": "2026-10-23T18:00:00+02:00",
                "inizio_lavori_effettivo": "2026-10-05T08:00:00+02:00",
                "fine_lavori_effettivo": "2026-10-23T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Romita sud",
                    "Via De Gasperi",
                    "Via Machiavelli",
                    "Via XXV Aprile",
                    "Piazza Di Vittorio",
                    "Via Don Verità",
                    "Via 8 Marzo"
                ],
                "file_pdf": "data/ordinanze/ordinanza_102_2026_stagno_cantiere2.pdf",
                "stato_base": "in_completamento",
                "note_slittamento": "Finestra originaria: 05/10/2026 - 17/10/2026. Prorogata con Ordinanza n. 111 del 16/10/2026 al 23/10/2026 (estensione di 5 giorni lavorativi per completamento minitrincee secondarie e pozzetti in calcestruzzo attorno al nuovo ARLO)."
            }
            clean_desc = "Cantiere 2 Stagno (Ord. 104/2026 + Proroga Ord. 111 del 16/10/2026). Nuova scadenza: 23/10/2026. Vie: Via Romita sud, Via De Gasperi, Via Machiavelli, Via XXV Aprile, Piazza Di Vittorio, Via Don Verità, Via 8 Marzo. Stato: In completamento (Posa condotte completata, 6 pozzetti in fase di getto/chiusura finale attorno ad ARLO)."
        elif "cantiere 3" in name.lower():
            ordinance = ordinances["PM-COLLE-ORD-105-2026"]
            status_code = "autorizzato"
            status_label = "Autorizzato / Avvio programmato (19/10 - 23/10)"
            ordinanza_str = "Ordinanza P.M. n. 105/2026 + Concessione Suolo n. 77/2026"
            operatore_str = "FiberCop"
            cantiere_info = {
                "id_ordinanza": ordinance["id"],
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": datetime.fromisoformat(ordinance["data_emissione"]).strftime("%d/%m/%Y"),
                "inizio_lavori": "2026-10-19T08:00:00+02:00",
                "fine_lavori": "2026-10-23T18:00:00+02:00",
                "inizio_lavori_effettivo": "2026-10-19T08:00:00+02:00",
                "fine_lavori_effettivo": "2026-10-23T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali (5 giorni, occupazione 60 mq)",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Aiaccia",
                    "Via Umbria"
                ],
                "file_pdf": ordinance["file_pdf"]["url_path"],
                "stato_base": "programmato",
                "note_slittamento": "Finestra temporale: 19/10/2026 - 23/10/2026 (5 giorni feriali, occupazione 60 mq). Stato: Autorizzato / Avvio programmato. Nota: Innesto sud di Via Aiaccia verso la direttrice provinciale come punto di raccordo con la tratta dorsale SP555 autorizzata a luglio 2026."
            }
            clean_desc = "Cantiere 3 Stagno (Ord. 105/2026 + Concessione Suolo 77/2026). Finestra: 19/10/2026 - 23/10/2026 (5 giorni feriali, occupazione 60 mq). Vie: Via Aiaccia e Via Umbria. Stato: Autorizzato / Avvio programmato. Punto di raccordo: innesto sud Via Aiaccia con dorsale SP555."
        elif "cantiere 1 aggiunto" in name.lower():
            status_code = "completato"
            status_label = "Completato (Anello raccordo rotatoria + 4 pozzetti)"
            ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "02/09/2026",
                "inizio_lavori": "2026-09-14T08:00:00+02:00",
                "fine_lavori": "2026-10-02T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Roma (rotatoria Via Nenni / Via Ciampi)"
                ],
                "file_pdf": "data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf",
                "stato_base": "eseguito",
                "note_slittamento": "Anello di raccordo rotatoria (71,8 m) eseguito con minitrincea sigillata (microtubi Fender 4x10/14), 4 pozzetti FiberCop e riuso cavidotti TIM preesistenti. Posato ARLO 01."
            }
            clean_desc = "Anello di raccordo rotatoria Via Roma / Via Nenni / Via Ciampi (71,8 m). Opere civili completate: minitrincea sigillata (microtubi Fender 4x10/14), 4 pozzetti FiberCop e riuso cavidotti TIM. Posato ARLO 01. Ord. 88/2026."
        elif "cantiere 1 eseguito?" in name.lower():
            status_code = "probable_sip_reuse_done"
            status_label = "Eseguito (Probabile riuso pozzetti SIP/Telecom)"
            ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "02/09/2026",
                "inizio_lavori": "2026-09-14T08:00:00+02:00",
                "fine_lavori": "2026-10-02T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": ["Via Nenni", "Via Roma"],
                "file_pdf": "data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf",
                "stato_base": "probable_sip_reuse_done",
                "note_slittamento": "Tratta inferita come eseguita mediante riuso dei pozzetti e cavidotti interrati SIP/Telecom esistenti senza nuovi scavi stradali."
            }
            if not clean_desc:
                clean_desc = cantiere_info["note_slittamento"]
        elif "cantiere 1 eseguito" in name.lower():
            status_code = "completato"
            status_label = "Completato (Minitrincea sigillata + riuso TIM)"
            ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "02/09/2026",
                "inizio_lavori": "2026-09-14T08:00:00+02:00",
                "fine_lavori": "2026-10-02T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via del Valico a Pisa",
                    "Via Peppino Impastato",
                    "Via di Cerretello"
                ],
                "file_pdf": "data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf",
                "stato_base": "eseguito",
                "note_slittamento": "Tratta Eseguita (Sud-Est): Via del Valico a Pisa, Via Peppino Impastato, Via di Cerretello. Tipologia di posa: minitrincea sigillata (microtubi Fender 4x10/14) + riuso cavidotti storici TIM."
            }
            if pid == "0C11108026419D776229" and "pozzetti sip" in clean_desc.lower():
                status_label = "Completato (Riuso pozzetti SIP preesistenti)"
                cantiere_info["vie_interessate"] = ["Via Roma", "Via del Valico a Pisa"]
                cantiere_info["note_slittamento"] = clean_desc
            else:
                clean_desc = "Tratta Eseguita Sud-Est (Via del Valico a Pisa, Via Peppino Impastato, Via di Cerretello). Minitrincea sigillata (microtubi Fender 4x10/14) e riuso cavidotti TIM. Ord. 88/2026."
        elif pid == VICARELLO_FEEDER_LINK:
            status_code = "completato"
            status_label = "Completato (Raccordo dorsale–ARLO 384)"
            color = "#388e3c"
            data_rilevamento = "2026-12-12"
            if not clean_desc:
                clean_desc = "Ultimo tratto (~12,4 m) che collega la dorsale interna Case Rosa al nuovo Maxi ARLO 384 tramite corrugati blu nel doppio pozzetto SIP adiacente."
        elif category == "cantiere_progettazione_esecutiva":
            blowing = pid == "0DE7916F26423746716E"
            status_code = "infilage_in_progress" if blowing else "executive_design"
            status_label = "Progettazione esecutiva (Soffiaggio fibra in corso)" if blowing else "Progettazione esecutiva (Marcature e tecnici sul posto)"
            ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
        elif "cantiere 1 non eseguito" in name.lower():
            status_code = "in_attesa_proroga"
            status_label = "In attesa proroga viaria (Termini Ord. 88 scaduti il 02/10)"
            ordinanza_str = "Ordinanza P.M. n. 88 del 02/09/2026 (Reg. Gen. 95)"
            operatore_str = "FiberCop"
            cantiere_info = {
                "codice_ordinanza": ordinanza_str,
                "data_ordinanza": "02/09/2026",
                "inizio_lavori": "2026-09-14T08:00:00+02:00",
                "fine_lavori": "2026-10-02T18:00:00+02:00",
                "orario_giornaliero": "08:00 - 18:00 feriali",
                "richiedente": "Fastweb S.p.A. per rete FTTH FiberCop",
                "vie_interessate": [
                    "Via Nenni"
                ],
                "file_pdf": "data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf",
                "stato_base": "non_eseguito",
                "note_slittamento": "Termini Ordinanza 88/2026 scaduti il 02/10; in attesa di nuova ordinanza viaria / proroga per il comparto Via Nenni (marcature blu a terra)."
            }
            clean_desc = "Tratta Non Eseguita Nord-Ovest (Via Nenni). Marcature blu a terra. Termini Ordinanza 88/2026 scaduti il 02/10; in attesa di nuova ordinanza viaria / proroga per il comparto Via Nenni."

        if category == "cantiere_non_eseguito" and "pozzetti SIP" in raw_desc:
            status_code = "riuso_previsto"
            status_label = "Riuso probabile dei cavidotti SIP/Telecom"
            clean_desc = "Probabile riuso di pozzetti e cavidotti interrati SIP/Telecom sui corridoi Via Roma / Via Nenni. Con il riuso non sarebbero necessari nuovi scavi stradali o nuove ordinanze di viabilità."
            cantiere_info["stato_base"] = status_code
            cantiere_info["vie_interessate"] = ["Via Roma", "Via Nenni"]
            cantiere_info["note_slittamento"] = clean_desc


        start_date = None
        end_date = None
        streets = None
        if cantiere_info:
            start_date = cantiere_info["inizio_lavori"][:10]
            end_date = cantiere_info["fine_lavori"][:10]
            streets = cantiere_info["vie_interessate"]
        elif category == "cantiere_commerciale":
            start_date = "2026-12-14"

        if snapshot_number is not None and snapshot_number >= 10 and pid in ASPHALT_RESTORED_IDS:
            status_code = "asphalt_restored"
            status_label = "Ripristino bituminoso completato (10/12/2026)"
            asphalt_note = "SOPRALLUOGO DEL 10/12: Le microtrincee sono già state sostituite da manto stradale bituminoso."
            if asphalt_note not in clean_desc:
                clean_desc = "\n".join(filter(None, (clean_desc, asphalt_note)))
            if pid == "0AFA98819242FB416540":
                clean_desc += "\nTratta finale (~50 m) davanti all'Istituto Comprensivo Anchise Picchi completata il 07/12/2026; tutte le tratte Ord. 118/2026 risultano eseguite e riasfaltate."
            if cantiere_info:
                cantiere_info["stato_base"] = "eseguito"
                cantiere_info["note_slittamento"] = clean_desc

        feature = {
            "type": "Feature",
            "id": pid,
            "geometry": geom,
            "properties": {
                "id": pid,
                "name": name,
                "category": category,
                "network_segment": classify_network_segment(category),
                "frazione": frazione,
                "geom_type": geom_type,
                "description": clean_desc,
                "raw_description": raw_desc,
                "icon": icon,
                "color": color,
                "length_m": round(length_m, 1),
                "length_km": round(length_m / 1000.0, 3),
                "area_m2": round(area_m2, 1),
                "area_km2": round(area_m2 / 1000000.0, 4),
                "lookAt": look_at,
                "cantiere": cantiere_info,
                "status": status_code,
                "status_label": status_label,
                "ordinanza": ordinanza_str,
                "operatore": operatore_str,
                "data_rilevamento": data_rilevamento,
                "start_date": start_date,
                "end_date": end_date,
                "streets": streets
            }
        }
        visibility = p.findtext("kml:visibility", namespaces=ns)
        if visibility is not None:
            feature["properties"]["kml_visibility"] = visibility.strip() == "1"
        if pid == VIA_ROMA_ARLO:
            feature["properties"].update(cabinet_model="ARLO 384", installation_date="2026-11-20")
        elif pid == VICARELLO_MAXI_ARLO:
            feature["properties"].update(cabinet_model="Maxi ARLO 384", installation_date="2026-12-12")
        if pid == "01B27264D9419D7C94C9":
            feature["properties"].update(xgs_pon=True, xgs_pon_activated_on="2026-01-26")
        elif pid == "03B291C7F3419DB5DFC8" and snapshot_number is not None and snapshot_number >= 10:
            feature["properties"].update(xgs_pon=True, xgs_pon_activated_on="2026-12-07")
        if collesalvetti_c2_done or cantiere_4_survey_done or pid in {VIA_ROMA_ARLO, VICARELLO_FEEDER_LINK} or (
            snapshot_number is not None and snapshot_number >= 10 and (
                pid in ASPHALT_RESTORED_IDS or category == "internal_backbone_prep"
            )
        ):
            feature["properties"]["civil_status"] = "civil_works_done"
        element_id = "LIVOITA0062" if pid == VIA_ROMA_ARLO else WHOLESALE_ELEMENTS.get(pid)
        if wholesale_records is not None and element_id in wholesale_records:
            feature["properties"]["wholesale"] = wholesale_records[element_id]
            if pid == VIA_ROMA_ARLO:
                feature["properties"]["wholesale_binding"] = "verified" if (snapshot_number is not None and snapshot_number >= 9) else "tentative"
            elif rollout is None and element_id in ROLLOUT:
                feature["properties"]["commercial_rollout"] = ROLLOUT[element_id]
            if category == "arlo" and wholesale_records[element_id]["status"] == "ATTIVO" and status_code != "splicing_blowing" and pid != VICARELLO_MAXI_ARLO:
                feature["properties"]["status_label"] = (
                    "Installato (Opere civili completate)" if status_code == "installato"
                    else "Armadio ottico infrastrutturato"
                )
        features.append(feature)

    geojson = {
        "type": "FeatureCollection",
        "metadata": {
            "title": "Geo Fibra - Rete FTTH & Tracker Cantieri - Comune di Collesalvetti",
            "author": "Mappatura Originale Cittadina integrata con Albo Pretorio",
            "total_features": len(features),
            "generated_at": snapshot_date,
            "source_snapshot": f"Snapshot {snapshot_number}" if snapshot_number is not None else None,
            "source_kml": os.fspath(kml_path),
            "timezone": "Europe/Rome"
        },
        "features": features
    }
    if wholesale_records is not None:
        geojson["metadata"]["wholesale_source"] = f"data/wholesale/{wholesale_source}"
        if rollout is not None:
            geojson["metadata"]["wholesale_records"] = wholesale_records
    if rollout is not None:
        geojson["metadata"]["commercial_availability"] = rollout
    return geojson

def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("js", exist_ok=True)
    parser = argparse.ArgumentParser(description="Genera i dati GeoJSON e i bundle della mappa.")
    parser.add_argument("kml_path", nargs="?", default=LATEST_KML)
    kml_path = parser.parse_args().kml_path
    data = parse_kml(kml_path)
    
    json_content = json.dumps(data, ensure_ascii=False, indent=2)
    for output in (Path("data/network_data.json"), Path("public/data/network_data.json")):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json_content, encoding="utf-8", newline="\n")
        
    js_content = f"// Generato automaticamente da {kml_path} con dati Ordinanze Albo Pretorio\nwindow.FTTH_NETWORK_DATA = {json_content};\n"
    with open("js/data.js", "w", encoding="utf-8") as f:
        f.write(js_content)
        
    print(f"Successfully processed {len(data['features'])} features from {kml_path} into data/network_data.json and js/data.js")

    # Conteggi derivati (apparati, km, frazioni): unica fonte data/stats.json
    import compute_stats
    compute_stats.main()

if __name__ == "__main__":
    main()
