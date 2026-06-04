# Cleanup sezioni di supporto `repair_full`

- Data: 2026-03-11
- Dataset: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Backup creato: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json.bak_support_20260311`
- Script applicato: `ripara_repair_full_support_sections.py`

## Intervento

Pulizia ad alta affidabilita su sezioni di supporto:

- traduzione di etichette residue in inglese (`ASSOCIATED CONDITIONS`, `SYNONYMS`, `ZOONOTIC POTENTIAL`, ecc.)
- taglio di code bibliografiche e risorse web fuori posto in `ABBREVIAZIONI`, `MISCELLANEA`, `PROGNOSI`, `VEDERE_ANCHE`
- traduzione di frasi brevi ricorrenti in `ATTIVITA`, `FOLLOW_UP`, `PROGNOSI`, `POSSIBILI_INTERAZIONI`, `CARATTERISTICHE_ECG`
- localizzazione delle espansioni inglesi piu frequenti in `ABBREVIAZIONI`
- rimozione di marker inline residui nelle sezioni toccate

## Statistiche script

Prima passata:

- sezioni cambiate: 833
- marker rimossi: 336
- sostituzioni sezione intera: 23
- localizzazioni: 162
- code tagliate: 518
- sezioni svuotate perche solo rumore/placeholder: 72

Micro-passata finale:

- sezioni cambiate: 147
- localizzazioni aggiuntive: 11

## Verifica finale

Controlli strutturali:

- `node --check web/app.js`: ok
- `python -m py_compile ripara_repair_full_support_sections.py`: ok
- `verifica_importazione_db.py` su 50 voci campione: 0 page mancanti, 0 duplicati, 0 mismatch tipo contenuto, 0 token-set mismatch

Riduzione rumore inglese:

- `report_verifica_integrita_locale.txt`
  - prima: 156 righe sospette inglesi
  - dopo: 42 righe sospette inglesi

Pattern residui monitorati:

- prima della cleanup supporto: numerosi `INTERNET RESOURCES`, `Suggested Reading`, `SYNONYMS`, `ASSOCIATED CONDITIONS`, `EXPECTED COURSE AND`, ecc.
- dopo la cleanup supporto: restano solo 2 occorrenze di `Consulting Editor`

Campione verificato:

- sul set campione usato da `verifica_importazione_db.py` non restano occorrenze di `INTERNET RESOURCES`, `Suggested Reading`, `SYNONYMS`, `ASSOCIATED CONDITIONS`, `ZOONOTIC POTENTIAL`, `PREGNANCY/FERTILITY`, `EXPECTED COURSE AND`, `POSSIBLE COMPLICATIONS`

## Residui noti

Restano alcuni residui sparsi, ma molto piu circoscritti:

- alcune sezioni `CAUSE` ancora con lessico inglese specialistico puntuale
- alcuni frammenti in sezioni non incluse in questa passata (`DIAGNOSI_DIFFERENZIALE`, `FATTORI_RISCHIO`, pochi casi di `VEDERE_ANCHE`)
- 2 occorrenze residue di `Consulting Editor`

## Esito operativo

Il `repair_full` ora e sensibilmente piu leggibile nelle sezioni secondarie e molto piu adatto come dataset unico per la UX.
