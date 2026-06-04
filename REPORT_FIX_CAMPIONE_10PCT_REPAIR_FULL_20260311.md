# Fix campione 10% repair_full - 2026-03-11

## Perimetro

- dataset: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- campione casuale: `71` voci su `708`
- seed: `20260311`
- script audit: `tmp_audit_repair_full_sample.py`
- script fix: `ripara_repair_full_sample10_pass.py`
- backup: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json.bak_sample10_20260311`

## Problemi risolti

Passata strutturale ad alta confidenza:

- metadata sezione allineati:
  - aggiunta `EXTERNAL SOURCES -> FONTI_ESTERNE` in `sezioni_disponibili.mappatura`
  - aggiunta `EXTERNAL SOURCES` in `sezioni_disponibili.inglese`
- `PREVENZIONE` ripulita da code fuse `POSSIBILI COMPLICAZIONI / CORSO PREVISTO E`: `189` sezioni
- `VEDERE_ANCHE` ripulita quando inglobava una copia di `ABBREVIAZIONI`: `40` sezioni
- caso errato di fonte esterna rimosso a pag. `498`: `2` correzioni
  - `FONTI_ESTERNE`
  - `PROCEDURE_DIAGNOSTICHE`
- fix puntuale a pag. `996`: testo di esame obiettivo rimosso da `CAUSE` e `FATTORI_RISCHIO`
- `testo_completo` riallineato alle sezioni correnti: `492` voci ricostruite per drift storico

## Esito sullo stesso campione 10%

Audit finale:

- `Major`: `0`
- `Minor`: `9`
- `OK`: `62`

I `9` casi residui non sono problemi strutturali evidenti; sono righe singole ancora classificate come `english-like` dall'euristica del campionatore, soprattutto per sigle, nomi propri o lessico tecnico misto.

## Verifiche finali

Integrità locale:

- file: `report_verifica_integrita_locale.txt`
- sezioni sospette: `0`
- righe sospette inglesi: `0`
- titoli sospetti: `0`

Importazione campione:

- file: `REPORT_TMP_VERIFY_REPAIR_FULL_SAMPLE10PASS_20260311.md`
- page mancanti nel PDF: `0`
- duplicati `page_number`: `0`
- pagine con testo vuoto: `0`
- mismatch `full_text` vs PDF text (token-set): `0`
- titoli sospetti `Blackwell/Five-Minute/Consult`: `0`
- mismatch DB vs tipo inferito: `0`

## Esito operativo

Sul 10% casuale controllato, i problemi reali emersi sono stati corretti. Il `repair_full` resta migliorabile editorialmente, ma il campione non mostra più anomalie strutturali o di mappatura.
