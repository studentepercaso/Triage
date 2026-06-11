# Verifica aggiornamenti da nuove fonti JSON

- Data: 2026-06-11T13:29:32Z
- Baseline: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json` (voci: **708**)
- Updated: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json` (voci: **1733**)

## Integrità / differenze strutturali

- Voci updated non presenti in baseline (per pagina): **1**
- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **227**
  - Esempi:
    - Pagina 88: Aborto, interruzione della gravidanza
    - Pagina 96: Acne: gatti
    - Pagina 100: Addome acuto
    - Pagina 104: RISULTATI PATOLOGICI Dipende dall'eziologia sottostante.
    - Pagina 108: Sindrome da distress respiratorio acuto
    - Pagina 110: Vomito acuto
    - Pagina 128: Aggressione verso i bambini: cani
    - Pagina 146: Alcalosi metabolica
    - Pagina 152: Alopecia non infiammatoria: cani
    - Pagina 154: Anfetamine e tossicosi da farmaci ADD/ADHD
    - Pagina 160: Anafilassi
    - Pagina 162: Anemia da malattia renale cronica

## Copertura aggiornamenti

- Voci con `FONTI_ESTERNE`: **184**
- Voci con `AGGIORNAMENTI_UE`: **3**

## Fonti caricate (sanity check)

| Fonte | Categoria | File | Pagine | Pagine con testo |
|---|---|---:|---:|---:|
| 2020 AAHA Anesthesia and Monitoring Guidelines for Dogs and Cats | anestesia/monitoraggio | 0 | 0 | 0 |
| ACVIM Consensus Guidelines: Myxomatous Mitral Valve Disease in Dogs (… | cardiologia | 0 | 0 | 0 |
| ACVIM Consensus Statement: Pulmonary Hypertension in Dogs (2020) | cardiologia | 0 | 0 | 0 |
| 2022 AAFP/ISFM Cat Friendly Veterinary Environment Guidelines | cat-friendly/ambiente | 0 | 0 | 0 |
| 2022 AAFP/ISFM Cat Friendly Veterinary Interaction Guidelines: Approa… | cat-friendly/handling | 0 | 0 | 0 |
| 2022 AAHA Pain Management Guidelines for Dogs and Cats | dolore/analgesia | 0 | 0 | 0 |
| ACVIM consensus statement on IMHA in dogs and cats (2019) | ematologia | 0 | 0 | 0 |
| 2023 AAHA Selected Endocrinopathies of Dogs and Cats Guidelines | endocrinologia | 0 | 0 | 0 |
| AAHA Diabetes Management Guidelines for Dogs and Cats (2018, agg. 202… | endocrinologia | 0 | 0 | 0 |
| ACVIM/WSAVA GI Endoscopic, Biopsy & Histopathology Guidelines (2010) | endoscopia/biopsia | 1 | 17 | 17 |
| WSAVA Liver Disease Guidelines | epatologia | 0 | 0 | 0 |
| 2024 AAHA Fluid Therapy Guidelines for Dogs and Cats | fluidoterapia | 0 | 0 | 0 |
| ACVIM consensus statement on pancreatitis in cats (2021) | gastroenterologia | 0 | 0 | 0 |
| ACVIM-endorsed consensus statement on chronic inflammatory enteropath… | gastroenterologia | 0 | 0 | 0 |
| Small Animal Medical Differential Diagnosis, 4th Edition - (Vet-ebook… | generico | 2 | 0 | 0 |
| 2023 AAHA Senior Care Guidelines for Dogs and Cats | geriatria | 0 | 0 | 0 |
| ACVIM consensus statement on systemic hypertension in dogs and cats (… | ipertensione | 0 | 0 | 0 |
| Veterinary Clinical Pathology and Laboratory Diagnosis | laboratorio/diagnostica | 1 | 562 | 540 |
| WSAVA Nutritional Assessment Guidelines (2011) | nutrizione | 1 | 12 | 12 |
| WSAVA Global Dental Guidelines (2020) | odontoiatria | 1 | 126 | 126 |
| 2019 AAHA Canine Life Stage Guidelines | prevenzione | 0 | 0 | 0 |
| 2021 AAHA/AAFP Feline Life Stage Guidelines | prevenzione | 0 | 0 | 0 |
| IRIS Guidelines | rene/urologia | 0 | 0 | 0 |
| ISCAID guidelines for the diagnosis and management of bacterial urina… | rene/urologia | 0 | 0 | 0 |
| WSAVA Renal Standardization Guidelines | rene/urologia | 0 | 0 | 0 |
| iCatCare consensus guidelines on lower urinary tract diseases in cats… | rene/urologia | 0 | 0 | 0 |
| 2022 AAFP/AAHA Antimicrobial Stewardship Guidelines | stewardship/antimicrobici | 0 | 0 | 0 |
| Basic triage in dogs and cats. Part I: respiratory distress and seizu… | triage/emergenza | 0 | 0 | 0 |
| Basic triage in dogs and cats. Part II: collapse and bleeding patients | triage/emergenza | 0 | 0 | 0 |
| Basic triage in dogs and cats. Part III: arrhythmias and the non-ambu… | triage/emergenza | 0 | 0 | 0 |
| RECOVER Initiative: 2024 Veterinary CPR Guidelines | triage/emergenza | 0 | 0 | 0 |
| WSAVA Vaccination Guidelines (2016) | vaccinazioni | 1 | 45 | 45 |
| WSAVA Vaccination Guidelines 2024 | vaccinazioni | 0 | 0 | 0 |

## Categorie in `AGGIORNAMENTI_UE` + pertinenza titoli (euristica)

- Nessuna categoria trovata (nessuna voce aggiornata?).

## Possibili mismatch (categoria presente ma titolo non 'coerente')

- Totale: **0** (euristica, non è un giudizio clinico)

## Campione (voci aggiornate)

| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |
|---:|---|---|---|
| 536 | Epilessia genetica (idiopatica): cani | — | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 36, 10, 43, 44, 45 — termini: ge… |
| 638 | Gastroenterite eosinofila | — | - Linee guida endoscopiche, bioptiche e istopatologiche per la valutazione dell'infiammaz… |
| 938 | Linfoma: cani | — | - Linee guida endoscopiche, bioptiche e istopatologiche per la valutazione dell'infiammaz… |

---
Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni.
