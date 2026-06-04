# REPORT TEST TRIAGE (50 CASI REALI ONLINE)

- Data: 2026-06-01T21:21:49.259Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi: `triage_cases_50_case_reports.json`
- Esito globale: **15/50 OK** | Parziali: 0 | KO: 35
- Flusso triage valido: **50/50**
- Match patologia attesa (top-10): **36/50**
- Match patologia attesa (top-5): **30/50**
- Match patologia attesa (top-1): **15/50**
- Normalizzazione probabilita (somma=100): **50/50**
- Riduzione media candidati: **85%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| CR01 | Pancreatite canina / necrosi pancreatica incapsulata | 281 | 110 | 61% | anoressia | Mucocele della cistifellea (16.6%) | 7 | no | no | KO |
| CR02 | Pancreatite canina | 258 | 33 | 87% | anoressia | Mucocele della cistifellea (6.6%) | 7 | no | no | KO |
| CR03 | Pancreatite canina / torsione pancreatica | 224 | 26 | 88% | poliuria e polidipsia | Epatite granulomatosa (17.2%) | - | no | no | KO |
| CR04 | Ostruzione biliare extraepatica / massa duodenale | 281 | 22 | 92% | anoressia | Linfoma: cani (14.4%) | 4 | no | no | KO |
| CR05 | Intussuscezione gastrica | 281 | 16 | 94% | anoressia | Ascite (23.5%) | 2 | no | no | KO |
| CR06 | Helicobacter spp. / gastrite | 210 | 23 | 89% | anoressia | Sarcoma dei tessuti molli (32.1%) | 7 | no | no | KO |
| CR07 | Intussuscezione gastrica | 261 | 96 | 63% | anoressia | Aspergillosi, invasiva disseminata (7.3%) | 6 | no | no | KO |
| CR08 | Gastroenterite eosinofila | 154 | 11 | 93% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (14.3%) | 4 | no | no | KO |
| CR09 | Neoplasia pancreatica / carcinoma pancreatico | 261 | 20 | 92% | anoressia | Sindrome da colangite/colangioepatite (11.5%) | - | no | no | KO |
| CR10 | Malattia idiopatica delle basse vie urinarie feline | 66 | 15 | 77% | pollachiuria | Infezione del tratto urinario inferiore, batterica (92.0%) | 1 | si | no | OK |
| CR11 | Urolitiasi da struvite nel gatto | 62 | 4 | 94% | pollachiuria | Infezione del tratto urinario inferiore, batterica (45.1%) | 1 | si | no | OK |
| CR12 | Tossicosi del giglio / danno renale acuto | 202 | 3 | 99% | poliuria e polidipsia | Nefrotossicità indotta da farmaci (67.0%) | 2 | no | no | KO |
| CR13 | Tossicosi da FANS / ibuprofene | 202 | 27 | 87% | poliuria e polidipsia | Tossicosi da glicole etilenico (33.6%) | 1 | si | no | OK |
| CR14 | Tossicosi da minoxidil / edema polmonare non cardiogeno | 191 | 7 | 96% | salivazione | Tossicosi antidepressiva – Triciclici (55.4%) | 1 | si | no | OK |
| CR15 | Tossicosi da baclofen | 188 | 48 | 74% | poliuria e polidipsia | Anfetamine e tossicosi da farmaci ADD/ADHD (13.6%) | 1 | si | no | OK |
| CR16 | Tossicosi da tramadolo / sindrome serotoninergica | 60 | 8 | 87% | anoressia | Tossicosi antidepressiva – Triciclici (48.7%) | 1 | si | no | OK |
| CR17 | Tossicosi da organofosfati/piretroidi | 39 | 6 | 85% | salivazione | Tossicosi antidepressiva – Triciclici (28.7%) | 1 | si | no | OK |
| CR18 | Tossicosi da FANS / ibuprofene | 228 | 28 | 88% | poliuria e polidipsia | Infestazione da trematodi epatici (33.1%) | 4 | no | no | KO |
| CR19 | Tossicosi da pseudoefedrina/fenilefrina | 24 | 5 | 79% | sincope | Anfetamine e tossicosi da farmaci ADD/ADHD (41.3%) | 1 | si | no | OK |
| CR20 | Metaemoglobinemia | 228 | 17 | 93% | anoressia | Tossicosi antidepressiva – Triciclici (77.6%) | 1 | si | no | OK |
| CR21 | Tossicosi da cioccolato | 228 | 5 | 98% | poliuria e polidipsia | Tossicosi da cioccolato (78.7%) | 1 | si | no | OK |
| CR22 | Tossicosi da FANS / carprofene | 224 | 22 | 90% | poliuria e polidipsia | Ittero (29.8%) | 6 | no | no | KO |
| CR23 | Ipertensione polmonare | 107 | 13 | 88% | anoressia | Ipertensione polmonare (19.5%) | 1 | si | no | OK |
| CR24 | Polmonite / consolidamento polmonare | 98 | 15 | 85% | anoressia | Linfoma: cani (29.2%) | 3 | no | no | KO |
| CR25 | Babesiosi con distress respiratorio acuto | 162 | 13 | 92% | anoressia | Leptospirosi (34.7%) | 4 | no | no | KO |
| CR26 | Piotorace | 108 | 37 | 66% | anoressia | Leptospirosi (15.0%) | 5 | no | no | KO |
| CR27 | Toxoplasmosi respiratoria | 108 | 21 | 81% | anoressia | Clamidiosi: gatti (12.6%) | 2 | no | no | KO |
| CR28 | Collasso tracheale | 92 | 41 | 55% | anoressia | Polmonite, funghi (8.9%) | - | no | no | KO |
| CR29 | Linfoma felino con ostruzione delle alte vie aeree | 84 | 8 | 90% | anoressia | Infezioni respiratorie feline (superiori). (64.3%) | - | no | no | KO |
| CR30 | Ipertensione polmonare / stenosi vena polmonare | 108 | 108 | 0% | anoressia | Ipertensione polmonare (42.8%) | 1 | si | no | OK |
| CR31 | Malformazione cardiovascolare / drenaggio venoso polmonare anomalo | 303 | 18 | 94% | anoressia | Displasia della valvola atrioventricolare (23.8%) | 2 | no | no | KO |
| CR32 | Sincope | 50 | 14 | 72% | tosse | Ipertensione polmonare (31.3%) | 1 | si | no | OK |
| CR33 | Sincope da deglutizione | 77 | 5 | 94% | tosse | Malattie della laringe (90.2%) | - | no | no | KO |
| CR34 | Torsione del lobo polmonare / sincope tussiva | 98 | 13 | 87% | anoressia | Malattia di Chagas (tripanosomiasi americana) (32.2%) | 2 | no | no | KO |
| CR35 | Malattia mitralica degenerativa / rottura atriale | 113 | 8 | 93% | anoressia | Chemodectoma (21.3%) | - | no | no | KO |
| CR36 | Ipotiroidismo / crisi mixedematosa | 223 | 29 | 87% | poliuria e polidipsia | Tossicosi da oppiacei/oppioidi (14.2%) | 6 | no | no | KO |
| CR37 | Diabete mellito con complicazioni / blocco atrioventricolare | 87 | 12 | 86% | anoressia | Epatopatia vacuolare di tipo glicogeno (13.3%) | - | no | no | KO |
| CR38 | Iperadrenocorticismo canino | 87 | 4 | 95% | anoressia | Epatopatia vacuolare di tipo glicogeno (51.9%) | 2 | no | no | KO |
| CR39 | Diabete Mellito Con Stato Iperglicemico Iperosmolare | 87 | 21 | 76% | anoressia | Mucocele della cistifellea (9.5%) | - | no | no | KO |
| CR40 | Diabete insipido / polidipsia primaria | 79 | 3 | 96% | anoressia | Epatopatia associata al rame (73.5%) | - | no | no | KO |
| CR41 | Iperaldosteronismo primario | 134 | 3 | 98% | Poliuria e polidipsia | Ipertensione arteriosa sistemica (61.1%) | 1 | si | no | OK |
| CR42 | Linfoma renale felino | 129 | 18 | 86% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (23.5%) | - | no | no | KO |
| CR43 | Diabete insipido centrale | 83 | 3 | 96% | anoressia | Iperosmolarità (67.3%) | 3 | no | no | KO |
| CR44 | Malformazione neurologica / meningoencefalocele | 125 | 6 | 95% | anoressia | Peritonite Infettiva Felina (FIP) (42.2%) | - | no | no | KO |
| CR45 | Epilessia / malformazione tipo Dandy-Walker | 125 | 3 | 98% | anoressia | Encefalite (41.2%) | - | no | no | KO |
| CR46 | Ipoadrenocorticismo / demielinizzazione osmotica | 281 | 29 | 90% | anoressia | Tossicosi da aspirina (38.1%) | - | no | no | KO |
| CR47 | Epilessia / stato epilettico | 87 | 15 | 83% | poliuria e polidipsia | Sindrome del seno malato (15.1%) | - | no | no | KO |
| CR48 | Reazione avversa a farmaco / dermatite immunomediata | 9 | 4 | 56% | foruncolosi | Eruzioni cutanee da farmaci (50.4%) | 1 | si | no | OK |
| CR49 | Dermatite parassitaria da Leporacarus | 42 | 4 | 90% | squame | Dermatosi, esfoliativa (41.1%) | 2 | no | no | KO |
| CR50 | Demodicosi / dermatite da Malassezia | 37 | 3 | 92% | circolare | Piodermite (47.9%) | 3 | no | no | KO |

## Casi non OK

### CR01 - Pancreatite canina / necrosi pancreatica incapsulata
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC11927101/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 7 | ProbSum: 100
- Top candidati: Mucocele della cistifellea (16.6%) ; Linfoma: cani (5.8%) ; Infestazione da trematodi epatici (5.1%) ; Addome acuto (5.0%) ; Malattia del pericardio (3.5%)
- Traccia domande: anoressia=>skip (281->281) | poliuria e polidipsia=>skip (281->281) | diarrea=>skip (281->281) | inappetenza=>yes (281->110) | disidratazione=>skip (110->110) | polidipsia=>skip (110->110) | poliuria=>skip (110->110) | febbre=>skip (110->110)

### CR02 - Pancreatite canina
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC2808289/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 7 | ProbSum: 100
- Top candidati: Mucocele della cistifellea (6.6%) ; Gastroenterite, sindrome da diarrea emorragica acuta (6.5%) ; Panleucopenia felina (6.3%) ; Piometra (5.9%) ; Malattia renale cronica (5.8%)
- Traccia domande: anoressia=>skip (258->258) | poliuria e polidipsia=>skip (258->258) | diarrea=>skip (258->258) | inappetenza=>yes (258->94) | polidipsia=>skip (94->94) | disidratazione=>yes (94->33) | poliuria=>skip (33->33) | febbre=>skip (33->33)

### CR03 - Pancreatite canina / torsione pancreatica
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC4399732/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Epatite granulomatosa (17.2%) ; Sindrome da colangite/colangioepatite (15.4%) ; Amiloidosi (11.6%) ; Aspergillosi, invasiva disseminata (6.9%) ; Addome acuto (6.8%)
- Traccia domande: poliuria e polidipsia=>skip (224->224) | anoressia=>skip (224->224) | salivazione=>skip (224->224) | diarrea=>skip (224->224) | inappetenza=>yes (224->109) | polidipsia=>skip (109->109) | poliuria=>skip (109->109) | versamento=>skip (109->109)

### CR04 - Ostruzione biliare extraepatica / massa duodenale
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC12540088/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Linfoma: cani (14.4%) ; Infestazione da trematodi epatici (12.6%) ; Adenocarcinoma, Pancreas (9.7%) ; Ittero (8.4%) ; Sindrome epatocutanea (7.2%)
- Traccia domande: anoressia=>skip (281->281) | poliuria e polidipsia=>skip (281->281) | diarrea=>skip (281->281) | inappetenza=>yes (281->110) | disidratazione=>skip (110->110) | polidipsia=>skip (110->110) | poliuria=>skip (110->110) | febbre=>skip (110->110)

### CR05 - Intussuscezione gastrica
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC7296876/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Ascite (23.5%) ; Ileo (23.5%) ; Aspergillosi, invasiva disseminata (8.7%) ; Infestazione da trematodi epatici (8.7%) ; Piometra (5.8%)
- Traccia domande: anoressia=>skip (281->281) | poliuria e polidipsia=>skip (281->281) | diarrea=>skip (281->281) | inappetenza=>yes (281->110) | disidratazione=>skip (110->110) | polidipsia=>skip (110->110) | poliuria=>skip (110->110) | febbre=>skip (110->110)

### CR06 - Helicobacter spp. / gastrite
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9372449/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 7 | ProbSum: 100
- Top candidati: Sarcoma dei tessuti molli (32.1%) ; Linfoma: cani (14.9%) ; Gastroenterite eosinofila (10.8%) ; Epatite cronica (10.0%) ; Ptialismo (7.8%)
- Traccia domande: anoressia=>skip (210->210) | poliuria e polidipsia=>skip (210->210) | diarrea=>skip (210->210) | salivazione=>skip (210->210) | inappetenza=>yes (210->108) | disidratazione=>skip (108->108) | polidipsia=>skip (108->108) | poliuria=>skip (108->108)

### CR07 - Intussuscezione gastrica
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9677410/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 6 | ProbSum: 100
- Top candidati: Aspergillosi, invasiva disseminata (7.3%) ; Infestazione da trematodi epatici (7.3%) ; Panleucopenia felina (5.7%) ; Ittero (4.9%) ; Ascite (4.9%)
- Traccia domande: anoressia=>skip (261->261) | poliuria e polidipsia=>skip (261->261) | salivazione=>skip (261->261) | diarrea=>skip (261->261) | inappetenza=>yes (261->96) | polidipsia=>skip (96->96) | poliuria=>skip (96->96) | melena=>skip (96->96)

### CR08 - Gastroenterite eosinofila
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC10507168/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Aspergillosi, invasiva disseminata (14.3%) ; Infestazione da trematodi epatici (14.3%) ; Reazioni alimentari (gastrointestinali), avverse (12.6%) ; Gastroenterite eosinofila (12.3%) ; Tumori mastocitari (9.1%)
- Traccia domande: Poliuria e polidipsia=>skip (154->154) | anoressia=>skip (154->154) | inappetenza=>yes (154->70) | melena=>skip (70->70) | polidipsia=>skip (70->70) | poliuria=>skip (70->70) | febbre=>skip (70->70) | disidratazione=>skip (70->70)

### CR09 - Neoplasia pancreatica / carcinoma pancreatico
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC11322092/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Sindrome da colangite/colangioepatite (11.5%) ; Aspergillosi, invasiva disseminata (10.6%) ; Malattia del pericardio (10.0%) ; Ascite (9.6%) ; Epatite, suppurativa e ascesso epatico (8.9%)
- Traccia domande: anoressia=>skip (261->261) | poliuria e polidipsia=>skip (261->261) | salivazione=>skip (261->261) | inappetenza=>yes (261->96) | polidipsia=>skip (96->96) | poliuria=>skip (96->96) | diarrea=>skip (96->96) | melena=>skip (96->96)

### CR12 - Tossicosi del giglio / danno renale acuto
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC10354244/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Nefrotossicità indotta da farmaci (67.0%) ; Tossicosi da glicole etilenico (17.8%) ; Tossicosi da calcipotriene/calcipotriolo (15.3%)
- Traccia domande: poliuria e polidipsia=>skip (202->202) | anoressia=>skip (202->202) | salivazione=>skip (202->202) | ptialismo=>skip (202->202) | poliuria=>skip (202->202) | diarrea=>skip (202->202) | disidratazione=>skip (202->202) | inappetenza=>yes (202->94)

### CR18 - Tossicosi da FANS / ibuprofene
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC13000437/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Infestazione da trematodi epatici (33.1%) ; Malattia da avvelenamento da salmone (18.6%) ; Nefrotossicità indotta da farmaci (13.2%) ; Tossicosi da calcipotriene/calcipotriolo (13.1%) ; Addome acuto (7.7%)
- Traccia domande: poliuria e polidipsia=>skip (228->228) | salivazione=>skip (228->228) | anoressia=>skip (228->228) | ptialismo=>skip (228->228) | stomatiti=>skip (228->228) | poliuria=>skip (228->228) | diarrea=>skip (228->228) | polidipsia=>skip (228->228)

### CR22 - Tossicosi da FANS / carprofene
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9790471/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 6 | ProbSum: 100
- Top candidati: Ittero (29.8%) ; Infestazione da trematodi epatici (18.0%) ; Malattia da avvelenamento da salmone (10.1%) ; Leptospirosi (9.8%) ; Nefrotossicità indotta da farmaci (7.2%)
- Traccia domande: poliuria e polidipsia=>skip (224->224) | anoressia=>skip (224->224) | salivazione=>skip (224->224) | diarrea=>skip (224->224) | inappetenza=>yes (224->109) | poliuria=>skip (109->109) | polidipsia=>skip (109->109) | ittero=>skip (109->109)

### CR24 - Polmonite / consolidamento polmonare
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC10752369/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Linfoma: cani (29.2%) ; Leptospirosi (19.3%) ; Polmonite eosinofila (18.1%) ; Reazioni trasfusionali di sangue (4.7%) ; Febbre maculosa delle Montagne Rocciose (4.6%)
- Traccia domande: anoressia=>skip (98->98) | dispnea=>yes (98->43) | sincope=>skip (43->43) | inappetenza=>skip (43->43) | febbre=>yes (43->15) | congiuntiva=>skip (15->15) | atassia=>skip (15->15) | convulsioni=>skip (15->15)

### CR25 - Babesiosi con distress respiratorio acuto
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9361806/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Leptospirosi (34.7%) ; Tossicosi antidepressiva – Triciclici (17.9%) ; Febbre maculosa delle Montagne Rocciose (8.0%) ; Anemia immunomediata (7.5%) ; Anemia, aplastica (5.5%)
- Traccia domande: anoressia=>skip (162->162) | inappetenza=>skip (162->162) | diarrea=>skip (162->162) | letargia=>yes (162->71) | Poliuria e polidipsia=>skip (71->71) | disidratazione=>skip (71->71) | atassia=>skip (71->71) | convulsioni=>skip (71->71)

### CR26 - Piotorace
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC12071059/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 5 | ProbSum: 100
- Top candidati: Leptospirosi (15.0%) ; Linfoma: gatti (14.5%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (7.6%) ; Peritonite Infettiva Felina (FIP) (7.3%) ; Versamento pleurico (7.2%)
- Traccia domande: anoressia=>skip (108->108) | tosse=>skip (108->108) | salivazione=>skip (108->108) | ptialismo=>skip (108->108) | versamento=>skip (108->108) | edema=>skip (108->108) | inappetenza=>yes (108->37) | convulsioni=>skip (37->37)

### CR27 - Toxoplasmosi respiratoria
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC10818954/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Clamidiosi: gatti (12.6%) ; Infezioni respiratorie feline (superiori). (12.2%) ; Febbre maculosa delle Montagne Rocciose (11.5%) ; Linfoma: gatti (11.0%) ; Leptospirosi (10.7%)
- Traccia domande: anoressia=>skip (108->108) | tosse=>yes (108->41) | sincope=>skip (41->41) | inappetenza=>yes (41->21) | congiuntiva=>skip (21->21) | starnuti=>skip (21->21) | atassia=>skip (21->21) | zoppia=>skip (21->21)

### CR28 - Collasso tracheale
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9297796/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Polmonite, funghi (8.9%) ; Tossicosi rodenticida: anticoagulanti (7.6%) ; Pneumocistosi (7.5%) ; Ipertensione polmonare (7.4%) ; Ipossiemia (7.3%)
- Traccia domande: anoressia=>skip (92->92) | dispnea=>yes (92->41) | sincope=>skip (41->41) | febbre=>skip (41->41) | inappetenza=>skip (41->41) | letargia=>skip (41->41) | convulsioni=>skip (41->41) | atassia=>skip (41->41)

### CR29 - Linfoma felino con ostruzione delle alte vie aeree
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC6656815/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Infezioni respiratorie feline (superiori). (64.3%) ; Perforazione laringea e tracheale (13.0%) ; Polmonite batterica (11.9%) ; Paralisi da morso di zecca (3.2%) ; Miopatia non infiammatoria: miotonia ereditaria (2.3%)
- Traccia domande: anoressia=>skip (84->84) | tosse=>skip (84->84) | salivazione=>skip (84->84) | edema=>skip (84->84) | versamento=>skip (84->84) | ptialismo=>skip (84->84) | inappetenza=>skip (84->84) | febbre=>skip (84->84)

### CR31 - Malformazione cardiovascolare / drenaggio venoso polmonare anomalo
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC7694797/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Displasia della valvola atrioventricolare (23.8%) ; Ipertensione polmonare (21.2%) ; Stenosi valvolare atrioventricolare (19.2%) ; Stenosi aortica (16.9%) ; Cianosi (4.6%)
- Traccia domande: anoressia=>skip (303->303) | tosse=>skip (303->303) | sincope=>skip (303->303) | dispnea=>yes (303->61) | distensione=>skip (61->61) | inappetenza=>skip (61->61) | edema=>skip (61->61) | versamento=>skip (61->61)

### CR33 - Sincope da deglutizione
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC5880826/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Malattie della laringe (90.2%) ; Debolezza/collasso indotto dall'esercizio fisico nei Labrador Retriever (5.4%) ; Blocco atrioventricolare di secondo grado – Mobitz tipo II (3.4%) ; Sindrome del seno malato (0.9%) ; Ostruzione uretrale (0.1%)
- Traccia domande: tosse=>skip (77->77) | dispnea=>skip (77->77) | distensione=>skip (77->77) | versamento=>skip (77->77) | edema=>skip (77->77) | inappetenza=>skip (77->77) | febbre=>skip (77->77) | epatomegalia=>skip (77->77)

### CR34 - Torsione del lobo polmonare / sincope tussiva
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC3095166/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Malattia di Chagas (tripanosomiasi americana) (32.2%) ; Ipertensione polmonare (26.1%) ; Cardiomiopatia Dilatativa: Cani (21.4%) ; Tossicosi da idrocarburi del petrolio (4.0%) ; Fibrillazione atriale e flutter atriale (3.1%)
- Traccia domande: anoressia=>skip (98->98) | dispnea=>yes (98->43) | sincope=>yes (43->13) | epatomegalia=>skip (13->13) | distensione=>skip (13->13) | versamento=>skip (13->13) | edema=>skip (13->13) | convulsioni=>skip (13->13)

### CR35 - Malattia mitralica degenerativa / rottura atriale
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC12833564/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Chemodectoma (21.3%) ; Emangiosarcoma, Milza e Fegato (20.1%) ; Ipertensione polmonare (17.7%) ; Reazioni trasfusionali di sangue (17.5%) ; Perforazione laringea e tracheale (11.0%)
- Traccia domande: anoressia=>skip (113->113) | mucose=>skip (113->113) | letargia=>yes (113->34) | inappetenza=>skip (34->34) | ittero=>skip (34->34) | polifagia=>skip (34->34) | vomito=>skip (34->34) | distensione=>skip (34->34)

### CR36 - Ipotiroidismo / crisi mixedematosa
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC12752831/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 6 | ProbSum: 100
- Top candidati: Tossicosi da oppiacei/oppioidi (14.2%) ; [EM] Classificazione e gestione iniziale (12.0%) ; Ipoadrenocorticismo (morbo di Addison) (11.7%) ; Ostruzione uretrale (11.7%) ; Epatite, suppurativa e ascesso epatico (11.4%)
- Traccia domande: poliuria e polidipsia=>skip (223->223) | anoressia=>skip (223->223) | febbre=>skip (223->223) | inappetenza=>skip (223->223) | diarrea=>skip (223->223) | polidipsia=>skip (223->223) | poliuria=>skip (223->223) | mucose=>skip (223->223)

### CR37 - Diabete mellito con complicazioni / blocco atrioventricolare
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC12309405/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (13.3%) ; Mucocele della cistifellea (13.2%) ; Epatite, suppurativa e ascesso epatico (10.8%) ; Sindrome epatocutanea (10.8%) ; Insufficienza epatica acuta (10.4%)
- Traccia domande: anoressia=>skip (87->87) | poliuria e polidipsia=>skip (87->87) | inappetenza=>skip (87->87) | diarrea=>skip (87->87) | disidratazione=>skip (87->87) | epatomegalia=>skip (87->87) | letargia=>skip (87->87) | vomito=>skip (87->87)

### CR38 - Iperadrenocorticismo canino
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC4137925/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (51.9%) ; Iperadrenocorticismo (sindrome di Cushing) – Cani (46.0%) ; Diagnosi differenziale: Incontinenza fecale (1.6%) ; Disturbi ossei metabolici, nutrizionali ed endocrini (0.5%)
- Traccia domande: anoressia=>skip (87->87) | poliuria e polidipsia=>skip (87->87) | inappetenza=>skip (87->87) | diarrea=>skip (87->87) | disidratazione=>skip (87->87) | epatomegalia=>skip (87->87) | letargia=>skip (87->87) | vomito=>skip (87->87)

### CR39 - Diabete Mellito Con Stato Iperglicemico Iperosmolare
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9484192/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Mucocele della cistifellea (9.5%) ; Malattia renale cronica (9.1%) ; Piometra (9.0%) ; Epatite, suppurativa e ascesso epatico (7.8%) ; Renomegalia (7.7%)
- Traccia domande: anoressia=>skip (87->87) | poliuria e polidipsia=>skip (87->87) | inappetenza=>skip (87->87) | diarrea=>skip (87->87) | disidratazione=>yes (87->21) | stomatiti=>skip (21->21) | febbre=>skip (21->21) | mucose=>skip (21->21)

### CR40 - Diabete insipido / polidipsia primaria
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC5362011/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Epatopatia associata al rame (73.5%) ; Ittero (15.6%) ; Pielonefrite (10.9%)
- Traccia domande: anoressia=>skip (79->79) | disidratazione=>skip (79->79) | poliuria e polidipsia=>skip (79->79) | diarrea=>skip (79->79) | inappetenza=>skip (79->79) | epatomegalia=>skip (79->79) | letargia=>skip (79->79) | vomito=>skip (79->79)

### CR42 - Linfoma renale felino
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC11132148/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Aspergillosi, invasiva disseminata (23.5%) ; Insulinoma (7.7%) ; Ipertensione arteriosa sistemica (5.9%) ; Epatopatia associata al rame (5.9%) ; Piuria (5.7%)
- Traccia domande: Poliuria e polidipsia=>skip (129->129) | anoressia=>skip (129->129) | inappetenza=>yes (129->64) | ittero=>skip (64->64) | salivazione=>skip (64->64) | diarrea=>skip (64->64) | melena=>skip (64->64) | versamento=>skip (64->64)

### CR43 - Diabete insipido centrale
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC7934035/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Iperosmolarità (67.3%) ; Tossicosi da cioccolato (17.4%) ; Poliuria e polidipsia (15.3%)
- Traccia domande: anoressia=>skip (83->83) | poliuria e polidipsia=>skip (83->83) | disidratazione=>yes (83->23) | stomatiti=>skip (23->23) | diarrea=>skip (23->23) | inappetenza=>skip (23->23) | febbre=>skip (23->23) | mucose=>skip (23->23)

### CR44 - Malformazione neurologica / meningoencefalocele
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC7472124/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Peritonite Infettiva Felina (FIP) (42.2%) ; Tumori al cervello (30.6%) ; Criptococcosi (24.2%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (1.6%) ; Insulinoma (1.2%)
- Traccia domande: anoressia=>skip (125->125) | poliuria e polidipsia=>skip (125->125) | atassia=>yes (125->43) | ptialismo=>skip (43->43) | saliva=>skip (43->43) | dispnea=>skip (43->43) | inappetenza=>skip (43->43) | febbre=>skip (43->43)

### CR45 - Epilessia / malformazione tipo Dandy-Walker
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC10291414/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Encefalite (41.2%) ; Polioencefalomielite – Gatti (33.9%) ; Lesione cerebrale (25.0%)
- Traccia domande: anoressia=>skip (125->125) | poliuria e polidipsia=>skip (125->125) | atassia=>yes (125->43) | ptialismo=>skip (43->43) | saliva=>skip (43->43) | dispnea=>skip (43->43) | inappetenza=>skip (43->43) | febbre=>skip (43->43)

### CR46 - Ipoadrenocorticismo / demielinizzazione osmotica
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC9247564/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Tossicosi da aspirina (38.1%) ; Aspergillosi, invasiva disseminata (10.1%) ; Toxoplasmosi (8.2%) ; Acidosi Metabolica (6.5%) ; Anomalia vascolare portosistemica, congenita (6.2%)
- Traccia domande: anoressia=>skip (281->281) | poliuria e polidipsia=>skip (281->281) | diarrea=>yes (281->106) | disidratazione=>skip (106->106) | febbre=>skip (106->106) | inappetenza=>skip (106->106) | letargia=>skip (106->106) | polidipsia=>skip (106->106)

### CR47 - Epilessia / stato epilettico
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC11185869/
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Sindrome del seno malato (15.1%) ; Colpo di calore e ipertermia (12.0%) ; Shock, cardiogeno (12.0%) ; Shock, ipovolemico (12.0%) ; Shock, settico (12.0%)
- Traccia domande: poliuria e polidipsia=>skip (87->87) | salivazione=>skip (87->87) | anoressia=>skip (87->87) | atassia=>skip (87->87) | saliva=>skip (87->87) | febbre=>skip (87->87) | ptialismo=>skip (87->87) | letargia=>skip (87->87)

### CR49 - Dermatite parassitaria da Leporacarus
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC7786979/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Dermatosi, esfoliativa (41.1%) ; Dermatite necrolitica superficiale (33.1%) ; Linfoma cutaneo epiteliotropico (18.9%) ; Blefarite (6.9%)
- Traccia domande: squame=>skip (42->42) | alopecia=>yes (42->18) | foruncolosi=>skip (18->18) | circolare=>skip (18->18) | edema=>skip (18->18) | congiuntiva=>skip (18->18) | stomatite=>skip (18->18) | diarrea=>skip (18->18)

### CR50 - Demodicosi / dermatite da Malassezia
- Fonte: https://pmc.ncbi.nlm.nih.gov/articles/PMC2654875/
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Piodermite (47.9%) ; Reazioni alimentari, dermatologiche (41.6%) ; Demodicosi (10.5%)
- Traccia domande: circolare=>skip (37->37) | prurito=>yes (37->13) | squame=>yes (13->7) | foruncolosi=>yes (7->3)

## Fonti online usate
- CR01 Pancreatite canina / necrosi pancreatica incapsulata: https://pmc.ncbi.nlm.nih.gov/articles/PMC11927101/
- CR02 Pancreatite canina: https://pmc.ncbi.nlm.nih.gov/articles/PMC2808289/
- CR03 Pancreatite canina / torsione pancreatica: https://pmc.ncbi.nlm.nih.gov/articles/PMC4399732/
- CR04 Ostruzione biliare extraepatica / massa duodenale: https://pmc.ncbi.nlm.nih.gov/articles/PMC12540088/
- CR05 Intussuscezione gastrica: https://pmc.ncbi.nlm.nih.gov/articles/PMC7296876/
- CR06 Helicobacter spp. / gastrite: https://pmc.ncbi.nlm.nih.gov/articles/PMC9372449/
- CR07 Intussuscezione gastrica: https://pmc.ncbi.nlm.nih.gov/articles/PMC9677410/
- CR08 Gastroenterite eosinofila: https://pmc.ncbi.nlm.nih.gov/articles/PMC10507168/
- CR09 Neoplasia pancreatica / carcinoma pancreatico: https://pmc.ncbi.nlm.nih.gov/articles/PMC11322092/
- CR10 Malattia idiopatica delle basse vie urinarie feline: https://pmc.ncbi.nlm.nih.gov/articles/PMC8062804/
- CR11 Urolitiasi da struvite nel gatto: https://pmc.ncbi.nlm.nih.gov/articles/PMC12375161/
- CR12 Tossicosi del giglio / danno renale acuto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10354244/
- CR13 Tossicosi da FANS / ibuprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC9218894/
- CR14 Tossicosi da minoxidil / edema polmonare non cardiogeno: https://pmc.ncbi.nlm.nih.gov/articles/PMC11296221/
- CR15 Tossicosi da baclofen: https://pmc.ncbi.nlm.nih.gov/articles/PMC8312170/
- CR16 Tossicosi da tramadolo / sindrome serotoninergica: https://pmc.ncbi.nlm.nih.gov/articles/PMC11148885/
- CR17 Tossicosi da organofosfati/piretroidi: https://pmc.ncbi.nlm.nih.gov/articles/PMC8488412/
- CR18 Tossicosi da FANS / ibuprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC13000437/
- CR19 Tossicosi da pseudoefedrina/fenilefrina: https://pmc.ncbi.nlm.nih.gov/articles/PMC3377463/
- CR20 Metaemoglobinemia: https://pmc.ncbi.nlm.nih.gov/articles/PMC12152687/
- CR21 Tossicosi da cioccolato: https://pmc.ncbi.nlm.nih.gov/articles/PMC12477733/
- CR22 Tossicosi da FANS / carprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC9790471/
- CR23 Ipertensione polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC6282261/
- CR24 Polmonite / consolidamento polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC10752369/
- CR25 Babesiosi con distress respiratorio acuto: https://pmc.ncbi.nlm.nih.gov/articles/PMC9361806/
- CR26 Piotorace: https://pmc.ncbi.nlm.nih.gov/articles/PMC12071059/
- CR27 Toxoplasmosi respiratoria: https://pmc.ncbi.nlm.nih.gov/articles/PMC10818954/
- CR28 Collasso tracheale: https://pmc.ncbi.nlm.nih.gov/articles/PMC9297796/
- CR29 Linfoma felino con ostruzione delle alte vie aeree: https://pmc.ncbi.nlm.nih.gov/articles/PMC6656815/
- CR30 Ipertensione polmonare / stenosi vena polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC12020107/
- CR31 Malformazione cardiovascolare / drenaggio venoso polmonare anomalo: https://pmc.ncbi.nlm.nih.gov/articles/PMC7694797/
- CR32 Sincope: https://pmc.ncbi.nlm.nih.gov/articles/PMC9597924/
- CR33 Sincope da deglutizione: https://pmc.ncbi.nlm.nih.gov/articles/PMC5880826/
- CR34 Torsione del lobo polmonare / sincope tussiva: https://pmc.ncbi.nlm.nih.gov/articles/PMC3095166/
- CR35 Malattia mitralica degenerativa / rottura atriale: https://pmc.ncbi.nlm.nih.gov/articles/PMC12833564/
- CR36 Ipotiroidismo / crisi mixedematosa: https://pmc.ncbi.nlm.nih.gov/articles/PMC12752831/
- CR37 Diabete mellito con complicazioni / blocco atrioventricolare: https://pmc.ncbi.nlm.nih.gov/articles/PMC12309405/
- CR38 Iperadrenocorticismo canino: https://pmc.ncbi.nlm.nih.gov/articles/PMC4137925/
- CR39 Diabete Mellito Con Stato Iperglicemico Iperosmolare: https://pmc.ncbi.nlm.nih.gov/articles/PMC9484192/
- CR40 Diabete insipido / polidipsia primaria: https://pmc.ncbi.nlm.nih.gov/articles/PMC5362011/
- CR41 Iperaldosteronismo primario: https://pmc.ncbi.nlm.nih.gov/articles/PMC11092530/
- CR42 Linfoma renale felino: https://pmc.ncbi.nlm.nih.gov/articles/PMC11132148/
- CR43 Diabete insipido centrale: https://pmc.ncbi.nlm.nih.gov/articles/PMC7934035/
- CR44 Malformazione neurologica / meningoencefalocele: https://pmc.ncbi.nlm.nih.gov/articles/PMC7472124/
- CR45 Epilessia / malformazione tipo Dandy-Walker: https://pmc.ncbi.nlm.nih.gov/articles/PMC10291414/
- CR46 Ipoadrenocorticismo / demielinizzazione osmotica: https://pmc.ncbi.nlm.nih.gov/articles/PMC9247564/
- CR47 Epilessia / stato epilettico: https://pmc.ncbi.nlm.nih.gov/articles/PMC11185869/
- CR48 Reazione avversa a farmaco / dermatite immunomediata: https://pmc.ncbi.nlm.nih.gov/articles/PMC9478576/
- CR49 Dermatite parassitaria da Leporacarus: https://pmc.ncbi.nlm.nih.gov/articles/PMC7786979/
- CR50 Demodicosi / dermatite da Malassezia: https://pmc.ncbi.nlm.nih.gov/articles/PMC2654875/
