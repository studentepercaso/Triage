# REPORT TEST TRIAGE (20 CASI REALI ONLINE)

- Data: 2026-02-21T22:24:39.637Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi: `triage_cases_20_reali_online.json`
- Esito globale: **5/20 OK** | Parziali: 15 | KO: 0
- Flusso triage valido: **20/20**
- Match patologia attesa (top-10): **5/20**
- Normalizzazione probabilita (somma=100): **20/20**
- Riduzione media candidati: **86%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|
| C01 | Parvovirus canino | 85 | 1 | 99% | diarrea | Infezioni da coronavirus canino (100.0%) | no | no | PARZIALE |
| C02 | Panleucopenia felina | 81 | 8 | 90% | diarrea | Appestare (21.8%) | no | no | PARZIALE |
| C03 | Leptospirosi canina | 137 | 10 | 93% | diarrea | Sindrome epatocutanea (18.0%) | si | no | OK |
| C04 | Diabete mellito cane | 30 | 1 | 97% | epatomegalia | Epatopatia vacuolare di tipo glicogeno (100.0%) | no | no | PARZIALE |
| C06 | Ipertiroidismo felino | 49 | 8 | 84% | diarrea | Ipertensione arteriosa sistemica (13.9%) | no | no | PARZIALE |
| C07 | Iperadrenocorticismo (Cushing) | 32 | 1 | 97% | ittero | Epatopatia vacuolare di tipo glicogeno (100.0%) | no | no | PARZIALE |
| C08 | Ipoadrenocorticismo (Addison) | 105 | 3 | 97% | diarrea | Gastroenterite, sindrome da diarrea emorragica acuta (37.1%) | no | no | PARZIALE |
| C09 | Piometra | 75 | 9 | 88% | convulsioni | Mucocele della cistifellea (19.8%) | no | no | PARZIALE |
| C10 | Pancreatite canina | 105 | 3 | 97% | diarrea | Gastroenterite, sindrome da diarrea emorragica acuta (49.2%) | no | no | PARZIALE |
| C11 | Sindrome da diarrea emorragica acuta | 3 | 2 | 33% | - | Gastroenterite, sindrome da diarrea emorragica acuta (66.1%) | si | no | OK |
| C12 | Malattia renale cronica | 34 | 8 | 76% | convulsioni | Sindrome epatocutanea (15.4%) | no | no | PARZIALE |
| C14 | Ostruzione urinaria | 4 | 1 | 75% | - | Parassiti delle vie urinarie (100.0%) | si | no | OK |
| C16 | Filariosi cardiopolmonare | 45 | 6 | 87% | tachipnea | Versamento pleurico (21.7%) | no | no | PARZIALE |
| C17 | Malattia mixomatosa valvola mitrale | 35 | 10 | 71% | tachipnea | Carcinoma a cellule squamose, polmone (13.2%) | no | no | PARZIALE |
| C20 | Asma felino | 43 | 13 | 70% | tachipnea | Lesioni al cavo elettrico (10.7%) | no | no | PARZIALE |
| C22 | Ehrlichiosi/Anaplasmosi | 94 | 4 | 96% | convulsioni | Ehrlichiosi e anaplasmosi (40.3%) | si | no | OK |
| C24 | Anemia immunomediata | 84 | 3 | 96% | febbre | Ittero (43.4%) | no | no | PARZIALE |
| C26 | Dermatite atopica canina | 23 | 1 | 96% | alopecia | Reazioni alimentari, dermatologiche (100.0%) | no | no | PARZIALE |
| C28 | Malattia del legamento crociato craniale | 21 | 3 | 86% | febbre | Malattia Del Legamento Crociato, Craniale (33.4%) | si | no | OK |
| C30 | Anomalia portosistemica congenita | 71 | 6 | 92% | febbre | Malattia renale cronica (32.0%) | no | no | PARZIALE |

## Casi non OK

### C01 - Parvovirus canino
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Infezioni da coronavirus canino (100.0%)
- Traccia domande: diarrea=>yes (85->41) | polidipsia=>skip (41->41) | poliuria=>skip (41->41) | febbre=>yes (41->18) | epatomegalia=>skip (18->18) | melena=>skip (18->18) | ittero=>skip (18->18) | convulsioni=>skip (18->18)

### C02 - Panleucopenia felina
- Fonte: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Appestare (21.8%) ; Sindrome ipereosinofila (HES) (21.5%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (15.8%) ; Infezioni da coronavirus canino (9.5%) ; Epatite, suppurativa e ascesso epatico (8.1%)
- Traccia domande: diarrea=>yes (81->40) | disidratazione=>skip (40->40) | polidipsia=>skip (40->40) | melena=>skip (40->40) | febbre=>yes (40->17) | poliuria=>skip (17->17) | ittero=>skip (17->17) | convulsioni=>skip (17->17)

### C04 - Diabete mellito cane
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (100.0%)
- Traccia domande: epatomegalia=>skip (30->30) | ittero=>skip (30->30) | febbre=>skip (30->30) | diarrea=>skip (30->30) | anoressia=>skip (30->30) | letargia=>yes (30->19) | tachipnea=>skip (19->19) | convulsioni=>skip (19->19)

### C06 - Ipertiroidismo felino
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ipertensione arteriosa sistemica (13.9%) ; Feocromocitoma (13.8%) ; Amiloidosi (13.6%) ; Epatopatia associata al rame (13.3%) ; Epatite, suppurativa e ascesso epatico (11.5%)
- Traccia domande: diarrea=>skip (49->49) | distensione=>skip (49->49) | dispnea=>skip (49->49) | letargia=>skip (49->49) | vomito=>yes (49->27) | disidratazione=>skip (27->27) | ittero=>skip (27->27) | poliuria=>yes (27->9)

### C07 - Iperadrenocorticismo (Cushing)
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatopatia vacuolare di tipo glicogeno (100.0%)
- Traccia domande: ittero=>skip (32->32) | epatomegalia=>skip (32->32) | disidratazione=>skip (32->32) | febbre=>skip (32->32) | diarrea=>skip (32->32) | letargia=>yes (32->19) | tachipnea=>skip (19->19) | convulsioni=>skip (19->19)

### C08 - Ipoadrenocorticismo (Addison)
- Fonte: https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (37.1%) ; Malattia renale cronica (36.8%) ; Colibacillosi (26.1%)
- Traccia domande: diarrea=>yes (105->59) | febbre=>skip (59->59) | letargia=>yes (59->30) | poliuria=>skip (30->30) | polidipsia=>skip (30->30) | ittero=>skip (30->30) | convulsioni=>skip (30->30) | atassia=>skip (30->30)

### C09 - Piometra
- Fonte: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Mucocele della cistifellea (19.8%) ; Iperosmolarità (13.4%) ; Aspergillosi, invasiva disseminata (11.7%) ; Ittero (11.3%) ; Infestazione da trematodi epatici (10.0%)
- Traccia domande: convulsioni=>skip (75->75) | febbre=>yes (75->37) | depressione=>skip (37->37) | atassia=>skip (37->37) | diarrea=>skip (37->37) | poliuria=>yes (37->10) | epatomegalia=>skip (10->10) | tachipnea=>skip (10->10)

### C10 - Pancreatite canina
- Fonte: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (49.2%) ; Panleucopenia felina (35.6%) ; Epatite, suppurativa e ascesso epatico (15.2%)
- Traccia domande: diarrea=>skip (105->105) | letargia=>yes (105->46) | polidipsia=>skip (46->46) | poliuria=>skip (46->46) | convulsioni=>skip (46->46) | febbre=>skip (46->46) | dispnea=>skip (46->46) | atassia=>skip (46->46)

### C12 - Malattia renale cronica
- Fonte: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Sindrome epatocutanea (15.4%) ; Ipertensione arteriosa sistemica (13.2%) ; Feocromocitoma (13.1%) ; Amiloidosi (13.0%) ; Epatopatia associata al rame (12.7%)
- Traccia domande: convulsioni=>skip (34->34) | diarrea=>skip (34->34) | disidratazione=>skip (34->34) | febbre=>skip (34->34) | anoressia=>yes (34->21) | melena=>skip (21->21) | ittero=>skip (21->21) | depressione=>skip (21->21)

### C16 - Filariosi cardiopolmonare
- Fonte: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Versamento pleurico (21.7%) ; Polmonite eosinofila (19.5%) ; Tossicosi rodenticida: anticoagulanti (16.6%) ; Ipertensione polmonare (15.6%) ; Perforazione laringea e tracheale (15.4%)
- Traccia domande: tachipnea=>skip (45->45) | dispnea=>yes (45->29) | febbre=>skip (29->29) | sincope=>skip (29->29) | letargia=>yes (29->13) | convulsioni=>skip (13->13) | diarrea=>skip (13->13) | atassia=>skip (13->13)

### C17 - Malattia mixomatosa valvola mitrale
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, polmone (13.2%) ; Chemodectoma (13.0%) ; Ipertensione polmonare (10.9%) ; Pneumocistosi (10.9%) ; Versamento pleurico (10.8%)
- Traccia domande: tachipnea=>yes (35->20) | ascite=>skip (20->20) | edema=>skip (20->20) | distensione=>skip (20->20) | sincope=>skip (20->20) | letargia=>skip (20->20) | dispnea=>yes (20->14) | vomito=>skip (14->14)

### C20 - Asma felino
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Lesioni al cavo elettrico (10.7%) ; Ipertensione polmonare (8.9%) ; Pneumocistosi (8.9%) ; Tossicosi da oli essenziali (8.8%) ; Versamento pleurico (8.8%)
- Traccia domande: tachipnea=>yes (43->20) | distensione=>skip (20->20) | sincope=>skip (20->20) | dispnea=>yes (20->13) | letargia=>skip (13->13) | febbre=>skip (13->13) | edema=>skip (13->13) | vomito=>skip (13->13)

### C24 - Anemia immunomediata
- Fonte: https://www.merckvetmanual.com/blood-disorders-of-dogs-and-cats/anemia-in-dogs-and-cats/autoimmune-hemolytic-anemia-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ittero (43.4%) ; Linfoma: cani (31.2%) ; Leptospirosi (25.4%)
- Traccia domande: febbre=>skip (84->84) | convulsioni=>skip (84->84) | diarrea=>skip (84->84) | anoressia=>skip (84->84) | vomito=>skip (84->84) | tachipnea=>yes (84->23) | tosse=>skip (23->23) | dispnea=>skip (23->23)

### C26 - Dermatite atopica canina
- Fonte: https://www.merckvetmanual.com/integumentary-system/skin-diseases-of-dogs-and-cats/canine-atopic-dermatitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Reazioni alimentari, dermatologiche (100.0%)
- Traccia domande: alopecia=>skip (23->23) | diarrea=>skip (23->23) | vomito=>skip (23->23) | febbre=>skip (23->23) | letargia=>skip (23->23) | anoressia=>skip (23->23) | edema=>skip (23->23) | dispnea=>skip (23->23)

### C30 - Anomalia portosistemica congenita
- Fonte: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Malattia renale cronica (32.0%) ; Tossicosi da piombo (27.2%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (14.0%) ; Sindrome ipereosinofila (HES) (13.5%) ; Infezioni da coronavirus canino (8.4%)
- Traccia domande: febbre=>skip (71->71) | atassia=>skip (71->71) | convulsioni=>yes (71->24) | depressione=>skip (24->24) | polidipsia=>skip (24->24) | diarrea=>yes (24->9) | dispnea=>skip (9->9) | disidratazione=>skip (9->9)

## Fonti online usate
- C01 Parvovirus canino: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- C02 Panleucopenia felina: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- C03 Leptospirosi canina: https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs
- C04 Diabete mellito cane: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- C06 Ipertiroidismo felino: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- C07 Iperadrenocorticismo (Cushing): https://www.merckvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- C08 Ipoadrenocorticismo (Addison): https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- C09 Piometra: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- C10 Pancreatite canina: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- C11 Sindrome da diarrea emorragica acuta: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/acute-hemorrhagic-diarrhea-syndrome-in-dogs
- C12 Malattia renale cronica: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- C14 Ostruzione urinaria: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/obstructive-uropathy-in-dogs-and-cats
- C16 Filariosi cardiopolmonare: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- C17 Malattia mixomatosa valvola mitrale: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- C20 Asma felino: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- C22 Ehrlichiosi/Anaplasmosi: https://www.merckvetmanual.com/infectious-diseases/rickettsiae/ehrlichiosis-and-anaplasmosis-in-dogs-and-cats
- C24 Anemia immunomediata: https://www.merckvetmanual.com/blood-disorders-of-dogs-and-cats/anemia-in-dogs-and-cats/autoimmune-hemolytic-anemia-in-dogs-and-cats
- C26 Dermatite atopica canina: https://www.merckvetmanual.com/integumentary-system/skin-diseases-of-dogs-and-cats/canine-atopic-dermatitis
- C28 Malattia del legamento crociato craniale: https://www.merckvetmanual.com/musculoskeletal-system/joint-disease-and-trauma-in-small-animals/cruciate-ligament-disease-in-dogs
- C30 Anomalia portosistemica congenita: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
