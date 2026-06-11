# Verifica importazione (campione)

- Data: 2026-06-11T13:28:44Z
- PDF pages: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json` (pagine: **1730**)
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json` (formato: **it**) (voci: **1733**)

## Integrità

- PageNumber mancanti nel PDF: **1060**
- Duplicati page_number nel DB: **1059**
- Pagine con testo vuoto (tra le voci): **0**
- Full_text ≠ PDF text (token-set): **0**

## Sezioni (estrazione)

- Voci con solo TESTO_COMPLETO/full_text: **0**

## Titoli / tipo contenuto

- Titoli sospetti (contengono 'Blackwell/Five-Minute/Consult'): **0**
- Nota: questi titoli possono derivare da front-matter/appendici oppure da regex di estrazione titolo non robusta.

- content_type nel DB:
  - disease: 923
  - farmaco: 689
  - procedure: 94
  - lab_test: 27

- content_type inferito dal testo (euristica):
  - disease: 673

- Mismatch DB vs inferito (campione, max 20): **0**

## Campione voci

| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |
|---:|---|---|---:|---:|---:|
| 186 | Tossicosi antidepressiva – Triciclici | orig: Antidepressant Toxicosis—Tricyclic | disease | ✅ | ✅ | 19 |
| 210 | Asma, bronchite – Gatti | orig: Asthma, Bronchitis—Cats | disease | ❌ | ✅ | 11 |
| 244 | Babesiosi | orig: Babesiosis | disease | ❌ | ✅ | 7 |
| 290 | Infezioni da coronavirus canino | orig: Canine Coronavirus Infections | disease | ❌ | ✅ | 17 |
| 420 | Sequestro corneale: gatti | orig: Corneal Sequestrum—Cats | disease | ✅ | ✅ | 14 |
| 796 | Gastropatia ipertrofica del piloro, cronica | orig: Hypertrophic Pyloric Gastro… | disease | ✅ | ✅ | 20 |
| 890 | Zoppia | orig: Lameness | disease | ❌ | ✅ | 15 |
| 950 | Tumori delle ghiandole mammarie – Cani | orig: Mammary Gland Tumors—Dogs | disease | ❌ | ✅ | 9 |
| 1192 | Polifagia | orig: Polyphagia | disease | ❌ | ✅ | 7 |
| 1254 | Pitiosi | orig: Pythiosis | disease | ❌ | ✅ | 14 |
| 1352 | Sarcoma dei tessuti molli | orig: Soft Tissue Sarcoma | disease | ✅ | ✅ | 16 |
| 1504 | Malattia Vestibolare, Geriatria-Cani | orig: Vestibular Disease, Geriatric—Dogs | disease | ❌ | ✅ | 19 |

---
Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati.
