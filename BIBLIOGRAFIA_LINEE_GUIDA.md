# Bibliografia e Linee Guida — Triage e ricerca sintomi

Verificata il **2026-06-01**.

Dataset attivo: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
(**1733 voci**, `fonti_catalogo`: **33 fonti**, **0 fonte_id orfani**).

Struttura del documento: (1) fonti importate e agganciate al database, (2) presenti localmente ma non integrate come linee guida, (3) web curate nel manifest, (4) da aggiungere. Le fonti *living* (es. IRIS) restano separate dai PDF statici.

---

## 1. Fonti importate e agganciate al database (`fonti_catalogo`)

Regola garantita: ogni `fonti_esterne[].fonte_id` ha una voce corrispondente in `fonti_catalogo`.

| Fonte | Categoria | Anno | Tipo | Voci collegate |
|---|---|---:|---|---:|
| Small Animal Medical Differential Diagnosis, 4th Edition | generico | — | libro | 60 |
| WSAVA Liver Disease Guidelines | epatologia | — | web | 16 |
| ACVIM/WSAVA GI Endoscopic, Biopsy & Histopathology Guidelines (2010) | endoscopia/biopsia | 2010 | file | 12 |
| WSAVA Vaccination Guidelines (2016) — *storico* | vaccinazioni | 2016 | file | 12 |
| Basic triage in dogs and cats, Part III (aritmie) | triage/emergenza | 2024 | web | 10 |
| ACVIM MMVD — Myxomatous Mitral Valve Disease in Dogs (2019) | cardiologia | 2019 | web | 10 |
| WSAVA Global Dental Guidelines (2020) | odontoiatria | 2020 | file | 9 |
| Veterinary Clinical Pathology and Laboratory Diagnosis | laboratorio/diagnostica | — | libro | 9 |
| IRIS Guidelines (living) | rene/urologia | — | web | 9 |
| AAHA Diabetes Management (2018, agg. 2022) | endocrinologia | 2018 | web | 9 |
| ACVIM Pulmonary Hypertension in Dogs (2020) | cardiologia | 2020 | web | 8 |
| RECOVER 2024 Veterinary CPR Guidelines | triage/emergenza | 2024 | web | 6 |
| Basic triage in dogs and cats, Part I (distress respiratorio/convulsioni) | triage/emergenza | 2024 | web | 6 |
| 2021 AAHA/AAFP Feline Life Stage Guidelines | prevenzione | 2021 | web | 6 |
| Basic triage in dogs and cats, Part II (collasso/emorragia) | triage/emergenza | 2024 | web | 5 |
| ACVIM CIE — Chronic Inflammatory Enteropathy in Dogs (2026) | gastroenterologia | 2026 | web | 5 |
| 2022 AAFP/ISFM Cat Friendly Veterinary Environment Guidelines | cat-friendly/ambiente | 2022 | web | 5 |
| 2024 AAHA Fluid Therapy Guidelines | fluidoterapia | 2024 | web | 3 |
| iCatCare LUTD cats (2025) | rene/urologia | 2025 | web | 3 |
| ISCAID bacterial UTI guidelines (2019) | rene/urologia | 2019 | web | 3 |
| 2022 AAHA Pain Management Guidelines | dolore/analgesia | 2022 | web | 3 |
| 2022 AAFP/ISFM Cat Friendly Interaction Guidelines (handling) | cat-friendly/handling | 2022 | web | 3 |
| WSAVA Renal Standardization Guidelines | rene/urologia | — | web | 3 |
| 2023 AAHA Selected Endocrinopathies | endocrinologia | 2023 | web | 3 |
| ACVIM systemic hypertension (2018) | ipertensione | 2018 | web | 2 |
| 2022 AAFP/AAHA Antimicrobial Stewardship | stewardship | 2022 | web | 2 |
| WSAVA Nutritional Assessment Guidelines (2011) | nutrizione | 2011 | file | 2 |
| 2020 AAHA Anesthesia and Monitoring Guidelines | anestesia/monitoraggio | 2020 | web | 2 |
| 2023 AAHA Senior Care Guidelines | geriatria | 2023 | web | 2 |
| ACVIM pancreatitis in cats (2021) | gastroenterologia | 2021 | web | 1 |
| ACVIM IMHA in dogs and cats (2019) | ematologia | 2019 | web | 1 |
| WSAVA Vaccination Guidelines 2024 (PMID 38568777) | vaccinazioni | 2024 | web | 1 |
| 2019 AAHA Canine Life Stage Guidelines | prevenzione | 2019 | web | 0 |

**Fonti a copertura bassa da rifinire (tuning keyword, NON considerare automaticamente integrate):**
`aaha_canine_life_stage_2019` (0), `wsava_vaccination_guidelines_2024` (1), `acvim_pancreatitis_cats_2021` (1), `acvim_imha_dogs_cats_2019` (1), `aaha_anesthesia_monitoring_2020` (2), `aaha_senior_care_2023` (2), `acvim_systemic_hypertension_2018` (2), `nutritional_assessment_guidelines` (2).

### Correzioni di catalogo applicate
- **File mal nominato corretto**: `WSAVA-Vaccination-guidelines-2024.json` conteneva in realtà l'**ACVIM GI Endoscopic Biopsy 2010** → rinominato `ACVIM-GI-Endoscopic-Biopsy-Guidelines-2010.json` (riferimento aggiornato in `integra_libri.py`).
- **Voce vaccini**: `JSAP-57-E1.json` = **WSAVA Vaccination 2016** (storico); aggiunta la **vera WSAVA Vaccination 2024** ([DOI 10.1111/jsap.13718](https://doi.org/10.1111/jsap.13718), PMID 38568777) con `replaces` → 2016.
- **Metadato fuorviante** `Book 1.indb` identificato come **Veterinary Clinical Pathology and Laboratory Diagnosis**.
- Risolti i **5 fonte_id orfani** (vaccini 2016, dental 2020, GI biopsy 2010, nutrizione 2011, clinical pathology).

---

## 2. Fonti presenti localmente ma NON integrate come linee guida

Usate solo come **testi di supporto locali** per riferimenti/mapping interni (niente estratti lunghi o materiale protetto nella documentazione pubblica):

- **Textbook of Small Animal Emergency Medicine** (`Textbook of Small Animal Emergency Medicine.json`) — base dei contenuti `[EM]`.
- **Small Animal Critical Care Medicine, 3rd Edition** (`Small Animal Critical Care Medicine, 3rd Edition.json`) — base dei contenuti `[EM]`.
- **Blackwell's Five-Minute Veterinary Consult: Laboratory Tests and Diagnostic Procedures** — testo di laboratorio.

Le voci `[EM]` (273) riportano `origine = "Testi di supporto: medicina d'urgenza e terapia intensiva (libri locali)"`.

---

## 3. Fonti web curate nel manifest

`fonti_web_curate_manifest.json`: **27 fonti** (17 storiche + **10 Wave 1** aggiunte 2026-06-01 con campi estesi `canonical_url`, `verified_on`, `integration_status`, `source_status`, `replaces`).

Wave 1 integrata in questa revisione (priorità utente): WSAVA Vaccination 2024; AAHA Anesthesia & Monitoring 2020; AAFP/ISFM Cat Friendly **Environment** 2022; AAHA Senior Care 2023; AAHA Canine Life Stage 2019; AAHA/AAFP Feline Life Stage 2021; AAHA Diabetes 2018(2022); AAHA Selected Endocrinopathies 2023; ACVIM MMVD 2019; ACVIM Pulmonary Hypertension 2020.

Report di copertura: `REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md`.

---

## 4. Fonti da aggiungere (Wave 2 — 57 verificate, ricerca web 2026-06-01)

Shortlist verificata e deduplicata (workflow `biblio-gap-research`, task `wzzh4ea38`): reali, non già presenti. Da integrare in una seconda passata.

### Emergenza / critical care / coagulazione
- Defining sepsis in small animals — JVECC 2024 — https://pubmed.ncbi.nlm.nih.gov/38351524/
- AVHTM Transfusion Reaction Consensus (TRACS) Part 1 — 2021 — https://pubmed.ncbi.nlm.nih.gov/33792171/
- ISFM Collection & Administration of Blood Products in Cats — 2021 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10741281/
- CURATIVE 2022 Domain 1 (popolazioni a rischio) — https://pmc.ncbi.nlm.nih.gov/articles/PMC9322658/
- CURATIVE 2022 Domain 6 (trombolitici) — https://pmc.ncbi.nlm.nih.gov/articles/PMC9544803/
- CURATIVE Domain 5 (sospensione antitrombotici) 2019 — https://pubmed.ncbi.nlm.nih.gov/30654425/
- PROVETS test viscoelastici (TEG/ROTEM) 2014 — https://pubmed.ncbi.nlm.nih.gov/24422679/
- Update Blood Donor Screening (ACVIM 2016) — https://pmc.ncbi.nlm.nih.gov/articles/PMC4913655/

### Cardiologia / endocrinologia
- ACVIM Feline cardiomyopathies (2020) — https://pmc.ncbi.nlm.nih.gov/articles/PMC7255676/
- ALIVE definizioni endocrine (2026) — https://pmc.ncbi.nlm.nih.gov/articles/PMC12846567/
- AAHA Diabetes Cats (2026) — https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/
- iCatCare diabete mellito gatto (2025) — https://journals.sagepub.com/doi/10.1177/1098612X251399103
- Diagnosi iperadrenocorticismo canino (ACVIM 2012) — https://onlinelibrary.wiley.com/doi/10.1111/jvim.12192
- Management of Feline Hyperthyroidism (AAFP 2016) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11132203/

### Malattie infettive
- Leptospirosi cane updated (ACVIM 2023) — https://pubmed.ncbi.nlm.nih.gov/37861061/
- Feline Retrovirus Testing & Management FeLV/FIV (AAFP 2020) — https://pubmed.ncbi.nlm.nih.gov/31916872/
- Antimicrobial use Respiratory Tract Disease (ISCAID 2017) — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5354050/
- Update Treatment of FIP (ABCD 2026) — https://pmc.ncbi.nlm.nih.gov/articles/PMC13120026/
- Leishmaniosi cane (WAVD 2025) — https://onlinelibrary.wiley.com/doi/10.1111/vde.70006
- Leishmaniosi felina (LeishVet 2015) — https://pubmed.ncbi.nlm.nih.gov/26041555/
- Ehrlichiosi/anaplasmosi cane (ACVIM 2002) — https://pubmed.ncbi.nlm.nih.gov/12041661/
- ABCD felini: Bordetella, Calicivirus, Mycoplasma respiratorio, Chlamydia felis, Sarcoma sito d'iniezione

### Neurologia
- Status epilepticus & cluster seizures (ACVIM 2024) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10800221/
- Epilessia: definizione/classificazione (IVETF 2015) — https://pmc.ncbi.nlm.nih.gov/articles/PMC4552272/
- IVDD toracolombare acuta cane (ACVIM 2022) — https://doi.org/10.1111/jvim.16480
- MUO meningoencefalite (review 2023) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10050685/

### Gastro / epato / nefro / uro
- Epatite cronica cane (ACVIM 2019) — https://pmc.ncbi.nlm.nih.gov/articles/PMC6524396/
- Linfoma intestinale low-grade vs IBD gatto (ACVIM 2023) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10229359/
- Pancreatite acuta cane (JAVMA 2024) — https://pubmed.ncbi.nlm.nih.gov/38838711/
- Gatto inappetente ospedalizzato (ISFM 2022) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11107985/
- CKD felina (ISFM 2016) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11148907/
- Proteinuria cane/gatto (ACVIM 2004) — https://pubmed.ncbi.nlm.nih.gov/15954557/
- Uroliti cane/gatto (ACVIM 2016) — https://pmc.ncbi.nlm.nih.gov/articles/PMC5032870/
- Urolitiasi felina (AAFP 2022) — https://catvets.com/resource/approaches-to-urolithiasis-treatment-consensus-statement/
- Glomerular disease cane (IRIS Canine GN 2013, serie)

### Dolore / anestesia / oncologia / geriatria / nutrizione
- Recognition, assessment & treatment of pain (WSAVA 2022) — https://onlinelibrary.wiley.com/doi/10.1111/jsap.13566
- NSAIDs a lungo termine nel gatto (ISFM/AAFP 2024) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11103309/
- Small Animal Anesthesia & Sedation Monitoring (ACVAA 2025) — https://pubmed.ncbi.nlm.nih.gov/40447502/
- Feline Anesthesia (AAFP 2018) — https://pubmed.ncbi.nlm.nih.gov/29989502/
- Oncology Guidelines (AAHA 2026) — https://www.aaha.org/resources/2026-aaha-oncology-guidelines-for-dogs-and-cats/
- VCOG-CTCAE v2 eventi avversi chemio (2021) — https://pmc.ncbi.nlm.nih.gov/articles/PMC8248125/
- Mastocitoma cane (ABROVET 2022) — https://pmc.ncbi.nlm.nih.gov/articles/PMC8870669/
- Osteosarcoma appendicolare cane (2025) — https://pmc.ncbi.nlm.nih.gov/articles/PMC12498955/
- AAFP Senior Care 2021; AAHA Nutrition & Weight Management 2021

> Elenco completo con note di verifica nel risultato del workflow `biblio-gap-research` (task `wzzh4ea38`).

---

## Note operative
- Integrazione fonti nel dataset: `bonifica_08b_integra_fonti.py` (indicizzazione **per posizione voce**, non per `numero_pagina`, perché molte voci hanno pagina 0).
- `aggiorna_db_con_fonti.py` è stato dotato di asserzione dell'invariante fonte_id↔catalogo; va usato con `--baseline` = dataset attivo per non perdere la bonifica.
- Verifica copertura e qualità: `REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md` + controllo manuale di voci ad alto impatto (shock, dispnea, convulsioni, pancreatite gatto, IMHA, CKD, ipertensione, diabete, MMVD).
