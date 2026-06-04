# Controllo completo repair_full - 2026-03-11

## Perimetro

Controlli eseguiti sul dataset usato dalla UX:

- `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- `web/app.js`
- script Python e test di triage locali

## Sintassi e struttura

- `python -m py_compile` su tutti i file `*.py`: OK
- `node --check web/app.js`: OK
- la UX punta in modo fisso a `repair_full`
- nessun selettore dataset attivo in `web/index.html`

## Integrità dataset

Verifica importazione completa:

- report: `REPORT_VERIFICA_IMPORTAZIONE_REPAIR_FULL_COMPLETA_20260311.md`
- page mancanti nel PDF: `0`
- duplicati `page_number`: `0`
- pagine con testo vuoto: `0`
- mismatch `full_text` vs PDF text (token-set): `0`
- titoli sospetti `Blackwell/Five-Minute/Consult`: `0`
- mismatch DB vs tipo inferito: `0`

Check locale forte:

- report: `report_verifica_integrita_locale.txt`
- sezioni con titolo sospetto: `0`
- righe sospette inglesi: `0`
- titoli sospetti: `0`

Nota sui heading sezione:

- controllo raw su tutte le 708 voci: `574` OK / `134` non allineate
- escludendo `FONTI_ESTERNE`: `656` OK / `52` non allineate
- i casi residui sono soprattutto dovuti a sezioni sintetiche o rimappate che non compaiono letteralmente nel testo PDF originale

## Audit coerenza

- report: `REPORT_AUDIT_COERENZA_REPAIR_FULL_20260311.md`
- issue totali: `157`
- mismatch `strong`: `1`
- mismatch `medium`: `0`
- placeholder sections: `139`
- english-heavy: `1`

L'audit non segnala una deriva strutturale del dataset, ma segnala ancora rumore editoriale/informativo in alcune voci. Il caso piu severo rimasto e a pag. `720`, con voce `DDC` che viene marcata come probabile disallineamento titolo-contenuto.

## Fonti e aggiornamenti

Sanity check su catalogo fonti:

- `fonti_catalogo`: `1`
- file sorgente referenziati: `2`
- file mancanti: `0`
- voci con `FONTI_ESTERNE`: `102`
- voci con aggiornamenti inline: `41`
- voci con sezione classica `AGGIORNAMENTI_UE`: `0`

## Triage / UX

Test 30 casi reali:

- report: `REPORT_TEST_TRIAGE_30_CASI_REALI_REPAIR_FULL_20260311.md`
- esito globale: `9/30 OK`
- flusso triage valido: `9/30`
- match patologia attesa top-10: `30/30`
- match patologia attesa top-1: `26/30`
- riduzione media candidati: `78%`

Benchmark stabile 120 casi:

- report: `REPORT_BENCHMARK_TRIAGE_120_REPAIR_FULL_20260311.md`
- casi valutati: `119`
- top-1 accuracy: `60.5%`
- top-3 accuracy: `80.7%`
- riduzione media candidati: `82.3%`
- riduzione mediana candidati: `90.5%`
- domande medie per caso: `7.13`
- domande non cliniche: `17.90%`
- domande con information gain > 0: `100%`
- flusso monotono: `100%`

## Esito operativo

Il `repair_full` risulta consistente e pulito come base dati della UX. I controlli strutturali sono tutti passati; il rumore inglese residuo e stato azzerato; la logica di triage resta funzionante ma non ancora sufficientemente precisa per considerare il percorso interattivo "affidabile" come output clinico di primo livello senza ulteriori affinamenti.
