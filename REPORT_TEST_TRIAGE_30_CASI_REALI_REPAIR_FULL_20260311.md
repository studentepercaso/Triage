# REPORT TEST TRIAGE (30 CASI REALI ONLINE)

- Data: 2026-03-11T15:31:25.403Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Casi: `triage_cases_30_reali_online.json`
- Esito globale: **9/30 OK** | Parziali: 0 | KO: 21
- Flusso triage valido: **9/30**
- Match patologia attesa (top-10): **30/30**
- Match patologia attesa (top-1): **26/30**
- Normalizzazione probabilita (somma=100): **30/30**
- Riduzione media candidati: **78%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| C01 | Parvovirus canino | 139 | 29 | 79% | anoressia | Appestare (21.0%) | 2 | no | si | KO |
| C02 | Panleucopenia felina | 194 | 20 | 90% | anoressia | Appestare (13.1%) | 1 | si | si | KO |
| C03 | Leptospirosi canina | 150 | 12 | 92% | anoressia | Mucocele della cistifellea (13.0%) | 1 | si | si | KO |
| C04 | Diabete mellito cane | 62 | 4 | 94% | Poliuria/polidipsia | Epatopatia vacuolare di tipo glicogeno (37.6%) | 1 | si | si | KO |
| C05 | Diabete mellito gatto | 62 | 4 | 94% | Poliuria/polidipsia | Glomerulonefrite (33.3%) | 1 | si | si | KO |
| C06 | Ipertiroidismo felino | 110 | 13 | 88% | anoressia | Ipertensione arteriosa sistemica (10.1%) | 1 | si | si | KO |
| C07 | Iperadrenocorticismo (Cushing) | 73 | 4 | 95% | Poliuria/polidipsia | Epatopatia vacuolare di tipo glicogeno (81.8%) | 1 | si | si | KO |
| C08 | Ipoadrenocorticismo (Addison) | 211 | 76 | 64% | anoressia | Gastroenterite, sindrome da diarrea emorragica acuta (8.3%) | 1 | si | si | KO |
| C09 | Piometra | 124 | 10 | 92% | anoressia | Mucocele della cistifellea (23.3%) | 10 | no | si | KO |
| C10 | Pancreatite canina | 211 | 92 | 56% | anoressia | Gastroenterite, sindrome da diarrea emorragica acuta (10.1%) | 1 | si | si | KO |
| C11 | Sindrome da diarrea emorragica acuta | 95 | 50 | 47% | Vomito, diarrea | Appestare (16.3%) | 1 | si | si | KO |
| C12 | Malattia renale cronica | 69 | 39 | 43% | Poliuria/polidipsia | Ipertensione arteriosa sistemica (7.6%) | 1 | si | si | KO |
| C13 | Glomerulonefrite | 60 | 6 | 90% | anoressia | Glomerulonefrite (50.9%) | 1 | si | si | KO |
| C14 | Ostruzione urinaria | 46 | 5 | 89% | ematuria | Pielonefrite (63.4%) | 1 | si | no | OK |
| C15 | Pielonefrite batterica | 115 | 14 | 88% | anoressia | Mucocele della cistifellea (23.7%) | 1 | si | si | KO |
| C16 | Filariosi cardiopolmonare | 68 | 42 | 38% | Intolleranza all'esercizio | Ipertensione polmonare (12.0%) | 1 | si | si | KO |
| C17 | Malattia mixomatosa valvola mitrale | 68 | 42 | 38% | Intolleranza all'esercizio | Carcinoma a cellule squamose, polmone (8.7%) | 2 | no | si | KO |
| C18 | Cardiomiopatia dilatativa cane | 117 | 8 | 93% | anoressia | Malattia di Chagas (tripanosomiasi americana) (49.6%) | 1 | si | no | OK |
| C19 | Cardiomiopatia ipertrofica gatto | 74 | 31 | 58% | Intolleranza all'esercizio | Cardiomiopatia, ventricolo destro aritmogeno - Gatti (9.7%) | 1 | si | si | KO |
| C20 | Asma felino | 65 | 40 | 38% | Intolleranza all'esercizio | Lesioni al cavo elettrico (5.5%) | 1 | si | si | KO |
| C21 | Cimurro canino | 115 | 5 | 96% | anoressia | Infezioni da coronavirus canino (30.5%) | 1 | si | si | KO |
| C22 | Ehrlichiosi/Anaplasmosi | 115 | 5 | 96% | anoressia | Gastroenterite, sindrome da diarrea emorragica acuta (30.4%) | 2 | no | si | KO |
| C23 | Borreliosi di Lyme | 44 | 5 | 89% | anoressia | Artrite, settico (26.5%) | 1 | si | no | OK |
| C24 | Anemia immunomediata | 141 | 22 | 84% | anoressia | Linfoma: cani (11.2%) | 1 | si | no | OK |
| C25 | Ipotiroidismo canino | 141 | 6 | 96% | anoressia | Linfoma: cani (33.3%) | 1 | si | no | OK |
| C26 | Dermatite atopica canina | 32 | 6 | 81% | alopecia | Reazioni alimentari, dermatologiche (66.2%) | 1 | si | no | OK |
| C27 | Otite esterna/media | 32 | 7 | 78% | alopecia | Carcinoma a cellule squamose, orecchio (44.5%) | 1 | si | no | OK |
| C28 | Malattia del legamento crociato craniale | 44 | 10 | 77% | anoressia | Panosteite (14.2%) | 1 | si | no | OK |
| C29 | Malattia del disco intervertebrale | 199 | 24 | 88% | anoressia | Encefalite (9.1%) | 1 | si | no | OK |
| C30 | Anomalia portosistemica congenita | 141 | 17 | 88% | anoressia | Malattia renale cronica (15.1%) | 1 | si | si | KO |

## Casi non OK

### C01 - Parvovirus canino
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- Stato: KO
- Flusso: KO | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Domande generiche rilevate: Vomito, diarrea, Poliuria/polidipsia
- Top candidati: Appestare (21.0%) ; Gastroenterite, sindrome da diarrea emorragica acuta (17.1%) ; Colibacillosi (16.9%) ; Infezioni da coronavirus canino (9.2%) ; Epatite canina infettiva (virale). (4.1%)
- Traccia domande: anoressia=>skip (139->139) | diarrea=>yes (139->74) | Vomito, diarrea=>skip (74->74) | Poliuria/polidipsia=>skip (74->74) | febbre=>yes (74->29) | convulsioni=>skip (29->29) | melena=>skip (29->29) | dispnea=>skip (29->29)

### C02 - Panleucopenia felina
- Fonte: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Appestare (13.1%) ; Colibacillosi (10.5%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (9.4%) ; Sindrome ipereosinofila (HES) (9.2%) ; Criptococcosi (7.7%)
- Traccia domande: anoressia=>skip (194->194) | inappetenza=>yes (194->87) | Poliuria/polidipsia=>skip (87->87) | diarrea=>yes (87->52) | melena=>skip (52->52) | poliuria=>skip (52->52) | polidipsia=>skip (52->52) | febbre=>yes (52->20)

### C03 - Leptospirosi canina
- Fonte: https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Mucocele della cistifellea (13.0%) ; Sindrome epatocutanea (13.0%) ; Epatite, suppurativa e ascesso epatico (9.3%) ; Epatite granulomatosa (9.2%) ; Linfoma: cani (9.1%)
- Traccia domande: anoressia=>skip (150->150) | diarrea=>skip (150->150) | inappetenza=>yes (150->88) | Poliuria/polidipsia=>skip (88->88) | poliuria=>yes (88->24) | ittero=>yes (24->12) | epatomegalia=>skip (12->12) | melena=>skip (12->12)

### C04 - Diabete mellito cane
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia, poliuria e polidipsia
- Top candidati: Epatopatia vacuolare di tipo glicogeno (37.6%) ; Adenocarcinoma della tiroide: cani (25.4%) ; Insulinoma (25.4%) ; Iperadrenocorticismo (sindrome di Cushing) – Cani (11.6%)
- Traccia domande: Poliuria/polidipsia=>skip (62->62) | anoressia=>skip (62->62) | poliuria e polidipsia=>skip (62->62) | diarrea=>skip (62->62) | inappetenza=>skip (62->62) | vomito=>skip (62->62) | letargia=>yes (62->37) | ittero=>skip (37->37)

### C05 - Diabete mellito gatto
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia, poliuria e polidipsia
- Top candidati: Glomerulonefrite (33.3%) ; Renomegalia (27.3%) ; Leucemia Linfocitica Cronica (22.3%) ; Insufficienza pancreatica esocrina (17.1%)
- Traccia domande: Poliuria/polidipsia=>skip (62->62) | anoressia=>skip (62->62) | poliuria=>yes (62->37) | poliuria e polidipsia=>skip (37->37) | epatomegalia=>skip (37->37) | diarrea=>skip (37->37) | ittero=>skip (37->37) | vomito=>skip (37->37)

### C06 - Ipertiroidismo felino
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Ipertensione arteriosa sistemica (10.1%) ; Feocromocitoma (10.1%) ; Amiloidosi (10.0%) ; Epatopatia associata al rame (9.8%) ; Epatite, suppurativa e ascesso epatico (8.4%)
- Traccia domande: anoressia=>skip (110->110) | inappetenza=>skip (110->110) | vomito=>yes (110->49) | versamento=>skip (49->49) | Poliuria/polidipsia=>skip (49->49) | dispnea=>skip (49->49) | diarrea=>skip (49->49) | polidipsia=>yes (49->13)

### C07 - Iperadrenocorticismo (Cushing)
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia, poliuria e polidipsia
- Top candidati: Epatopatia vacuolare di tipo glicogeno (81.8%) ; Adenocarcinoma della tiroide: cani (6.4%) ; Insulinoma (6.4%) ; Ansimare e Tachipnea (5.4%)
- Traccia domande: Poliuria/polidipsia=>skip (73->73) | anoressia=>skip (73->73) | polidipsia=>yes (73->40) | poliuria e polidipsia=>skip (40->40) | ittero=>skip (40->40) | diarrea=>skip (40->40) | epatomegalia=>skip (40->40) | convulsioni=>skip (40->40)

### C08 - Ipoadrenocorticismo (Addison)
- Fonte: https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Vomito, diarrea, Poliuria/polidipsia
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (8.3%) ; Malattia renale cronica (8.2%) ; Panleucopenia felina (8.2%) ; Colibacillosi (8.1%) ; Appestare (6.9%)
- Traccia domande: anoressia=>skip (211->211) | inappetenza=>skip (211->211) | diarrea=>yes (211->76) | Vomito, diarrea=>skip (76->76) | Poliuria/polidipsia=>skip (76->76) | febbre=>skip (76->76) | poliuria=>skip (76->76) | polidipsia=>skip (76->76)

### C09 - Piometra
- Fonte: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=false) | Posizione: 10 | ProbSum: 100
- Domande generiche rilevate: Vomito, diarrea, Poliuria/polidipsia
- Top candidati: Mucocele della cistifellea (23.3%) ; Aspergillosi, invasiva disseminata (13.6%) ; Linfoma: cani (11.6%) ; Iperosmolarità (11.0%) ; Tossicosi da aspirina (9.3%)
- Traccia domande: anoressia=>skip (124->124) | Vomito, diarrea=>skip (124->124) | febbre=>yes (124->46) | atassia=>skip (46->46) | convulsioni=>skip (46->46) | Poliuria/polidipsia=>skip (46->46) | diarrea=>skip (46->46) | dispnea=>skip (46->46)

### C10 - Pancreatite canina
- Fonte: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (10.1%) ; Malattia renale cronica (10.0%) ; Panleucopenia felina (10.0%) ; Mucocele della cistifellea (7.5%) ; Aborto spontaneo (interruzione precoce della gravidanza) - Cani (7.4%)
- Traccia domande: anoressia=>skip (211->211) | inappetenza=>yes (211->92) | Poliuria/polidipsia=>skip (92->92) | poliuria=>skip (92->92) | diarrea=>skip (92->92) | polidipsia=>skip (92->92) | febbre=>skip (92->92) | versamento=>skip (92->92)

### C11 - Sindrome da diarrea emorragica acuta
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/acute-hemorrhagic-diarrhea-syndrome-in-dogs
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Vomito, diarrea, Poliuria/polidipsia
- Top candidati: Appestare (16.3%) ; Gastroenterite, sindrome da diarrea emorragica acuta (15.9%) ; Malattia renale cronica (15.8%) ; Colibacillosi (15.7%) ; Infezioni da coronavirus canino (8.2%)
- Traccia domande: Vomito, diarrea=>skip (95->95) | anoressia=>skip (95->95) | Poliuria/polidipsia=>skip (95->95) | febbre=>skip (95->95) | letargia=>yes (95->50) | poliuria=>skip (50->50) | polidipsia=>skip (50->50) | convulsioni=>skip (50->50)

### C12 - Malattia renale cronica
- Fonte: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia, poliuria e polidipsia
- Top candidati: Ipertensione arteriosa sistemica (7.6%) ; Feocromocitoma (7.5%) ; Amiloidosi (7.5%) ; Epatopatia associata al rame (7.3%) ; Epatite, suppurativa e ascesso epatico (6.3%)
- Traccia domande: Poliuria/polidipsia=>skip (69->69) | anoressia=>skip (69->69) | poliuria=>yes (69->39) | poliuria e polidipsia=>skip (39->39) | ittero=>skip (39->39) | epatomegalia=>skip (39->39) | diarrea=>skip (39->39) | versamento=>skip (39->39)

### C13 - Glomerulonefrite
- Fonte: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/glomerular-disease-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia, poliuria e polidipsia
- Top candidati: Glomerulonefrite (50.9%) ; Amiloidosi (24.5%) ; Feocromocitoma (17.6%) ; Ipertensione arteriosa sistemica (2.9%) ; Ansimare e Tachipnea (2.4%)
- Traccia domande: anoressia=>skip (60->60) | Poliuria/polidipsia=>skip (60->60) | poliuria=>yes (60->18) | poliuria e polidipsia=>skip (18->18) | disidratazione=>skip (18->18) | epatomegalia=>skip (18->18) | diarrea=>skip (18->18) | edema=>yes (18->6)

### C15 - Pielonefrite batterica
- Fonte: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/pyelonephritis-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Mucocele della cistifellea (23.7%) ; Aspergillosi, invasiva disseminata (12.0%) ; Linfoma: cani (11.8%) ; Epatite, suppurativa e ascesso epatico (9.9%) ; Infestazione da trematodi epatici (8.5%)
- Traccia domande: anoressia=>skip (115->115) | inappetenza=>skip (115->115) | letargia=>yes (115->58) | convulsioni=>skip (58->58) | atassia=>skip (58->58) | Poliuria/polidipsia=>skip (58->58) | diarrea=>skip (58->58) | dispnea=>skip (58->58)

### C16 - Filariosi cardiopolmonare
- Fonte: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Intolleranza all'esercizio, Tosse, dispnea, dispnea respirazione
- Top candidati: Ipertensione polmonare (12.0%) ; Versamento pleurico (11.9%) ; Polmonite eosinofila (10.5%) ; Carcinoma a cellule squamose, polmone (10.0%) ; Chemodectoma (9.9%)
- Traccia domande: Intolleranza all'esercizio=>skip (68->68) | anoressia=>skip (68->68) | Tosse, dispnea=>skip (68->68) | dispnea=>yes (68->42) | dispnea respirazione=>skip (42->42) | sincope=>skip (42->42) | inappetenza=>skip (42->42) | febbre=>skip (42->42)

### C17 - Malattia mixomatosa valvola mitrale
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- Stato: KO
- Flusso: KO | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Domande generiche rilevate: Intolleranza all'esercizio, Tosse, dispnea, dispnea respirazione
- Top candidati: Carcinoma a cellule squamose, polmone (8.7%) ; Chemodectoma (8.5%) ; Pneumocistosi (7.2%) ; Ipertensione polmonare (7.1%) ; Ipossiemia (7.0%)
- Traccia domande: Intolleranza all'esercizio=>skip (68->68) | anoressia=>skip (68->68) | Tosse, dispnea=>skip (68->68) | dispnea=>yes (68->42) | dispnea respirazione=>skip (42->42) | sincope=>skip (42->42) | inappetenza=>skip (42->42) | febbre=>skip (42->42)

### C19 - Cardiomiopatia ipertrofica gatto
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/hypertrophic-cardiomyopathy-in-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Intolleranza all'esercizio, dispnea respirazione, Tosse, dispnea
- Top candidati: Cardiomiopatia, ventricolo destro aritmogeno - Gatti (9.7%) ; Chemodectoma (9.7%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (8.6%) ; Emangiosarcoma, Milza e Fegato (8.4%) ; Versamento pleurico (8.4%)
- Traccia domande: Intolleranza all'esercizio=>skip (74->74) | anoressia=>skip (74->74) | tosse=>skip (74->74) | dispnea=>yes (74->31) | dispnea respirazione=>skip (31->31) | Tosse, dispnea=>skip (31->31) | salivazione=>skip (31->31) | sincope=>skip (31->31)

### C20 - Asma felino
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Intolleranza all'esercizio, Tosse, dispnea, dispnea respirazione
- Top candidati: Lesioni al cavo elettrico (5.5%) ; Polmonite, funghi (5.5%) ; Pneumocistosi (4.6%) ; Ipertensione polmonare (4.6%) ; Tossicosi da oli essenziali (4.6%)
- Traccia domande: Intolleranza all'esercizio=>skip (65->65) | anoressia=>skip (65->65) | Tosse, dispnea=>skip (65->65) | dispnea=>yes (65->40) | dispnea respirazione=>skip (40->40) | sincope=>skip (40->40) | febbre=>skip (40->40) | inappetenza=>skip (40->40)

### C21 - Cimurro canino
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/distemper-in-dogs
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Infezioni da coronavirus canino (30.5%) ; Criptococcosi (29.5%) ; Tossicosi da idrocarburi del petrolio (24.6%) ; Aspergillosi, invasiva disseminata (7.8%) ; Linfoma: cani (7.7%)
- Traccia domande: anoressia=>skip (115->115) | inappetenza=>skip (115->115) | letargia=>skip (115->115) | vomito=>yes (115->47) | Poliuria/polidipsia=>skip (47->47) | convulsioni=>yes (47->21) | ptialismo=>skip (21->21) | saliva=>skip (21->21)

### C22 - Ehrlichiosi/Anaplasmosi
- Fonte: https://www.merckvetmanual.com/infectious-diseases/rickettsiae/ehrlichiosis-and-anaplasmosis-in-dogs-and-cats
- Stato: KO
- Flusso: KO | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Domande generiche rilevate: Poliuria/polidipsia
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (30.4%) ; Ehrlichiosi e anaplasmosi (22.5%) ; Anemia immunomediata (15.8%) ; Febbre maculosa delle Montagne Rocciose (15.7%) ; Leptospirosi (15.6%)
- Traccia domande: anoressia=>skip (115->115) | inappetenza=>yes (115->55) | Poliuria/polidipsia=>skip (55->55) | diarrea=>skip (55->55) | convulsioni=>skip (55->55) | disidratazione=>skip (55->55) | atassia=>skip (55->55) | vomito=>skip (55->55)

### C30 - Anomalia portosistemica congenita
- Fonte: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
- Stato: KO
- Flusso: KO | Match: OK (top1=true) | Posizione: 1 | ProbSum: 100
- Domande generiche rilevate: Vomito, diarrea, Poliuria/polidipsia
- Top candidati: Malattia renale cronica (15.1%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (12.9%) ; Tossicosi da piombo (12.6%) ; Sindrome ipereosinofila (HES) (9.0%) ; Infezioni da coronavirus canino (7.8%)
- Traccia domande: anoressia=>skip (141->141) | febbre=>skip (141->141) | diarrea=>yes (141->49) | Vomito, diarrea=>skip (49->49) | Poliuria/polidipsia=>skip (49->49) | poliuria=>skip (49->49) | polidipsia=>skip (49->49) | convulsioni=>yes (49->17)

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
