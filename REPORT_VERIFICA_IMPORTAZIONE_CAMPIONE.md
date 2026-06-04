# Verifica importazione (campione)

- Data: 2026-02-06T08:13:28Z
- PDF pages: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json` (pagine: **1730**)
- DB: `veterinary_database.json` (formato: **en**) (voci: **939**)

## Integrità

- PageNumber mancanti nel PDF: **0**
- Duplicati page_number nel DB: **0**
- Pagine con testo vuoto (tra le voci): **0**
- Full_text ≠ PDF text (token-set): **0**

## Sezioni (estrazione)

- Voci con solo TESTO_COMPLETO/full_text: **187**

## Titoli / tipo contenuto

- Titoli sospetti (contengono 'Blackwell/Five-Minute/Consult'): **106**
- Nota: questi titoli possono derivare da front-matter/appendici oppure da regex di estrazione titolo non robusta.

- content_type nel DB:
  - disease: 527
  - procedure: 405
  - lab_test: 7

- content_type inferito dal testo (euristica):
  - disease: 923
  - procedure: 9
  - lab_test: 7

- Mismatch DB vs inferito (campione, max 20): **396**

| Pag. | DB | Inferito | Trigger | Titolo (clamp) |
|---:|---|---|---|---|
| 84 | procedure | disease | — | Abortion, Spontaneous (Early Pregnancy Loss)—Cats |
| 88 | procedure | disease | — | Abortion, Termination of Pregnancy |
| 90 | procedure | disease | — | Abscessation |
| 92 | procedure | disease | — | Acetaminophen (APAP) Toxicosis |
| 96 | procedure | disease | — | Acne—Cats |
| 98 | procedure | disease | — | Acral Lick Dermatitis |
| 110 | procedure | disease | — | DIAGNOSTIC PROCEDURES • Endoscopy rarely indicated in acute vomiting, except for gastric … |
| 114 | procedure | disease | — | Adenocarcinoma, Nasal |
| 116 | procedure | disease | — | BASICS |
| 118 | procedure | disease | — | Adenocarcinoma, Renal |
| 120 | procedure | disease | — | BASICS |
| 122 | procedure | disease | — | Adenocarcinoma, Thyroid—Dogs |
| 124 | procedure | disease | — | BASICS |
| 128 | procedure | disease | — | Aggression Toward Children—Dogs |
| 136 | procedure | disease | — | IMAGING As indicated based on history and physical signs. DIAGNOSTIC PROCEDURES • Detaile… |
| 146 | procedure | disease | — | chloride-resistant metabolic alkalosis associated with urine Cl – concentrations > 20 mEq… |
| 148 | procedure | disease | — | • Paraneoplastic alopecia: ◦ Most cases associated with pancreatic adenocarcinomas, bile … |
| 150 | procedure | disease | — | terrier, Manchester terrier, whippet, Italian greyhound, Chihuahua. • Noninflammatory alo… |
| 154 | procedure | disease | — | Amphetamine and ADD/ADHD Medication Toxicosis |
| 158 | procedure | disease | — | Anaerobic Infections |

## Campione voci

| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |
|---:|---|---|---:|---:|---:|
| 57 | lv The completion of this textbook provides a welcome opportunity to recognize … | disease | ✅ | ✅ | 1 |
| 67 | lxv JOAO FELIPE DE BRITO GALVAO, MV, MS Diplomate ACVIM (Small Animal Internal … | disease | ✅ | ✅ | 1 |
| 82 | lxxx About the Companion Website This book is accompanied by a companion websit… | disease | ✅ | ✅ | 1 |
| 126 | Aggression to Unfamiliar People and Unfamiliar Dogs—Dogs | disease | ✅ | ✅ | 12 |
| 242 | disease, which is sometimes characterized by glomerulotubular imbalance, where … | procedure | ✅ | ✅ | 11 |
| 596 | Feline Leukemia Virus (FeLV) Infection | disease | ✅ | ✅ | 13 |
| 682 | Hematemesis | procedure | ✅ | ✅ | 16 |
| 742 | • Feces—feline inappropriate defecation, fecal marking, middening. SEE ALSO • A… | disease | ✅ | ✅ | 2 |
| 1030 | Myopathy—Polymyositis and Dermatomositis | procedure | ✅ | ✅ | 18 |
| 1126 | Syndrome Primary Tumor Association (Dog) Primary Tumor Association (Cat) Primar… | disease | ✅ | ✅ | 1 |
| 1266 | PRECAUTIONS • Topical aminoglycosides—may be irritating; may impede reepitheliz… | disease | ✅ | ✅ | 6 |
| 1610 | 1528 Blackwell’s Five-Minute Veterinary Consult Drugs That Alter Physiology • C… | disease | ✅ | ✅ | 1 |

---
Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati.
