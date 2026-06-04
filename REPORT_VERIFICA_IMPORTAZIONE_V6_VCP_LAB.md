# Verifica importazione (campione)

- Data: 2026-02-06T18:23:05Z
- PDF pages: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json` (pagine: **1730**)
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v6_inline_farmaci_it.json` (formato: **it**) (voci: **708**)

## Integrità

- PageNumber mancanti nel PDF: **0**
- Duplicati page_number nel DB: **0**
- Pagine con testo vuoto (tra le voci): **0**
- Full_text ≠ PDF text (token-set): **0**

## Sezioni (estrazione)

- Voci con solo TESTO_COMPLETO/full_text: **2**

## Titoli / tipo contenuto

- Titoli sospetti (contengono 'Blackwell/Five-Minute/Consult'): **0**
- Nota: questi titoli possono derivare da front-matter/appendici oppure da regex di estrazione titolo non robusta.

- content_type nel DB:
  - disease: 708

- content_type inferito dal testo (euristica):
  - disease: 708

- Mismatch DB vs inferito (campione, max 20): **0**

## Campione voci

| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |
|---:|---|---|---:|---:|---:|
| 182 | Uveite anteriore: cani | orig: Anterior Uveitis—Dogs | disease | ✅ | ✅ | 14 |
| 204 | Aspergillosi, invasiva disseminata | orig: Aspergillosis, Disseminated Invasive | disease | ✅ | ✅ | 10 |
| 234 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | orig: Atrioventric… | disease | ✅ | ✅ | 12 |
| 280 | Bronchiectasie | orig: Bronchiectasis | disease | ❌ | ✅ | 19 |
| 396 | Malformazioni spinali e vertebrali congenite (continua) | orig: Congenital Spin… | disease | ✅ | ✅ | 15 |
| 752 | Iperadrenocorticismo (sindrome di Cushing) – Cani (continua) | orig: Hyperadren… | disease | ✅ | ✅ | 2 |
| 840 | Tossicosi da droghe illecite/di club | orig: Illicit/Club Drug Toxicosis | disease | ✅ | ✅ | 16 |
| 902 | Malattia di Legg-Calvé-Perthes | orig: Legg–Calvé–Perthes Disease | disease | ✅ | ✅ | 20 |
| 1134 | Petto escavato | orig: Pectus Excavatum | disease | ✅ | ✅ | 11 |
| 1194 | Cistite polipoide (continua) | orig: Polypoid Cystitis (continued) | disease | ✅ | ✅ | 4 |
| 1290 | Tossicosi rodenticida: brometalina | orig: Rodenticide Toxicosis—Bromethalin | disease | ✅ | ✅ | 18 |
| 1432 | Carcinoma a cellule di transizione | orig: Transitional Cell Carcinoma | disease | ✅ | ✅ | 15 |

---
Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati.
