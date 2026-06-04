# REPORT INTEGRAZIONE VCP LAB (V6)

- Fonte input: `Veterinary Clinical Pathology and Laboratory Diagnosis.json` (562 pagine)
- Obiettivo: split -> traduzione IT -> integrazione nel DB corrente

## 1) Split

- Comando:
  - `python split_json_by_tokens.py "Veterinary Clinical Pathology and Laboratory Diagnosis.json"`
- Output:
  - `Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_001.json` (379 pagine, ~199,941 token stimati)
  - `Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_002.json` (183 pagine, ~95,268 token stimati)

## 2) Traduzione chunk

- Comando:
  - `python traduci_tutti_json.py --mode online --include-chunks --suffix _tradotto_it --resume --checkpoint-every 20 --delay 0.05 "Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_001.json" "Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_002.json"`
- Output:
  - `Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_001_tradotto_it.json`
  - `Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_002_tradotto_it.json`

## 3) Integrazione nel DB

- Mapping fonti:
  - `python aggiorna_db_con_fonti.py --baseline veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json --output veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_con_fonti_vcp_lab.json --sources "Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_001_tradotto_it.json" "Veterinary Clinical Pathology and Laboratory Diagnosis_chunk_002_tradotto_it.json" --report REPORT_MAPPING_FONTI_VCP_LAB_V6.md`
- Aggiornamenti inline:
  - `python riscrivi_db_con_aggiornamenti.py --input veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_con_fonti_vcp_lab.json --output veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_inline_farmaci_it.json --inline-only --merge-into --include-untrusted --report REPORT_TESTO_AGGIORNATO_V6_VCP_LAB.md`

## Risultati principali

- Nuovo DB con fonti:
  - `veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_con_fonti_vcp_lab.json`
- Nuovo DB finale inline:
  - `veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_inline_farmaci_it.json`
- Fonte rilevata dal parser:
  - Titolo: `Book 1.indb`
  - Categoria: `generico`
  - Voci collegate da mapping: `9` (vedi `REPORT_MAPPING_FONTI_VCP_LAB_V6.md`)
- Voci aggiornate inline in questa integrazione: `9` (vedi `REPORT_TESTO_AGGIORNATO_V6_VCP_LAB.md`)
- Delta marker inline rispetto a V5:
  - baseline: `41` voci con `[AGGIORNAMENTI_UE_INLINE]`
  - v6: `50` voci con `[AGGIORNAMENTI_UE_INLINE]`
  - nuove: `9` pagine (`104, 284, 544, 914, 924, 1008, 1354, 1434, 1460`)

## Validazione

- `python verifica_importazione_db.py --db veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_inline_farmaci_it.json --out REPORT_VERIFICA_IMPORTAZIONE_V6_VCP_LAB.md` -> OK
- `python verifica_fonti_aggiornamenti.py --baseline veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json --updated veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_inline_farmaci_it.json --out REPORT_VERIFICA_FONTI_AGGIORNAMENTI_V6_VCP_LAB.md` -> OK

## Nota qualità

- I metadati della fonte vengono identificati come `Book 1.indb`, quindi classificazione automatica meno specifica.
- Per aumentare precisione del mapping su questa fonte conviene aggiungere una regola di classificazione dedicata al base-name `Veterinary Clinical Pathology and Laboratory Diagnosis`.
