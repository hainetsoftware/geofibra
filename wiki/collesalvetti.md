---
title: "La Rete FTTH nel Comune di Collesalvetti"
summary: "Analisi tecnica e geospaziale della rete in fibra ottica nel Comune di Collesalvetti (LI): dati quantitativi certificati da Snapshot 10 (110 feature, 27,361 km), distribuzione per frazione, censimento apparati e registro delle ordinanze comunali con riscontri di campo al 15 dicembre 2026."
updated: "2026-12-15"
sources:
  - id: "snapshot10-kml"
    title: "Rilievo Geospaziale Indipendente: Snapshot 10 (15/12/2026)"
    url: "data/kml_snapshots/FTTH%20Collesalvetti_Snapshot10.kml"
    type: "dati"
    note: "Rilievo GIS di campo: 110 feature, 27,361 km di tracciato, 38 apparati nel territorio comunale (+1 esterno), 10 poligoni"
  - id: "ordinanze-collesalvetti"
    title: "Albo Pretorio del Comune di Collesalvetti: Ordinanze di Polizia Municipale n. 75, 95, 102/104, 105, 110, 111, 112 e 118/2026"
    url: "data/ordinanze.json"
    type: "ufficiale"
    note: "Atti autorizzativi di disciplina della circolazione, occupazione suolo e scavo stradale per fibra ottica"
  - id: "sinfi-mimit"
    title: "Catasto Nazionale SINFI / MIMIT: Rete di Accesso Provincia di Livorno"
    url: "https://www.sinfi.it"
    type: "ufficiale"
    note: "Inquadramento infrastrutturale e dorsali interurbane"
---

# La Rete FTTH nel Comune di Collesalvetti

Il territorio del Comune di Collesalvetti (provincia di Livorno) si estende per circa **109 chilometri quadrati** con una tipica conformazione toscana policentrica, composta dal capoluogo e da sei frazioni principali collocate tra la piana alluvionale verso Livorno e Pisa e le colline livornesi.

Questa pagina offre un quadro oggettivo, verificabile e documentato dello stato della rete in fibra ottica FTTH, elaborato a partire dai dati geospaziali dello **Snapshot 10 (rilievo del 15/12/2026)** e dagli atti ufficiali pubblicati all'Albo Pretorio municipale.

---

## 1. Quadro Quantitativo Generale (Snapshot 10 - 15/12/2026)

Lo **Snapshot 10** registra l'attivazione XGS-PON 10 Gbit/s della centrale di Stagno (`58602A`), l'installazione del primo **Maxi ARLO 384** a Vicarello (Case Rosa), il ripristino bituminoso completo nel capoluogo e l'avvio della rete **FTTH Business Estracom** nella Zona Industriale La Chiusa.

| Parametro Rilevato | Snapshot 3 (04/10/2026) | Snapshot 4 (11/10/2026) | **Snapshot 10 (15/12/2026)** | Variazione rispetto a Snapshot 9 |
|---|:---:|:---:|:---:|:---:|
| **Totale Feature Geospaziali** | 63 | 68 | **110** | +14 |
| **Elementi Puntuali (punti censiti)** | 34 | 37 | **50** | +2 |
| **di cui Apparati (armadi e centrali, comune)** | 32 | 35 | **38** | +1 |
| **Elementi Lineari (Tratte e Scavi)** | 25 | 27 | **50** | +6 |
| **Elementi Areali (Poligoni)** | 4 | 4 | **10** | +6 |
| **Chilometri Totali Tracciati** | 21,716 km | 21,778 km | **27,361 km** | +2,086 km |

---

## 2. Censimento Apparati sul Territorio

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

---

## 3. Ripartizione Geografica per Frazione

La suddivisione chilometrica e infrastrutturale evidenzia l'avanzamento su **Stagno** e **Collesalvetti capoluogo**:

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

Tratte e cantieri principali per frazione:

- **Stagno:** Cantiere 2 completato, anello nord del Cantiere 4 completato e ramo sud ancora pianificato. Quattro ARLO censiti.
- **Collesalvetti (Centro):** Cantiere 1 (Ord. 88/95), primo ARLO posato, hub rotatoria completato e soffiaggio della fibra osservato sull’anello primario.
- **Vicarello:** Dorsale urbana e centrale di commutazione locale.
- **Guasticce:** Tratta dorsale primaria di collegamento.
- **Altro / non attribuito:** Dorsale INFRATEL BUL, opera sulla Backbone; la Centrale Feeder esterna (Comune di Livorno) è riportata a parte e non è inclusa negli apparati comunali.

---

## 4. Registro dei Cantieri e delle Ordinanze di Polizia Municipale

L'incrocio tra gli atti formali pubblicati sull'Albo Pretorio e i riscontri dei sopralluoghi sul terreno permette di documentare lo stato reale dei lavori, separando i termini dell'ordinanza dagli scostamenti effettivi.

```
NOTE METODOLOGICHE SULLA NUMERAZIONE DEGLI ATTI:
Nel Comune di Collesalvetti ciascuna ordinanza riceve due identificativi distinti:
1. Numero interno di settore della Polizia Municipale (es. P.M. n. 88, n. 95, n. 105, n. 110, n. 111 o n. 112)
2. Numero di Registro Generale del Comune (es. Reg. Gen. 95, 102/104, 105, 110, 111 o 112)
Per garantire la massima trasparenza, questo osservatorio cita sempre entrambi i numeri.
```

### Ordinanze Ufficiali Identificate

#### 1. Cantiere 2 - Stagno (Nuova Espansione FTTH) & Proroga
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 95/2026 (**Registro Generale n. 102/104/2026**) + **Ordinanza PM n. 111 del 16/10/2026 (Proroga)**
- **Richiedente:** Fastweb S.p.A. per conto della rete FTTH FiberCop
- **Autorizzazione Tecnica:** Autorizzazione Settore Tecnico n. 17/2026 del 16/07/2026
- **Periodo da Ordinanza:** Dal **21/09/2026** al **23/10/2026** (prorogato di 5 giorni lavorativi con Ord. 111 per completamento minitrincee secondarie e chiusura pozzetti attorno all'ARLO, fascia feriale 08:00 – 18:00)
- **Vie Coinvolte:** Via Romita sud, Via De Gasperi, Via Machiavelli, Via XXV Aprile, Piazza Di Vittorio, Via Don Verità, Via 8 Marzo
- **Lunghezza Tratta:** 1,48 km stimati
- **Stato lavori (rilievo 05/11/2026)**. Opere civili completate su tutte le quattro tratte censite.
- **Armadi ottici**. Il quarto ARLO è stato installato accanto a `S [07] ARL` e attende verifica del numero. Si aggiunge a `S [27]`, `S [28]` e all’armadio senza etichetta accanto a `S [04] ARL`.
- **File Documentale:** [`data/ordinanze/ordinanza_102_2026_stagno_cantiere2.pdf`](data/ordinanze/ordinanza_102_2026_stagno_cantiere2.pdf)

#### 2. Cantiere 3 - Stagno (Via Aiaccia / Via Umbria)
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 105/2026 (**Registro Generale n. 105**) + **Concessione Suolo n. 77/2026**
- **Richiedente:** Fastweb S.p.A. per conto della rete FTTH FiberCop
- **Occupazione Suolo:** Concessione per 60 mq di suolo pubblico
- **Periodo Autorizzato:** Dal **19/10/2026** al **23/10/2026** (5 giorni feriali, 08:00 – 18:00)
- **Vie Coinvolte:** Via Aiaccia e Via Umbria
- **Lunghezza Tratta:** 3,48 km complessivi
- **Stato Lavori:** **Autorizzato / Avvio programmato.**
- **Nota Cartografica:** L'innesto sud di Via Aiaccia verso la direttrice provinciale costituisce il punto di raccordo con la tratta dorsale SP555 autorizzata a luglio 2026.

#### 3. Cantiere 4 - Stagno (Nuova Espansione Sud/Ovest)
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 110/2026 (**Registro Generale n. 110**)
- **Richiedente:** Fastweb S.p.A. per conto della rete FTTH FiberCop
- **Autorizzazione Tecnica:** Autorizzazione Settore Tecnico n. 26/2026
- **Periodo Autorizzato:** Dal **26/10/2026** al **20/11/2026** (fascia feriale 08:00 – 18:00)
- **Vie Coinvolte:** Via Marx, Via Curiel (lato sud), Via Gobetti, Via Don Verità, Via F.lli Cervi, Via La Malfa, Via Verga, Via Berlinguer
- **Lunghezza Tratta:** 2,052 km (quattro tratte censite)
- **Stato lavori**. Opere civili completate sulle quattro tratte, compreso il ramo di Via Don Giovanni Verità, come verificato il 20/11/2026.

#### 4. Ripristino Definitivo Manto Stradale - Via Fratelli Rosselli (Stagno)
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 112 del 16/10/2026 (**Registro Generale n. 112**)
- **Richiedente:** Fastweb S.p.A. per conto della rete FTTH FiberCop
- **Autorizzazione Tecnica:** Autorizzazione Settore Tecnico n. 10/2026
- **Periodo Autorizzato:** Dal **19/10/2026** al **24/11/2026** (fascia feriale 08:00 – 18:00)
- **Vie Coinvolte:** Via Fratelli Rosselli
- **Oggetto:** Fresatura e ripristino del tappeto d'usura definitivo sulle trincee FTTH realizzate a maggio-giugno 2026
- **Stato Lavori:** **In avvio lunedì 19/10.**

#### 5. Cantiere 1 - Collesalvetti Centro
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 88 del 02/09/2026 (**Registro Generale n. 95**)
- **Richiedente:** Fastweb S.p.A. per conto della rete FTTH FiberCop
- **Periodo da Ordinanza:** Dal **14/09/2026** al **02/10/2026** (fascia feriale 08:00 – 18:00)
- **Stato Giuridico:** **Termini scaduti il 02/10/2026.**
- **Rilievo di Campo (Snapshot 6 al 05/11/2026):**
  - **Tratte eseguite (Sud-Est):** Via del Valico a Pisa, Via Peppino Impastato, Via di Cerretello e anello di raccordo rotatoria (`Cantiere 1 AGGIUNTO`, 71,8 m) completate con minitrincea sigillata (microtubi *Fender 4x10/14*), posa di 4 pozzetti FiberCop e montaggio del **primo ARLO cittadino** (`C [] ARLO`, futuro ARLO 01) alla rotatoria Via Roma / Via Nenni / Via Ciampi.
  - **Progettazione esecutiva**. Marcature e tecnici osservati su una tratta, soffiaggio della fibra nei pozzetti sull’altra. Su due ulteriori tratte è probabile il riuso di pozzetti e cavidotti SIP/Telecom.
- **File Documentale:** [`data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf`](data/ordinanze/ordinanza_95_2026_collesalvetti_cantiere1.pdf)

#### 6. Cantiere 2 - Collesalvetti Centro
- **Atto ufficiale**. Ordinanza P.M. n. 118/2026 (Reg. Gen. 125/2026, Aut. Tecnica n. 28/2026) e Concessione Suolo n. 86/2026 (60 m², 19 giorni).
- **Finestra autorizzata**. Dal 16/11/2026 al 04/12/2026, nei giorni feriali dalle 08:00 alle 18:00.
- **Vie interessate**. Via Roma (tra le rotatorie di Via Nenni e Via Europa), Via del Valico a Pisa, Via del Vione e Via Guido Rossa.
- **Rilievo del 20/11/2026**. Tratto basso di Via del Valico a Pisa eseguito, con tre tratte ancora in progettazione esecutiva. Secondo ARLO del capoluogo installato accanto a C [01] ARL in Via Roma.
- [PDF dell’ordinanza](data/ordinanze/17991_AltreOrdinanze_Copia_125_2026.pdf)
- [PDF della concessione](data/ordinanze/pdf/2026-11-11_COLLE_CONC_86_Fibercop_Collesalvetti.pdf)

#### 7. Lavori di Ripristino Manto Stradale (Conclusi) - Stagno
- **Atto Ufficiale:** Ordinanza Polizia Municipale n. 70 del 16/07/2026 (**Registro Generale n. 75**)
- **Vie Coinvolte:** Via Marx, Via Guerrazzi, Via La Malfa
- **Lunghezza Tratta:** 0,85 km
- **Stato Lavori:** **Conclusi formalmente e sul campo.**
- **File Documentale:** [`data/ordinanze/ordinanza_75_2026_stagno_ripristino.pdf`](data/ordinanze/ordinanza_75_2026_stagno_ripristino.pdf)

---

## 5. Tratte Rilevate "Da Collegare a Ordinanza"

In conformità ai principi di trasparenza del progetto civico, rimane una sola tratta geospaziale non associata a ordinanza di viabilità comunale:

1. **Opera sulla Backbone (Luglio 2026):**
   - Tratta lineare di **0,519 km** (519 metri) situata ad ovest del confine comunale.
   - Dorsale di interconnessione interurbana verso Livorno lungo la viabilità extraurbana (SP555).

---

## 6. Dichiarazione d'Indipendenza e Metodologia Civica

Questo osservatorio è un'iniziativa informativa indipendente senza scopo di lucro, gestita da cittadini ed esperti di telecomunicazioni. Non è sponsorizzato né affiliato con il Comune di Collesalvetti, con la Polizia Municipale, né con le società FiberCop, Telecom Italia, Fastweb o Open Fiber.

Tutti i dati cartografici e le tabelle vengono rilasciati con licenza aperta per consentire a cittadini, comitati di quartiere e amministratori di verificare lo stato reale dei servizi di connettività sul territorio comunale.
