# Cronologia Rilievi Geospaziali (Snapshot KML)

Registro delle versioni dei dati cartografici della rete FTTH e cantieri nel Comune di Collesalvetti (LI).

---

## Snapshot 10 — Rilievo del 15 dicembre 2026
- **File sorgente** `data/kml_snapshots/FTTH Collesalvetti_Snapshot10.kml` (rimosso il flag `<visibility>0</visibility>` a livello Document).
- **Feature totali censite:** **110** (50 punti, 50 linee, 10 poligoni) — +14 aggiunte, 20 modificate, 0 rimosse rispetto a Snapshot 9.
- **Sviluppo lineare tracciato** **27,361 km** (+2,086 km da Z.I. La Chiusa Estracom e raccordo finale Vicarello).
- **Apparati censiti (Snapshot 10):** **38** nel territorio comunale (24 ARL, 7 ARLO, 7 centrali) e un feeder esterno.
- **Centrali TLC — Sync XGS-PON 10 Gbit/s:** `03B291C7F3419DB5DFC8` (Stagno, ACL `58602A`) attivata in **XGS-PON 10G** dal `07/12/2026`; `01B27264D9419D7C94C9` (Collesalvetti, ACL `58601M`) conferma XGS-PON attiva dal `26/01/2026`.
- **Vicarello — Primo Maxi ARLO 384 & Topologia Case Rosa:** Aggiunto `0183371C5543A05D6F10` (`V [] ARLO`, installato `12/12/2026`, previsto Gen–Feb 2027), raccordo `0F7AC2521E43A0A470E7` (~12,4 m), pozzetto SIP centrale `0AA552559043A0AE1EEF` e poligoni `Area Coperta Vicarello` / `Area NON Coperta Vicarello`. Confermate le 2 dorsali interne Case Rosa (`civil_works_done`) e i 7 raccordi PTE (rimosso il prefisso `[?]`).
- **FTTH Commerciale (Estracom) & Zone Industriali:** Aggiunti i 3 poligoni industriali (`Zona Industriale "La Chiusa"`, `Zona Industriale "Stagno"`, `Zona Industriale "Ex C.M.F."`), le 5 tratte FTTH Business Estracom in Z.I. La Chiusa avviate il `14/12/2026` (~2,074 km totali), `Area NON Coperta Guasticce`, e rifinito il confine orientale di `Area Coperta Stagno` per escludere `Z.I. Stagno`.
- **Collesalvetti Capoluogo — Ripristino bituminoso & Circet Italia:** Verificato il `10/12/2026` il ripristino dell'asfalto su 5 tratte di Cantiere 1 & 2 (inclusa la tratta finale I.C. Anchise Picchi del `07/12/2026`); tecnici **Circet Italia** attivi in giunzione ottica sull'ARLO Rotatoria (`LIVOITA0061`).
- **Tassonomia `network_segment`:** Tutte le feature sono classificate in `ftth_residential`, `ftth_commercial`, `ftth_institutional`, `backbone_transport` e `passive_support`.
- **Wholesale CSV (07/12 e 14/12/2026):** Aggiunto `data/wholesale/ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261214.csv` con **10 CRO attivi** sul Comune (**7** su ACL `58601M` e **3** su ACL `58602A`): `LIVOITA0065` (`ATTIVO` dal `07/12/2026`, abbinato al Maxi ARLO 384 di Vicarello Case Rosa `0183371C5543A05D6F10`) e `LIVOITA0066` (`ATTIVO` dal `14/12/2026`, secondo CRO per Vicarello centro/nord in attesa di posa armadio). I CRO di Vicarello risultano attestati logicamente su `58601M` nel registro wholesale pur transitando fisicamente dalla Centrale di Frazione Vicarello (Via Volterrana).

---

## Snapshot 9 — Rilievo del 4–5 dicembre 2026
- **File sorgente** `data/kml_snapshots/FTTH Collesalvetti_snapshot9.kml`.
- **Feature totali censite:** **96** (48 punti, 44 linee, 4 poligoni) — +19 aggiunte, 7 modificate, 0 rimosse rispetto a Snapshot 8.
- **Sviluppo lineare tracciato** **25,275 km** (+0,602 km netti da Vicarello Case Rosa e raccordi Cantiere 2 Collesalvetti).
- **Apparati censiti (Snapshot 9):** **37** nel territorio comunale (24 ARL, 6 ARLO, 7 centrali) e un feeder esterno.
- **Vicarello — Avvio cantiere FTTH ("Case Rosa", Via Giovanni Falcone).** Attivato il comparto di Vicarello con 17 nuovi elementi rilevati dal 2 dicembre 2026 via riuso di cavidotti e pozzetti SIP/Telecom esistenti senza scavi stradali: 2 dorsali interne (`0EE86AF60F437763D920`, `0EE9DE3BB143776E85EB`), 7 raccordi pozzetto–PTE, 6 pozzetti SIP/Telecom e 2 bobine di cavo (`074AC561CE43777818A4` Tecnikabel 144 fibre, `08FD5A6F0D4377787C4F` Prysmian 24 fibre).
- **Collesalvetti Capoluogo — `C [14] ARLO` e Cantiere 2.** `0667475FB04339508B70` rinominato da `C [] ARLO` a `C [14] ARLO` (etichetta ufficiale 14 verificata il 27/11) e associato a `LIVOITA0062` (`58601M`, `ATTIVO` dal 09/11). Nel Cantiere 2 (Ord. P.M. 118/2026, scadenza 04/12): `031048DE5942FB3FB694` e `0AFA98819242FB416540` passano a `Cantiere 2 ESEGUITO`, aggiunti `00FDE72DB8435E807A3F` e `070431457A435E825D6A` (`Cantiere 2 ESEGUITO`), mentre `044555C2D642FB404208` resta `Cantiere 2 PROG. ESECUTIVA` con segni pre-scavo al 04/12.
- **Collesalvetti Cantiere 1 — Riuso pozzetti SIP.** `0C11108026419D776229` passa a `Cantiere 1 ESEGUITO` (riuso pozzetti SIP preesistenti); `099D51459541BFC79191` e `0B6DD449B041BFC99520` passano a `Cantiere 1 ESEGUITO?` (`probable_sip_reuse_done`).
- **Wholesale e audit pre-vendita (23/11 e 04/12).** Aggiunto `LIVOITA0064` (`58601M`, `ATTIVO` dal 23/11/2026) in `data/wholesale/ELENCO_CRO_CNO_SOLO_COLLSALVETTI_20261123.csv` (8 CRO totali attivi sul comune). Audit `fiberfinder.it` / `fibercop.com` del 04/12/2026 registrato in `data/commercial_availability.json`.

---

## Snapshot 8 — Rilievo del 20 novembre 2026
- **File sorgente** `data/kml_snapshots/FTTH Collesalvetti_snapshot8.kml`.
- **Feature totali censite:** **77** (40 punti, 33 linee, 4 poligoni)
- **Sviluppo lineare tracciato** **24,673 km**. Nessuna geometria esistente modificata e nessun Placemark rimosso.
- **Apparati censiti (Snapshot 8):** **37** nel territorio comunale (24 ARL, 6 ARLO, 7 centrali) e un feeder esterno.
- **Via Roma, Collesalvetti.** Aggiunto `0667475FB04339508B70`, secondo ARLO 384 del capoluogo. Installato il 20/11 su plinto in calcestruzzo accanto a C [01] ARL. Numerazione esterna in attesa.
- **Cantiere 2, Collesalvetti.** `0DE7916F26423746716E` rinominato `Cantiere 2 ESEGUITO` e visualizzato in verde (`#388e3c`). Nel tratto basso di Via del Valico a Pisa il nuovo pozzetto è posato e la minitrincea è sigillata. Il calcestruzzo perimetrale è in maturazione. Le altre tre tratte restano in progettazione esecutiva fino al 04/12 nel periodo di validità dell’Ordinanza P.M. 118/2026 e della Concessione Suolo 86/2026.
- **Cantiere 4, Stagno.** `0766EAF8C74270D6924F`, `012D8BFFFE4270DC0BCC` e `0B718B800C4270DCE3E0` verificati come eseguiti e visualizzati in verde (`#388e3c`). Tutte e quattro le tratte dell’Ordinanza 110/2026 hanno completato le opere civili.
- **Stili e visibilità.** Google Earth ha rigenerato diversi ID di stile. Quattordici tratte già completate passano dal verde petrolio (`#00796b`) al verde (`#388e3c`) senza cambio di stato. `08927D586B41BFCD66AB` è visibile per impostazione predefinita. Nei due KML archiviati il Placemark è privo del tag di visibilità.
- **Wholesale e verifiche ai civici.** L’estratto comunale del [CSV ufficiale del 16/11](https://market.fibercop.com/tw_servizi/bitstream-nga/) conferma `LIVOITA005X`, `LIVOITA0062` e `LIVOITA0063` attivi dal 09/11. `LIVOITA0062` è l’abbinamento provvisorio per il nuovo ARLO di Via Roma. Le verifiche commerciali comunicate con il rilievo sono registrate in `data/commercial_availability.json`.

---

## Snapshot 7 — Rilievo del 5 Novembre 2026
- **File sorgente** `data/kml_snapshots/FTTH Collesalvetti_snapshot7.kml`.
- **Feature totali censite:** **76** (39 punti, 33 linee, 4 poligoni)
- **Sviluppo lineare tracciato** **24,673 km** (+888 m rispetto a Snapshot 6).
- **Apparati censiti (Snapshot 7):** **36** nel territorio comunale (24 ARL, 5 ARLO, 7 centrali) e un feeder esterno.
- **Cantiere 2 Collesalvetti**. Aggiunte tre tratte (`031048DE5942FB3FB694`, `044555C2D642FB404208`, `0AFA98819242FB416540`). La tratta `0DE7916F26423746716E` passa dal Cantiere 1 al Cantiere 2 conservando la geometria. Le quattro tratte sono gialle (`#ffd700`) perché gli scavi devono ancora iniziare e sono collegate all'Ordinanza P.M. n. 118/2026.
- **Copertura Collesalvetti**. L'anello del poligono `08927D586B41BFCD66AB` passa da 25 a 31 coordinate, compresa la chiusura, e raggiunge latitudine 43,599113.

---

## Snapshot 6 — 5 Novembre 2026
- **File sorgente** `data/kml_snapshots/FTTH Collesalvetti_snapshot6.kml`.
- **Feature totali censite:** **73** (39 punti, 30 linee, 4 poligoni)
- **Sviluppo lineare tracciato** **23,785 km** (−55 m rispetto a Snapshot 5).
- **Apparati censiti (Snapshot 6):** **36** nel territorio comunale (24 ARL, 5 ARLO, 7 centrali) e un feeder esterno.
- **Struttura**. Aggiunti tre placemark (ARLO `0CE71FCC7C42E8337724`, deposito `0AA9E55F2D42E8971D5F`, anello nord `0C7715154E42E8361D89`). Rimosso il segmento Collesalvetti `02442DD76E41BFC6C1C1` (44,6 m). Il poligono `08927D586B41BFCD66AB` acquisisce il flag KML `visibility=0`; la geometria è invariata.
- **Geometria**. L’anello nord completato del Cantiere 4 misura 733,9 m; il ramo di Via Don Giovanni Verità `0766EAF8C74270D6924F` è accorciato a 445,8 m. I due tracciati hanno un intervallo di circa 7,3 m tra gli estremi. L’anello conserva un incrocio puntuale già presente nel percorso originario.
- **Stati**. Tre ulteriori tratte del Cantiere 2 risultano completate. Due tratte del Cantiere 1 passano alla progettazione esecutiva, con soffiaggio osservato su una di esse. Su due ulteriori tratte è probabile il riuso dei cavidotti SIP/Telecom. Gli ARL `C [9605]` e `C [9606]` diventano `C [05]` e `C [06]`.
- **Stili**. I riferimenti agli stili gestiti sono rigenerati nel KML. La mappa applica il blu `#007cf5` alle due tratte in progettazione esecutiva (colore KML `#f57c00` dopo conversione ABGR). Le tratte dedicate mantengono il colore KML `ff9f3f30`, reso in CSS come `#303f9f`.

---

## Snapshot 5 — 17 Ottobre 2026
- **File sorgente:** `data/kml_snapshots/FTTH Collesalvetti_snapshot5.kml`
- **Feature totali censite:** **71** (37 punti, 30 linee, 4 poligoni)
- **Sviluppo lineare tracciato:** **23,840 km** (+2,063 km netti da Cantiere 4 Stagno)
- **Apparati censiti (Snapshot 5):** **35** nel territorio comunale (24 ARL, 4 ARLO, 1 centrale comunale, 6 centrali di frazione) + 1 esterno (Centrale Feeder, Livorno). Conteggi in `data/stats.json`, metodologia in `docs/APPARATI_RECOUNT.md`.
- **Novità principali:**
  - **Stagno - Inserimento Cantiere 4 (Ordinanza PM n. 110/2026, Aut. Tecnica n. 26/2026):**
    - Censite 3 nuove tratte lineari (`0766EAF8C74270D6924F`, `012D8BFFFE4270DC0BCC`, `0B718B800C4270DCE3E0`) per complessivi **2,063 km** di infrastruttura secondaria.
    - Comparto interessato: Via Marx, Via Curiel (lato sud), Via Gobetti, Via Don Verità, Via F.lli Cervi, Via La Malfa, Via Verga, Via Berlinguer.
    - Finestra lavori programmata: dal **26/10/2026** al **20/11/2026**.
  - **Stagno - Espansione Poligoni di Copertura:**
    - `Area Coperta Stagno` (`0F2DA583D541C062FA84`) espansa da 37,17 ha a **71,64 ha** (0,7164 km²) per inglobare a sud e a ovest i comparti Cantiere 3 e Cantiere 4.
    - `Area NON Coperta Stagno` (nuovo ID `095490C3EE4270E4B838` che sostituisce il vecchio `07BBF594BC41C065D329`) ridotta a una stretta striscia orientale lungo la ferrovia (4,46 ha, coordinate lon 10.3547 - 10.3576).
    - Tasso di copertura territoriale di Stagno salito al **94,1%**.
  - **Stagno - Proroga Cantiere 2 (Ordinanza PM n. 111 del 16/10/2026):**
    - Estensione di 5 giorni lavorativi del termine di validità dell'Ordinanza 95/104/2026 dal **17/10/2026** al **23/10/2026** per consentire il completamento delle minitrincee secondarie e il getto/chiusura dei 6 pozzetti in calcestruzzo attorno al nuovo ARLO di Via Romita / Via XXV Aprile.
  - **Stagno - Ripristino Manto Stradale Fase 1 (Ordinanza PM n. 112 del 16/10/2026):**
    - Disciplina viaria per fresatura e asfaltatura a caldo definitiva sulle trincee FTTH realizzate a maggio-giugno 2026 in **Via Fratelli Rosselli** (finestra operativa: **19/10/2026 - 24/11/2026**, Aut. 10/2026).
  - **Allerta Viabilità - 3 Cantieri Concomitanti a Stagno (19–23 Ottobre 2026):**
    - Da lunedì 19 ottobre sovrapposizione temporale di 3 interventi stradali: Cantiere 2 prorogato, Cantiere 3 (Via Aiaccia / Via Umbria) e Ripristini Via Rosselli.
  - **Sincronizzazione Stili e Colori KML:**
    - Rilevato e sincronizzato il nuovo stile linea `ff9f3f30` (codice colore CSS `#303f9f`) applicato a `Tratto Scuole Connesse` e `Tratto Sanità Connesse`.

---

## Snapshot 4 — 11 Ottobre 2026
- **File sorgente:** `data/kml_snapshots/FTTH Collesalvetti_snapshot4.kml`
- **Feature totali censite:** **68** (37 punti, 27 linee, 4 poligoni)
- **Sviluppo lineare tracciato:** **21,780 km** (+64 m netti da anello raccordo rotatoria e nuove tratte)
- **Apparati censiti (Snapshot 4):** **35** nel territorio comunale (24 ARL, 4 ARLO, 1 centrale comunale, 6 centrali di frazione) + 1 esterno (Centrale Feeder, Livorno). Conteggi in `data/stats.json`, metodologia in `docs/APPARATI_RECOUNT.md`.
- **Novità principali:**
  - **Collesalvetti Capoluogo - Primo ARLO e Hub Rotatoria:**
    - Posato il **primo armadio ottico FiberCop del capoluogo** (`C [] ARLO`, futuro ARLO 01) alle coordinate `[10.475255, 43.593980]`, situato nell'aiuola/marciapiede della rotatoria tra Via Roma, Via Nenni e Via Piero Ciampi.
    - Stato: `Installato (Opere civili completate - In attesa di soffiaggio fibra/PTE)`.
    - Dettagli tecnici: Plinto gettato, cabinet montato, **4 pozzetti di smistamento FiberCop** posati a corona della rotatoria e raccordati ai cavidotti storici TIM.
    - **Tratta Eseguita Sud-Est (Cantiere 1):** Convalidate come completate le tratte su Via del Valico a Pisa, Via Peppino Impastato, Via di Cerretello e l'anello di raccordo rotatoria (`Cantiere 1 AGGIUNTO`, 71,8 m). Tipologia di posa: minitrincea sigillata (microtubi *Fender 4x10/14*) + riuso cavidotti storici TIM.
    - **Tratta Non Eseguita Nord-Ovest (Via Nenni):** Mantenuto il layer non eseguito (marcature spray blu a terra). Nota aggiornata: *Termini Ordinanza 88/2026 scaduti il 02/10; in attesa di nuova ordinanza viaria / proroga per il comparto Via Nenni*.
  - **Stagno - Parco ARLO e Chiusura Cantiere 2:**
    - Censimento complessivo degli armadi ottici di Stagno attestato a **3 nodi ARLO mappati** (`S [27]`, `S [28]` e il nuovo `S [] ARLO` privo di etichetta numerica posato in affiancamento al rame `S [04] ARL` all'angolo Via Romita / Via XXV Aprile).
    - Distinzione chiarita tra i **6 armadi rame storici ARL** (S [02]...S [07]) e i **3 armadi ottici FTTH ARLO** posati finora nella frazione.
    - Confermato e validato l'ARLO privo di etichetta posato in affiancamento al rame `S [04] ARL` (`[10.353902, 43.589311]`) su Via Romita / angolo Via XXV Aprile.
    - Stato armadi Stagno: `Infrastrutturati / In fase di cablaggio e predisposizione secondaria`.
    - **Cantiere 2 (Ord. 104/2026, 05/10 - 17/10):** Stato `In completamento (Posa condotte completata, 6 pozzetti in fase di getto/chiusura finale)`. Rilevata e convalidata tratta completata su Via Romita sud e Via XXV Aprile (`Cantiere 2 ESEGUITO`, 292,9 m).
  - **Stagno - Cantiere 3 Autorizzato (Ord. 105/2026 + Concessione Suolo 77/2026):**
    - Tratte lungo Via Aiaccia e Via Umbria (4 tratte lineari per 3,475 km).
    - Finestra temporale autorizzata: `19/10/2026 - 23/10/2026` (5 giorni feriali, occupazione 60 mq).
    - Stato: `Autorizzato / Avvio programmato`.
    - Nota cartografica: Innesto sud di Via Aiaccia verso la direttrice provinciale come punto di raccordo con la tratta dorsale SP555 autorizzata a luglio 2026.
- **Avanzamento Complessivo:**
  - **Collesalvetti Centro:** incremento al **41,5%** di avanzamento infrastrutturale (grazie a primo ARLO, hub rotatoria e tratte Sud-Est).
  - **Stagno:** consolidamento all'**86,4%** di avanzamento (3 nodi ARLO censiti su 6 ARL rame, chiusura imminente Cantiere 2 e Cantiere 3 programmato).
  - **Comune di Collesalvetti (Globale):** avanzamento complessivo attestato al **62,8%** (in netta crescita rispetto al 52,4% di inizio mese).

---

## Snapshot 3 — 04 Ottobre 2026
- **File sorgente:** `data/kml_snapshots/rilievo_snapshot3.kml`
- **Feature totali censite:** **63** (34 punti, 25 linee, 4 poligoni)
- **Sviluppo lineare tracciato:** **21,716 km**
- **Apparati censiti (Snapshot 3):** **32** nel territorio comunale (23 ARL, 2 ARLO, 1 centrale comunale, 6 centrali di frazione) + 1 esterno (Centrale Feeder, Livorno). Il 34° punto (`Coppie di corrugati scoperti`) è un punto di infrastruttura, non un apparato. Conteggi in `data/stats.json`, metodologia in `docs/APPARATI_RECOUNT.md`.
- **Novità principali:**
  - **Aggiornamento Cantiere 1 (Collesalvetti Centro):** suddivisione in 2 tratte verificate come eseguite (`Cantiere 1 ESEGUITO`, sopralluoghi 29/09 e 03/10 con riscontro di minitrincee, corrugati e pozzetti FiberCop) e 5 tratte (`Cantiere 1 NON ESEGUITO`, solo segni spray blu su asfalto).
  - **Aggiornamento Cantiere 2 (Stagno Centro):** slittamento finestra lavori al 05/10 - 17/10 (rispetto all'originario 21/09 - 16/10 previsto dall'Ord. 102/2026).
  - **Nuovo Cantiere 3 (Stagno / Via Aiaccia):** censite 4 tratte per complessivi 3,475 km previste per il 19/10 - 23/10. *Nota: privo di ordinanza comunale formalmente collegata nel tracker.*
  - **Seconda tratta INFRATEL BUL:** +3,462 km di dorsale pubblica per il rilegamento delle centrali collinari di Parrana San Martino e Parrana San Giusto. Totale dorsale BUL a 9,995 km.
  - **Completamenti di posa Stagno:** 4 nuove tratte secondarie (+0,828 km), totale tratte Stagno a 3,008 km.
  - **Opera sulla Backbone (07/2026):** tratta di dorsale di 519 m a ovest di Stagno. *Da collegare a un'ordinanza.*
  - **Riconoscimento apparati:**
    - Identificato armadio ottico FiberCop `S [28] ARLO` (ex `S [0?] ARLO`).
    - Censito nuovo armadio ottico FiberCop `S [27] ARLO` a Stagno.
    - Censito armadio rame `S [03] ARL` a Stagno (risolve il gap numerico di frazione).
    - Censita `Centrale Feeder` esterna (Livorno) di alimentazione a monte della rete comunale.
- **Aree e superfici:**
  - Stagno: 37,17 ha coperti su 46,30 ha perimetrati (80,28%).
  - Collesalvetti Centro: 20,55 ha coperti su 66,15 ha perimetrati (31,07%).

---

## Snapshot 2 — 10 Settembre 2026
- **File sorgente:** `data/kml_snapshots/rilievo_snapshot2.kml`
- **Feature totali censite:** **49** (31 punti, 14 linee, 4 poligoni)
- **Sviluppo lineare tracciato:** **13,503 km**
- **Novità rispetto a Snapshot 1:**
  - Censimento del nuovo **Cantiere 2 - Stagno** autorizzato dall'Ordinanza P.M. n. 95 (Reg. Gen. 102/2026) del 10/09/2026 (+1,43 km di scavi su 6 vie).
  - Espansione del poligono di copertura a Stagno da 28,65 ha a **37,17 ha** (+29,7% di superficie, tasso al 80,3%).

---

## Snapshot 1 — Rilievo Iniziale Storico
- **File sorgente:** `data/kml_snapshots/rilievo_snapshot1.kml`
- **Feature totali censite:** **46** (31 punti, 11 linee, 4 poligoni)
- **Sviluppo lineare tracciato:** **12,073 km**
  - Dorsale INFRATEL BUL: 6,533 km
  - Cantieri Collesalvetti C1: 2,666 km
  - Tratte Stagno posa: 2,180 km
  - Tratto Sanità Connesse: 0,348 km
  - Tratto Scuole Connesse: 0,346 km
- **Superfici:**
  - Collesalvetti Centro: 20,55 ha coperti vs 45,59 ha non coperti (31,07%).
  - Stagno Centro: 28,65 ha coperti vs 17,29 ha non coperti (62,37%).
