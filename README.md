# 🌐 Geo Fibra — FTTH & Telecom Infrastructure Tracker (Comune di Collesalvetti)
### *Osservatorio Civico della Rete FTTH, Cantieri Stradali & Infrastrutture Business B2B*

[![Licenza: MIT](https://img.shields.io/badge/Licenza-MIT-blue.svg)](LICENSE)
[![GIS: Leaflet 1.9.4](https://img.shields.io/badge/GIS-Leaflet%201.9.4-brightgreen.svg)](https://leafletjs.com/)
[![Dati: Snapshot 10](https://img.shields.io/badge/Dati-Snapshot%2010%20(15%2F12%2F2026)-orange.svg)](#-dati-e-statistiche-ufficiali-snapshot-10)
[![XGS-PON: 58601M & 58602A](https://img.shields.io/badge/XGS--PON%2010G-Collesalvetti%20%26%20Stagno-007cf5.svg)](#-stato-rollout-dicembre-2026)

> **English summary:** [README_EN.md](README_EN.md)

---

## 🎯 Scopo del Progetto

**Geo Fibra** è una piattaforma civica e geospaziale open source dedicata al monitoraggio empirico (*ground-truth*) della rete in fibra ottica nel **Comune di Collesalvetti (LI)** e nelle sue frazioni. Il progetto incrocia quattro fonti indipendenti:

1. **Rilievi GIS di campo (Google Earth KML):** mappatura cronologica di armadi (`ARLO`, `ARL`), centrali TLC, pozzetti `SIP`/`Telecom`, scavi, minitrincee e ripristini stradali.
2. **Report Wholesale FiberCop / TIM (`data/wholesale/`):** elenchi ufficiali dei `CRO` attivi (`Element ID`, codice `ACL`, data di disponibilità).
3. **Albo Pretorio & Ordinanze P.M. (`data/ordinanze/`):** ordinanze viabilistiche comunali e provinciali (SP4, SP555, SR206) e concessioni di suolo pubblico.
4. **Atti Istituzionali:** delibere del Consiglio Comunale (es. seduta del `29/09/2026` sull'accordo per le aree produttive con **Estracom**).

---

## 📡 Stato Rollout (Dicembre 2026)

| Area / Cluster | Centrale / Operatore | Stato Infrastruttura & Rete (15/12/2026) |
|---|---|---|
| **Collesalvetti Capoluogo** | `58601M` (FiberCop) | **XGS-PON 10G attivo** (`26/01/2026`). **5 CRO attivi** sul capoluogo (`LIVOITA005Z`, `0061`, `0062`, `0063`, `0064`; **7 CRO totali** sotto ACL `58601M` includendo Vicarello). **2 ARLO** installati (`Rotatoria` + `C [14] ARLO`). Cantieri 1 & 2 (Ord. 118/2026) completati al 100% e **ripristinati con asfalto** (`10/12/2026`, inclusa tratta finale *I.C. Anchise Picchi* del `07/12/2026`). Tecnici **Circet Italia** in giunzione ottica sull'ARLO Rotatoria (`LIVOITA0061`). |
| **Stagno** | `58602A` (FiberCop) | **XGS-PON 10G attivato** (`07/12/2026`). **3 CRO attivi** (`LIVOITA0060` / `S [27]`, `LIVOITA005Y` / `S [28]`, `LIVOITA005X`). **4 ARLO** installati sul posto. Cantieri 1–4 completati al 100%. Confine `Area Coperta Stagno` rifinito per escludere la `Z.I. Stagno`. |
| **Vicarello** | `58601M` (logico) / Centrale Vicarello (Via Volterrana) | Fase 1 attiva dal `02/12/2026` nel complesso *Case Rosa* (Via Giovanni Falcone) tramite riuso di cavidotti e pozzetti `SIP`/`Telecom`. Primo **Maxi ARLO 384** installato il `12/12/2026` (abbinato a `LIVOITA0065`, `ATTIVO` dal `07/12/2026`; target vendibilità retail **Gen–Feb 2027**), con raccordo finale da 12,4 m, dorsale interna e 7 raccordi PTE confermati. Secondo CRO attivo **`LIVOITA0066`** (`ATTIVO` dal `14/12/2026`, in attesa di posa armadio in Vicarello centro/nord). *Nota: i CRO di Vicarello sono attestati logicamente su ACL `58601M` nel registro wholesale, ma transitano fisicamente tramite la Centrale di Frazione Vicarello su Via Volterrana.* |
| **Guasticce & Frazioni Collinari** | `58601M` / Infratel BUL | Mappate `Area NON Coperta Guasticce`, `Z.I. Ex C.M.F.` e le dorsali `INFRATEL` MISR 2014–2020 verso Nugola, Parrana San Martino e Parrana San Giusto. |
| **Aree Produttive (FTTH Business)** | **Estracom** (Gruppo Estra) | Avviati il `14/12/2026` gli scavi FTTH Business in **Z.I. La Chiusa** (`~1,64 km` verificati + `~0,43 km` mappati). Censiti i poligoni industriali di **Z.I. La Chiusa**, **Z.I. Stagno** e **Z.I. Ex C.M.F.** (Guasticce). |

---

## 🗂️ Tassonomia dei Segmenti di Rete (`network_segment`)

Ogni elemento geospaziale in `data/network_data.json` e `public/data/network_data.json` è classificato in cinque segmenti filtrabili sulla mappa:

- **`ftth_residential` — FTTH Residenziale (Mass-Market):** tratte e armadi `ARLO` FiberCop / Fastweb (`Collesalvetti`, `Stagno`, `Vicarello Case Rosa`), raccordi PTE e poligoni di copertura residenziale.
- **`ftth_commercial` — FTTH Commerciale / Aree Produttive (B2B):** infrastruttura dedicata alle aziende nelle zone industriali, guidata da **Estracom (Gruppo Estra)** (`Z.I. La Chiusa`, `Z.I. Stagno`, `Z.I. Ex C.M.F.`).
- **`ftth_institutional` — Bandi Pubblici (Scuole & Sanità):** collegamenti dedicati del Piano PA Connessa (`Tratto Scuole Connesse`, `Tratto Sanità Connesse`).
- **`backbone_transport` — Backbone & Dorsali di Rilegamento:** dorsali ottiche ad alta capacità (`INFRATEL` verso Nugola e Parrana, `Backbone` SP555 / Via Aiaccia).
- **`passive_support` — Infrastruttura Passiva, Rame & Logistica:** centrali TLC (`Comunale`, `Frazione`, `Feeder`), armadi in rame `ARL`, pozzetti `SIP`/`Telecom` riutilizzati e depositi bobine.

---

## 📊 Dati e Statistiche Ufficiali (Snapshot 10)

Tutti i conteggi sono calcolati deterministicamente sul rilievo **Snapshot 10 del 15/12/2026**:

| Categoria Elemento | Quantità | Dettaglio / Note |
|---|:---:|---|
| **Feature Geospaziali Totali** | **110** | 50 punti, 50 linee, 10 poligoni di perimetro |
| **CRO Wholesale Attivi (14/12/2026)** | **10** | **7** sotto ACL `58601M` (Collesalvetti Capoluogo + Vicarello) e **3** sotto ACL `58602A` (Stagno) |
| **Estensione Tracciati Rete** | **27,361 km** | Somma metrica di tutte le tratte stradali, B2B e dorsali |

<!-- AUTO-STATS:BEGIN equipment -->
Apparato = punto di rete censito (armadio ARL/ARLO o centrale). Linee, poligoni e punti di infrastruttura non sono apparati. Dei 50 punti dello Snapshot, 39 sono apparati (38 nel territorio comunale + 1 esterno al Comune) e i restanti (11) sono esclusi dal conteggio.

| Tipologia | Categoria GIS | Quantità | Note |
|---|---|:---:|---|
| **Armadio Ripartilinea (ARL, rame)** | `arl` | **24** | |
| **Armadio Ripartilinea Ottico (ARLO)** | `arlo` | **7** | |
| *Totale armadi (ARL + ARLO)* | | *31* | |
| **Centrale Comunale** | `centrale_comunale` | **1** | |
| **Centrali di Frazione** | `centrale_frazione` | **6** | |
| **Totale apparati sul territorio comunale** | | **38** | |
| Apparati esterni al Comune (non inclusi nel totale): Centrale Feeder (Livorno Nord) | `centrale_feeder` | 1 | fuori dal territorio comunale |
| Punti non-apparato (esclusi dal conteggio): Coppia di fibre | `materials_depot` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Coppie di corrugati scoperti | `infrastruttura` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Coppie di fibre | `materials_depot` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Coppie di fibre | `materials_depot` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto SIP | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
| Punti non-apparato (esclusi dal conteggio): Pozzetto Telecom | `legacy_manhole` | 1 | punto di infrastruttura, non apparato |
<!-- AUTO-STATS:END equipment -->

### Distribuzione per Frazione

<!-- AUTO-STATS:BEGIN frazioni -->
| Frazione | Apparati | ARLO | ARL | Centrali | Tratte (km) | Quota % km |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **Stagno** | 11 | 4 | 6 | 1 | 10,535 km | 38,5% |
| **Collesalvetti** | 10 | 2 | 7 | 1 | 6,307 km | 23,1% |
| **Vicarello** | 10 | 1 | 8 | 1 | 0,524 km | 1,9% |
| **Guasticce** | 4 | 0 | 3 | 1 | 0,000 km | 0,0% |
| **Nugola** | 1 | 0 | 0 | 1 | 0,000 km | 0,0% |
| **Parrana San Martino** | 1 | 0 | 0 | 1 | 0,000 km | 0,0% |
| **Parrana San Giusto** | 1 | 0 | 0 | 1 | 0,000 km | 0,0% |
| **Altro / non attribuito** | 0 | 0 | 0 | 0 | 9,995 km | 36,5% |
| **Totale** | 38 | 7 | 24 | 7 | 27,361 km | 100,0% |

*Gli apparati sono contati per frazione dal solo territorio comunale; i km delle tratte comprendono anche la dorsale INFRATEL BUL e le tratte senza frazione (`Altro`).*
<!-- AUTO-STATS:END frazioni -->

---

## 🏗️ Architettura del Repository & Stack Tecnico

- **Frontend statico (Desktop/Tablet $\ge 768\,\text{px}$ + Wiki mobile-friendly):** HTML5, CSS3 (`css/app.css`, `css/wiki.css`), JavaScript ES2022 (`js/map.js`, `js/main.js`, `js/telemetry.js`, `js/cantieri_tracker.js`, `js/archivio_atti.js`) con **Leaflet 1.9.4** e **TypeScript** (`npm run build` per type-check e sintassi).
- **Pipeline Dati Python 3 (`scripts/`):**
  - `scripts/kml_to_geojson.py`: parser KML $\rightarrow$ `data/network_data.json`, `public/data/network_data.json`, `js/data.js`, `data/stats.json`, `js/stats.js`.
  - `scripts/export_sheets.py`: esportazione CSV standard, CSV Excel IT e XLSX (`data/rete_ftth_collesalvetti.xlsx`).
  - `scripts/sync_docs.py`: aggiornamento deterministico dei blocchi `AUTO-STATS` e del bundle offline `wiki/articles_data.js`.
- **Test (`tests/`):** suite `unittest` su conteggi KML, diff tra snapshot, ordinanze, export XLSX e allineamento documentale.

---

## 🚀 Sviluppo Locale e Pipeline Dati

```bash
# 1. Rigenera GeoJSON, bundle JS, statistiche ed export CSV/XLSX
python3 scripts/kml_to_geojson.py
python3 scripts/export_sheets.py
python3 scripts/sync_docs.py
python3 scripts/sync_docs.py --check

# 2. Verifica test e build TypeScript/JS
python3 -m unittest discover -v
npm install
npm run build

# 3. Avvia il server locale
python3 start_server.py
```

---

## 📄 Licenza

Distribuito sotto licenza **MIT** — vedi [LICENSE](LICENSE).
