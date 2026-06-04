# Cleanup finale repair_full - 2026-03-11

## Intervento

Pulizia finale mirata del dataset:

- file dati: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- script usato: `ripara_repair_full_residui_finali.py`
- backup creato: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json.bak_finalresidui_20260311`

## Correzioni applicate

Passaggio 1:

- 13 sezioni corrette su 13 target
- residui sistemati: code bibliografiche, titoli "vedere anche" non tradotti, frasi cliniche residue in inglese, testo fuori sezione

Passaggio 2:

- 3 sezioni corrette su 16 target complessivi
- residui finali sistemati: una coda figura/fonte e due falsi positivi dovuti a nomi commerciali o aziendali

Sezioni toccate in totale nel passaggio finale:

- `POSSIBILI_INTERAZIONI`
- `ASSISTENZA_SANITARIA`
- `VEDERE_ANCHE`
- `MISCELLANEA`
- `DIAGNOSI_DIFFERENZIALE`
- `TRATTAMENTO`
- `SEGNI_CLINICI`
- `ALTRI_TEST_LABORATORIO`
- `FARMACI_SCELTA`
- `PREVENZIONE`

## Verifica

Controllo locale forte:

- file: `report_verifica_integrita_locale.txt`
- totale voci: `708`
- sezioni con titolo sospetto: `0`
- righe sospette inglesi: `0`
- titoli sospetti: `0`

Controllo importazione:

- file: `REPORT_TMP_VERIFY_REPAIR_FULL_FINALRESIDUI.md`
- page mancanti nel PDF: `0`
- duplicati `page_number`: `0`
- mismatch DB vs inferito (campione): `0`

## Esito operativo

Il `repair_full` risulta ora pulito anche rispetto al controllo locale aggressivo usato per intercettare residui inglesi e problemi di mappatura dei titoli sezione.
