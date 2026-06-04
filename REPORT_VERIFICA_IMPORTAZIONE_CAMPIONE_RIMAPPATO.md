# Verifica importazione (campione)

- Data: 2026-02-05T18:27:01Z
- PDF pages: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json` (pagine: **1730**)
- DB: `veterinary_database_tradotto_aggiornato_pulito_rimappato.json` (formato: **it**) (voci: **708**)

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
  - procedure: 394
  - disease: 314

- content_type inferito dal testo (euristica):
  - disease: 708

- Mismatch DB vs inferito (campione, max 20): **394**

| Pag. | DB | Inferito | Trigger | Titolo (clamp) |
|---:|---|---|---|---|
| 84 | procedure | disease | — | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | orig: Abortion, Sponta… |
| 88 | procedure | disease | — | Aborto, interruzione della gravidanza | orig: Abortion, Termination of Pregnancy |
| 90 | procedure | disease | — | Ascesso | orig: Abscessation |
| 92 | procedure | disease | — | Tossicosi da paracetamolo (APAP). | orig: Acetaminophen (APAP) Toxicosis |
| 96 | procedure | disease | — | Acne: gatti | orig: Acne—Cats |
| 98 | procedure | disease | — | Dermatite da leccamento acrale | orig: Acral Lick Dermatitis |
| 110 | procedure | disease | — | Vomito acuto (continua) | orig: Acute Vomiting (continued) |
| 114 | procedure | disease | — | Adenocarcinoma nasale | orig: Adenocarcinoma, Nasal |
| 116 | procedure | disease | — | Adenocarcinoma, Pancreas |
| 118 | procedure | disease | — | Adenocarcinoma renale | orig: Adenocarcinoma, Renal |
| 120 | procedure | disease | — | Adenocarcinoma della pelle (ghiandole sudoripare, sebacee) | orig: Adenocarcinoma, Skin (… |
| 122 | procedure | disease | — | Adenocarcinoma della tiroide: cani | orig: Adenocarcinoma, Thyroid—Dogs |
| 124 | procedure | disease | — | Aggressione: tra cani in casa | orig: Aggression—Between Dogs in the Household |
| 128 | procedure | disease | — | Aggressione verso i bambini: cani | orig: Aggression Toward Children—Dogs |
| 136 | procedure | disease | — | Aggressione, aggressione intergatto (continua) | orig: Aggression, Intercat Aggression (c… |
| 146 | procedure | disease | — | Alcalosi metabolica (continua) | orig: Alkalosis, Metabolic (continued) |
| 148 | procedure | disease | — | Alopecia—Gatti (continua) | orig: Alopecia—Cats (continued) |
| 150 | procedure | disease | — | Alopecia—Cani (continua) | orig: Alopecia—Dogs (continued) |
| 154 | procedure | disease | — | Anfetamine e tossicosi da farmaci ADD/ADHD | orig: Amphetamine and ADD/ADHD Medication To… |
| 158 | procedure | disease | — | Infezioni anaerobiche | orig: Anaerobic Infections |

## Campione voci

| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |
|---:|---|---|---:|---:|---:|
| 182 | Uveite anteriore: cani | orig: Anterior Uveitis—Dogs | procedure | ✅ | ✅ | 14 |
| 204 | Aspergillosi, invasiva disseminata | orig: Aspergillosis, Disseminated Invasive | procedure | ✅ | ✅ | 10 |
| 234 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | orig: Atrioventric… | disease | ✅ | ✅ | 12 |
| 280 | Bronchiectasie | orig: Bronchiectasis | procedure | ❌ | ✅ | 19 |
| 396 | Malformazioni spinali e vertebrali congenite (continua) | orig: Congenital Spin… | disease | ✅ | ✅ | 15 |
| 752 | Iperadrenocorticismo (sindrome di Cushing) – Cani (continua) | orig: Hyperadren… | disease | ✅ | ✅ | 2 |
| 840 | Tossicosi da droghe illecite/di club | orig: Illicit/Club Drug Toxicosis | disease | ✅ | ✅ | 16 |
| 902 | Malattia di Legg-Calvé-Perthes | orig: Legg–Calvé–Perthes Disease | procedure | ✅ | ✅ | 20 |
| 1134 | Petto escavato | orig: Pectus Excavatum | disease | ✅ | ✅ | 11 |
| 1194 | Cistite polipoide (continua) | orig: Polypoid Cystitis (continued) | disease | ✅ | ✅ | 4 |
| 1290 | Tossicosi rodenticida: brometalina | orig: Rodenticide Toxicosis—Bromethalin | procedure | ✅ | ✅ | 18 |
| 1432 | Carcinoma a cellule di transizione | orig: Transitional Cell Carcinoma | procedure | ✅ | ✅ | 15 |

---
Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati.
