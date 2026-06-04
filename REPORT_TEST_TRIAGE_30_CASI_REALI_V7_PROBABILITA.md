# REPORT TEST TRIAGE (30 CASI REALI ONLINE)

- Data: 2026-02-22T17:58:46.743Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi: `triage_cases_30_reali_online.json`
- Esito globale: **10/30 OK** | Parziali: 20 | KO: 0
- Flusso triage valido: **30/30**
- Match patologia attesa (top-10): **10/30**
- Normalizzazione probabilita (somma=100): **30/30**
- Riduzione media candidati: **81%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|
| C01 | Parvovirus canino | 138 | 34 | 75% | diarrea | Appestare (19.5%) | no | no | PARZIALE |
| C02 | Panleucopenia felina | 193 | 31 | 84% | diarrea | Appestare (10.4%) | no | no | PARZIALE |
| C03 | Leptospirosi canina | 150 | 12 | 92% | diarrea | Mucocele della cistifellea (13.1%) | si | no | OK |
| C04 | Diabete mellito cane | 64 | 4 | 94% | diarrea | Epatopatia vacuolare di tipo glicogeno (37.6%) | no | no | PARZIALE |
| C05 | Diabete mellito gatto | 61 | 4 | 93% | poliuria | Renomegalia (30.1%) | no | no | PARZIALE |
| C06 | Ipertiroidismo felino | 117 | 15 | 87% | inappetenza | Iperparatiroidismo (11.2%) | no | no | PARZIALE |
| C07 | Iperadrenocorticismo (Cushing) | 73 | 4 | 95% | polidipsia | Epatopatia vacuolare di tipo glicogeno (77.8%) | no | no | PARZIALE |
| C08 | Ipoadrenocorticismo (Addison) | 211 | 44 | 79% | diarrea | Panleucopenia felina (9.3%) | no | no | PARZIALE |
| C09 | Piometra | 123 | 14 | 89% | febbre | Mucocele della cistifellea (16.3%) | no | no | PARZIALE |
| C10 | Pancreatite canina | 211 | 17 | 92% | diarrea | Panleucopenia felina (14.6%) | no | no | PARZIALE |
| C11 | Sindrome da diarrea emorragica acuta | 97 | 49 | 49% | febbre | Appestare (16.4%) | si | no | OK |
| C12 | Malattia renale cronica | 69 | 28 | 59% | poliuria | Iperparatiroidismo (9.5%) | no | no | PARZIALE |
| C13 | Glomerulonefrite | 60 | 6 | 90% | poliuria | Glomerulonefrite (41.9%) | si | no | OK |
| C14 | Ostruzione urinaria | 57 | 5 | 91% | ematuria | Pielonefrite (63.4%) | si | no | OK |
| C15 | Pielonefrite batterica | 122 | 17 | 86% | inappetenza | Mucocele della cistifellea (18.2%) | si | no | OK |
| C16 | Filariosi cardiopolmonare | 69 | 20 | 71% | dispnea | Ipertensione polmonare (14.2%) | no | no | PARZIALE |
| C17 | Malattia mixomatosa valvola mitrale | 69 | 37 | 46% | dispnea | Carcinoma a cellule squamose, polmone (10.6%) | no | no | PARZIALE |
| C18 | Cardiomiopatia dilatativa cane | 117 | 8 | 93% | letargia | Malattia di Chagas (tripanosomiasi americana) (47.6%) | si | no | OK |
| C19 | Cardiomiopatia ipertrofica gatto | 71 | 17 | 76% | tosse | Cardiomiopatia, ventricolo destro aritmogeno - Gatti (10.2%) | no | no | PARZIALE |
| C20 | Asma felino | 66 | 34 | 48% | dispnea | Lesioni al cavo elettrico (6.5%) | no | no | PARZIALE |
| C21 | Cimurro canino | 122 | 13 | 89% | inappetenza | Infezioni da coronavirus canino (28.1%) | no | no | PARZIALE |
| C22 | Ehrlichiosi/Anaplasmosi | 122 | 9 | 93% | inappetenza | Gastroenterite, sindrome da diarrea emorragica acuta (20.9%) | si | no | OK |
| C23 | Borreliosi di Lyme | 45 | 9 | 80% | febbre | Ehrlichiosi e anaplasmosi (22.8%) | no | no | PARZIALE |
| C24 | Anemia immunomediata | 140 | 22 | 84% | febbre | Linfoma: cani (11.0%) | si | no | OK |
| C25 | Ipotiroidismo canino | 140 | 7 | 95% | febbre | Linfoma: cani (32.5%) | no | no | PARZIALE |
| C26 | Dermatite atopica canina | 32 | 6 | 81% | alopecia | Reazioni alimentari, dermatologiche (66.2%) | no | no | PARZIALE |
| C27 | Otite esterna/media | 32 | 7 | 78% | alopecia | Carcinoma a cellule squamose, orecchio (44.4%) | no | no | PARZIALE |
| C28 | Malattia del legamento crociato craniale | 45 | 10 | 78% | febbre | Malattia Del Legamento Crociato, Craniale (14.1%) | si | no | OK |
| C29 | Malattia del disco intervertebrale | 199 | 24 | 88% | vomito | Coccidioidomicosi (9.5%) | si | no | OK |
| C30 | Anomalia portosistemica congenita | 140 | 38 | 73% | febbre | Malattia renale cronica (12.6%) | no | no | PARZIALE |

## Casi non OK

### C01 - Parvovirus canino
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Appestare (19.5%) ; Gastroenterite, sindrome da diarrea emorragica acuta (16.0%) ; Colibacillosi (15.7%) ; Infezioni da coronavirus canino (8.5%) ; Epatite canina infettiva (virale). (3.9%)
- Traccia domande: diarrea=>yes (138->73) | febbre=>yes (73->34) | poliuria=>skip (34->34) | ittero=>skip (34->34) | polidipsia=>skip (34->34) | convulsioni=>skip (34->34) | versamento=>skip (34->34) | epatomegalia=>skip (34->34)

### C02 - Panleucopenia felina
- Fonte: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Appestare (10.4%) ; Colibacillosi (8.4%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (7.6%) ; Sindrome ipereosinofila (HES) (7.3%) ; Criptococcosi (6.1%)
- Traccia domande: diarrea=>yes (193->70) | febbre=>yes (70->31) | poliuria=>skip (31->31) | polidipsia=>skip (31->31) | ittero=>skip (31->31) | melena=>skip (31->31) | convulsioni=>skip (31->31) | dispnea=>skip (31->31)

### C04 - Diabete mellito cane
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (37.6%) ; Adenocarcinoma della tiroide: cani (25.3%) ; Insulinoma (25.3%) ; Iperadrenocorticismo (sindrome di Cushing) – Cani (11.8%)
- Traccia domande: diarrea=>skip (64->64) | inappetenza=>skip (64->64) | vomito=>skip (64->64) | letargia=>yes (64->37) | ittero=>skip (37->37) | disidratazione=>skip (37->37) | febbre=>skip (37->37) | epatomegalia=>skip (37->37)

### C05 - Diabete mellito gatto
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Renomegalia (30.1%) ; Glomerulonefrite (26.2%) ; Leucemia Linfocitica Cronica (24.6%) ; Insufficienza pancreatica esocrina (19.1%)
- Traccia domande: poliuria=>yes (61->39) | diarrea=>skip (39->39) | epatomegalia=>skip (39->39) | febbre=>skip (39->39) | inappetenza=>skip (39->39) | ittero=>skip (39->39) | disidratazione=>skip (39->39) | vomito=>skip (39->39)

### C06 - Ipertiroidismo felino
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Iperparatiroidismo (11.2%) ; Ipertensione arteriosa sistemica (8.3%) ; Feocromocitoma (8.3%) ; Amiloidosi (8.2%) ; Epatopatia associata al rame (8.0%)
- Traccia domande: inappetenza=>skip (117->117) | vomito=>yes (117->52) | poliuria=>yes (52->15) | ittero=>skip (15->15) | epatomegalia=>skip (15->15) | versamento=>skip (15->15) | disidratazione=>skip (15->15) | distensione=>skip (15->15)

### C07 - Iperadrenocorticismo (Cushing)
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (77.8%) ; Ansimare e Tachipnea (10.1%) ; Adenocarcinoma della tiroide: cani (6.0%) ; Insulinoma (6.0%)
- Traccia domande: polidipsia=>yes (73->41) | ittero=>skip (41->41) | diarrea=>skip (41->41) | febbre=>skip (41->41) | epatomegalia=>skip (41->41) | inappetenza=>skip (41->41) | versamento=>skip (41->41) | convulsioni=>skip (41->41)

### C08 - Ipoadrenocorticismo (Addison)
- Fonte: https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Panleucopenia felina (9.3%) ; Gastroenterite, sindrome da diarrea emorragica acuta (9.2%) ; Malattia renale cronica (9.1%) ; Colibacillosi (9.0%) ; Appestare (7.7%)
- Traccia domande: diarrea=>yes (211->77) | febbre=>skip (77->77) | polidipsia=>skip (77->77) | poliuria=>skip (77->77) | letargia=>yes (77->44) | ittero=>skip (44->44) | convulsioni=>skip (44->44) | versamento=>skip (44->44)

### C09 - Piometra
- Fonte: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Mucocele della cistifellea (16.3%) ; Iperosmolarità (11.0%) ; Aspergillosi, invasiva disseminata (9.6%) ; Ittero (9.3%) ; Linfoma: cani (8.1%)
- Traccia domande: febbre=>yes (123->52) | convulsioni=>skip (52->52) | atassia=>skip (52->52) | diarrea=>skip (52->52) | poliuria=>yes (52->14) | ittero=>skip (14->14) | epatomegalia=>skip (14->14) | versamento=>skip (14->14)

### C10 - Pancreatite canina
- Fonte: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Panleucopenia felina (14.6%) ; Gastroenterite, sindrome da diarrea emorragica acuta (14.4%) ; Malattia renale cronica (14.3%) ; Aborto spontaneo (interruzione precoce della gravidanza) - Cani (10.7%) ; Mucocele della cistifellea (10.7%)
- Traccia domande: diarrea=>skip (211->211) | inappetenza=>yes (211->90) | poliuria=>skip (90->90) | febbre=>skip (90->90) | polidipsia=>skip (90->90) | letargia=>yes (90->55) | disidratazione=>yes (55->17) | stomatiti=>skip (17->17)

### C12 - Malattia renale cronica
- Fonte: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Iperparatiroidismo (9.5%) ; Ipertensione arteriosa sistemica (7.0%) ; Feocromocitoma (7.0%) ; Amiloidosi (6.9%) ; Epatopatia associata al rame (6.8%)
- Traccia domande: poliuria=>yes (69->41) | ittero=>skip (41->41) | diarrea=>skip (41->41) | febbre=>skip (41->41) | epatomegalia=>skip (41->41) | inappetenza=>yes (41->28) | anoressia=>skip (28->28) | versamento=>skip (28->28)

### C16 - Filariosi cardiopolmonare
- Fonte: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ipertensione polmonare (14.2%) ; Versamento pleurico (14.1%) ; Polmonite eosinofila (12.7%) ; Carcinoma a cellule squamose, polmone (11.8%) ; Chemodectoma (11.6%)
- Traccia domande: dispnea=>yes (69->37) | sincope=>skip (37->37) | inappetenza=>skip (37->37) | febbre=>skip (37->37) | letargia=>yes (37->20) | edema=>skip (20->20) | atassia=>skip (20->20) | diarrea=>skip (20->20)

### C17 - Malattia mixomatosa valvola mitrale
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, polmone (10.6%) ; Chemodectoma (10.4%) ; Ipertensione polmonare (8.7%) ; Pneumocistosi (8.7%) ; Versamento pleurico (8.7%)
- Traccia domande: dispnea=>yes (69->37) | sincope=>skip (37->37) | inappetenza=>skip (37->37) | febbre=>skip (37->37) | letargia=>skip (37->37) | vomito=>skip (37->37) | edema=>skip (37->37) | diarrea=>skip (37->37)

### C19 - Cardiomiopatia ipertrofica gatto
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/hypertrophic-cardiomyopathy-in-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Cardiomiopatia, ventricolo destro aritmogeno - Gatti (10.2%) ; Chemodectoma (10.2%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (9.1%) ; Versamento pleurico (8.9%) ; Emangiosarcoma, Milza e Fegato (8.8%)
- Traccia domande: tosse=>skip (71->71) | dispnea=>yes (71->28) | distensione=>skip (28->28) | vomito=>skip (28->28) | mucose=>skip (28->28) | febbre=>skip (28->28) | sincope=>skip (28->28) | letargia=>yes (28->17)

### C20 - Asma felino
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Lesioni al cavo elettrico (6.5%) ; Ipertensione polmonare (5.4%) ; Pneumocistosi (5.4%) ; Tossicosi da oli essenziali (5.4%) ; Versamento pleurico (5.4%)
- Traccia domande: dispnea=>yes (66->34) | febbre=>skip (34->34) | inappetenza=>skip (34->34) | letargia=>skip (34->34) | vomito=>skip (34->34) | sincope=>skip (34->34) | edema=>skip (34->34) | diarrea=>skip (34->34)

### C21 - Cimurro canino
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/distemper-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Infezioni da coronavirus canino (28.1%) ; Criptococcosi (27.0%) ; Aspergillosi, invasiva disseminata (7.2%) ; Linfoma: cani (7.1%) ; Malattia da avvelenamento da salmone (4.3%)
- Traccia domande: inappetenza=>skip (122->122) | letargia=>skip (122->122) | vomito=>yes (122->52) | convulsioni=>yes (52->22) | ptialismo=>skip (22->22) | dispnea=>skip (22->22) | diarrea=>yes (22->13) | poliuria=>skip (13->13)

### C23 - Borreliosi di Lyme
- Fonte: https://www.merckvetmanual.com/infectious-diseases/spirochetes/lyme-disease-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ehrlichiosi e anaplasmosi (22.8%) ; Artrite, settico (22.5%) ; Panosteite (21.9%) ; Aspergillosi, invasiva disseminata (16.3%) ; Coccidioidomicosi (11.6%)
- Traccia domande: febbre=>yes (45->9) | anoressia=>skip (9->9) | congiuntiva=>skip (9->9) | tosse=>skip (9->9) | atassia=>skip (9->9) | convulsioni=>skip (9->9) | linfoadenomegalia=>skip (9->9) | edema=>skip (9->9)

### C25 - Ipotiroidismo canino
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hypothyroidism-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Linfoma: cani (32.5%) ; Sindrome da colangite/colangioepatite (21.8%) ; Iperadrenocorticismo (sindrome di Cushing) – Cani (19.6%) ; Mixedema e coma mixedema (7.3%) ; Epatopatia vacuolare di tipo glicogeno (7.2%)
- Traccia domande: febbre=>skip (140->140) | inappetenza=>skip (140->140) | vomito=>skip (140->140) | diarrea=>skip (140->140) | convulsioni=>skip (140->140) | atassia=>skip (140->140) | poliuria=>skip (140->140) | polidipsia=>skip (140->140)

### C26 - Dermatite atopica canina
- Fonte: https://www.merckvetmanual.com/integumentary-system/skin-diseases-of-dogs-and-cats/canine-atopic-dermatitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Reazioni alimentari, dermatologiche (66.2%) ; Demodicosi (14.5%) ; Dermatite da Malassezia (12.0%) ; Acari dell'orecchio (2.7%) ; Infezioni da stafilococco (2.3%)
- Traccia domande: alopecia=>skip (32->32) | squame=>skip (32->32) | diarrea=>skip (32->32) | congiuntiva=>skip (32->32) | vomito=>skip (32->32) | febbre=>skip (32->32) | foruncolosi=>skip (32->32) | dispnea=>skip (32->32)

### C27 - Otite esterna/media
- Fonte: https://www.merckvetmanual.com/ear-disorders/diseases-of-the-ear-in-small-animals/otitis-externa-and-media-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, orecchio (44.4%) ; Dermatite atopica (10.4%) ; Dermatite necrolitica superficiale (10.1%) ; Adenite sebacea, granulomatosa (10.0%) ; Pododermite (9.8%)
- Traccia domande: alopecia=>skip (32->32) | squame=>skip (32->32) | diarrea=>skip (32->32) | congiuntiva=>skip (32->32) | vomito=>skip (32->32) | febbre=>skip (32->32) | foruncolosi=>skip (32->32) | dispnea=>skip (32->32)

### C30 - Anomalia portosistemica congenita
- Fonte: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Malattia renale cronica (12.6%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (10.8%) ; Tossicosi da piombo (10.8%) ; Sindrome ipereosinofila (HES) (7.5%) ; Infezioni da coronavirus canino (6.5%)
- Traccia domande: febbre=>skip (140->140) | inappetenza=>yes (140->86) | poliuria=>skip (86->86) | diarrea=>yes (86->38) | polidipsia=>skip (38->38) | ittero=>skip (38->38) | versamento=>skip (38->38) | disidratazione=>skip (38->38)

## Fonti online usate
- C01 Parvovirus canino: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- C02 Panleucopenia felina: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- C03 Leptospirosi canina: https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs
- C04 Diabete mellito cane: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- C05 Diabete mellito gatto: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- C06 Ipertiroidismo felino: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- C07 Iperadrenocorticismo (Cushing): https://www.merckvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- C08 Ipoadrenocorticismo (Addison): https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- C09 Piometra: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- C10 Pancreatite canina: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- C11 Sindrome da diarrea emorragica acuta: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/acute-hemorrhagic-diarrhea-syndrome-in-dogs
- C12 Malattia renale cronica: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- C13 Glomerulonefrite: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/glomerular-disease-in-dogs-and-cats
- C14 Ostruzione urinaria: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/obstructive-uropathy-in-dogs-and-cats
- C15 Pielonefrite batterica: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/pyelonephritis-in-dogs-and-cats
- C16 Filariosi cardiopolmonare: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- C17 Malattia mixomatosa valvola mitrale: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- C18 Cardiomiopatia dilatativa cane: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/dilated-cardiomyopathy-in-dogs
- C19 Cardiomiopatia ipertrofica gatto: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/hypertrophic-cardiomyopathy-in-cats
- C20 Asma felino: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- C21 Cimurro canino: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/distemper-in-dogs
- C22 Ehrlichiosi/Anaplasmosi: https://www.merckvetmanual.com/infectious-diseases/rickettsiae/ehrlichiosis-and-anaplasmosis-in-dogs-and-cats
- C23 Borreliosi di Lyme: https://www.merckvetmanual.com/infectious-diseases/spirochetes/lyme-disease-in-dogs
- C24 Anemia immunomediata: https://www.merckvetmanual.com/blood-disorders-of-dogs-and-cats/anemia-in-dogs-and-cats/autoimmune-hemolytic-anemia-in-dogs-and-cats
- C25 Ipotiroidismo canino: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hypothyroidism-in-dogs
- C26 Dermatite atopica canina: https://www.merckvetmanual.com/integumentary-system/skin-diseases-of-dogs-and-cats/canine-atopic-dermatitis
- C27 Otite esterna/media: https://www.merckvetmanual.com/ear-disorders/diseases-of-the-ear-in-small-animals/otitis-externa-and-media-in-small-animals
- C28 Malattia del legamento crociato craniale: https://www.merckvetmanual.com/musculoskeletal-system/joint-disease-and-trauma-in-small-animals/cruciate-ligament-disease-in-dogs
- C29 Malattia del disco intervertebrale: https://www.merckvetmanual.com/musculoskeletal-system/bone-joint-and-muscle-disorders-in-small-animals/intervertebral-disk-disease-in-dogs-and-cats
- C30 Anomalia portosistemica congenita: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
