# REPORT TEST TRIAGE (30 CASI REALI ONLINE)

- Data: 2026-07-31T15:02:19.754Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi: `triage_cases_30_reali_online.json`
- Esito globale: **4/30 OK** | Parziali: 0 | KO: 26
- Flusso triage valido: **30/30**
- Match patologia attesa (top-10): **20/30**
- Match patologia attesa (top-5): **19/30**
- Match patologia attesa (top-1): **4/30**
- Normalizzazione probabilita (somma=100): **30/30**
- Riduzione media candidati: **77%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| C01 | Parvovirus canino | 171 | 22 | 87% | poliuria e polidipsia | Pancreatite—Cani (65.5%) | 2 | no | no | KO |
| C02 | Panleucopenia felina | 156 | 32 | 79% | poliuria e polidipsia | Pancreatite—Gatti (9.0%) | - | no | no | KO |
| C03 | Leptospirosi canina | 190 | 15 | 92% | poliuria e polidipsia | Epatite granulomatosa (13.7%) | 5 | no | no | KO |
| C04 | Diabete mellito cane | 59 | 4 | 93% | poliuria e polidipsia | Adenocarcinoma della tiroide: cani (69.2%) | 3 | no | no | KO |
| C05 | Diabete mellito gatto | 61 | 24 | 61% | poliuria e polidipsia | Glomerulonefrite (26.6%) | - | no | no | KO |
| C06 | Ipertiroidismo felino | 83 | 23 | 72% | Poliuria e polidipsia | Ipertiroidismo (66.2%) | 1 | si | no | OK |
| C07 | Iperadrenocorticismo (Cushing) | 64 | 4 | 94% | poliuria e polidipsia | Iperadrenocorticismo (sindrome di Cushing) – Cani (72.6%) | 1 | si | no | OK |
| C08 | Ipoadrenocorticismo (Addison) | 190 | 10 | 95% | poliuria e polidipsia | Colibacillosi (18.0%) | 5 | no | no | KO |
| C09 | Piometra | 111 | 8 | 93% | poliuria e polidipsia | Aspergillosi, invasiva disseminata (19.2%) | 4 | no | no | KO |
| C10 | Pancreatite canina | 190 | 10 | 95% | poliuria e polidipsia | Gastroenterite, sindrome da diarrea emorragica acuta (15.3%) | 4 | no | no | KO |
| C11 | Sindrome da diarrea emorragica acuta | 19 | 6 | 68% | Vomito e/o diarrea | Nefrotossicità indotta da farmaci (42.7%) | 4 | no | no | KO |
| C12 | Malattia renale cronica | 62 | 26 | 58% | poliuria e polidipsia | Ipertensione arteriosa sistemica (12.0%) | 2 | no | no | KO |
| C13 | Glomerulonefrite | 18 | 3 | 83% | Poliuria e polidipsia | Glomerulonefrite (96.6%) | 1 | si | no | OK |
| C14 | Ostruzione urinaria | 18 | 7 | 61% | stranguria | Pielonefrite (65.7%) | 2 | no | no | KO |
| C15 | Pielonefrite batterica | 91 | 39 | 57% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (36.2%) | - | no | no | KO |
| C16 | Filariosi cardiopolmonare | 68 | 10 | 85% | tachipnea | Tossicosi rodenticida: anticoagulanti (14.1%) | - | no | no | KO |
| C17 | Malattia mixomatosa valvola mitrale | 65 | 28 | 57% | tachipnea | Ipossiemia (19.0%) | 2 | no | no | KO |
| C18 | Cardiomiopatia dilatativa cane | 108 | 4 | 96% | letargia | Malattia di Chagas (tripanosomiasi americana) (99.8%) | 2 | no | no | KO |
| C19 | Cardiomiopatia ipertrofica gatto | 60 | 19 | 68% | Tachipnea o dispnea | Malattia di Chagas (tripanosomiasi americana) (37.6%) | 5 | no | no | KO |
| C20 | Asma felino | 63 | 27 | 57% | tachipnea | Lesioni al cavo elettrico (6.0%) | - | no | no | KO |
| C21 | Cimurro canino | 86 | 7 | 92% | anoressia | Tossicosi da idrocarburi del petrolio (22.0%) | 3 | no | no | KO |
| C22 | Ehrlichiosi/Anaplasmosi | 91 | 19 | 79% | anoressia | Pancreatite—Cani (14.5%) | 6 | no | no | KO |
| C23 | Borreliosi di Lyme | 45 | 4 | 91% | zoppia dolore | Ehrlichiosi e anaplasmosi (36.6%) | - | no | no | KO |
| C24 | Anemia immunomediata | 128 | 3 | 98% | poliuria e polidipsia | Ittero (82.1%) | - | no | no | KO |
| C25 | Ipotiroidismo canino | 128 | 51 | 60% | poliuria e polidipsia | Malattia di Chagas (tripanosomiasi americana) (19.1%) | - | no | no | KO |
| C26 | Dermatite atopica canina | 31 | 3 | 90% | alopecia | Reazioni alimentari, dermatologiche (73.9%) | 3 | no | no | KO |
| C27 | Otite esterna/media | 31 | 8 | 74% | alopecia | Otite esterna e media (46.3%) | 1 | si | no | OK |
| C28 | Malattia del legamento crociato craniale | 45 | 45 | 0% | zoppia dolore | Sarcoma dei tessuti molli (39.9%) | 2 | no | no | KO |
| C29 | Malattia del disco intervertebrale | 156 | 28 | 82% | zoppia | Spondilomielopatia cervicale (sindrome di Wobbler) (24.9%) | - | no | no | KO |
| C30 | Anomalia portosistemica congenita | 110 | 15 | 86% | poliuria e polidipsia | Infezioni da coronavirus canino (13.1%) | - | no | no | KO |

## Casi non OK

### C01 - Parvovirus canino
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Pancreatite—Cani (65.5%) ; Parvovirus canino (parvovirosi) (6.6%) ; Leptospirosi (5.1%) ; Linfoma: cani (4.9%) ; Gastroenterite, sindrome da diarrea emorragica acuta (4.7%)
- Traccia domande: poliuria e polidipsia=>skip (171->171) | diarrea=>yes (171->171) | anoressia=>yes (171->171) | disidratazione=>skip (171->171) | febbre=>yes (171->171) | emorragia=>yes (171->171) | ittero=>skip (171->171) | dolore emorragia=>yes (171->171)

### C02 - Panleucopenia felina
- Fonte: https://www.merckvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Pancreatite—Gatti (9.0%) ; Sindrome ipereosinofila (HES) (9.0%) ; Appestare (8.9%) ; Epatite, suppurativa e ascesso epatico (8.3%) ; Leptospirosi (8.3%)
- Traccia domande: poliuria e polidipsia=>skip (156->156) | diarrea=>yes (156->156) | anoressia=>yes (156->156) | melena=>skip (156->156) | polidipsia=>skip (156->156) | disidratazione=>skip (156->156) | letargia=>yes (156->156) | poliuria=>skip (156->156)

### C03 - Leptospirosi canina
- Fonte: https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 5 | ProbSum: 100
- Top candidati: Epatite granulomatosa (13.7%) ; Infestazione da trematodi epatici (13.7%) ; Mucocele della cistifellea (13.7%) ; Sindrome epatocutanea (13.7%) ; Leptospirosi (12.9%)
- Traccia domande: poliuria e polidipsia=>yes (190->190) | polidipsia=>yes (190->190) | coma=>skip (190->190) | ittero=>yes (190->190) | epatomegalia=>skip (190->190) | inappetenza=>skip (190->190) | ascite=>skip (190->190) | melena=>skip (190->190)

### C04 - Diabete mellito cane
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Adenocarcinoma della tiroide: cani (69.2%) ; Insulinoma (12.4%) ; Diabete mellito senza complicazioni: cani (9.2%) ; Polifagia (9.2%)
- Traccia domande: poliuria e polidipsia=>yes (59->59) | diarrea=>skip (59->59) | anoressia=>skip (59->59) | polifagia=>yes (59->59) | epatomegalia=>skip (59->59) | letargia=>yes (59->59) | debolezza muscolare=>skip (59->59) | distensione=>skip (59->59)

### C05 - Diabete mellito gatto
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Glomerulonefrite (26.6%) ; Leucemia Linfocitica Cronica (15.9%) ; Insufficienza pancreatica esocrina (13.3%) ; Infestazione da trematodi epatici (4.7%) ; Aspergillosi, invasiva disseminata (4.4%)
- Traccia domande: poliuria e polidipsia=>yes (61->61) | diarrea=>skip (61->61) | disidratazione=>skip (61->61) | anoressia=>skip (61->61) | letargia=>yes (61->61) | ittero=>skip (61->61) | debolezza=>skip (61->61) | tachipnea=>skip (61->61)

### C08 - Ipoadrenocorticismo (Addison)
- Fonte: https://www.msdvetmanual.com.au/endocrine-system/the-adrenal-glands/addison-disease-hypoadrenocorticism-in-animals
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 5 | ProbSum: 100
- Top candidati: Colibacillosi (18.0%) ; Gastroenterite, sindrome da diarrea emorragica acuta (16.5%) ; Malattia renale cronica (14.7%) ; Ipokaliemia (13.0%) ; Ipoadrenocorticismo (morbo di Addison) (12.9%)
- Traccia domande: poliuria e polidipsia=>skip (190->190) | diarrea=>yes (190->190) | anoressia=>skip (190->190) | letargia=>yes (190->190) | polidipsia=>skip (190->190) | poliuria=>skip (190->190) | disidratazione=>yes (190->190) | ulcere orali=>skip (190->190)

### C09 - Piometra
- Fonte: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Aspergillosi, invasiva disseminata (19.2%) ; Infestazione da trematodi epatici (17.6%) ; Mucocele della cistifellea (17.6%) ; Piometra (17.6%) ; Leptospirosi (13.6%)
- Traccia domande: poliuria e polidipsia=>yes (111->111) | poliuria=>yes (111->111) | ittero=>skip (111->111) | debolezza muscolare=>skip (111->111) | debolezza=>skip (111->111) | epatomegalia=>skip (111->111) | distensione=>skip (111->111) | disidratazione=>skip (111->111)

### C10 - Pancreatite canina
- Fonte: https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatitis-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Gastroenterite, sindrome da diarrea emorragica acuta (15.3%) ; Panleucopenia felina (15.0%) ; Malattia renale cronica (13.9%) ; Pancreatite—Cani (12.2%) ; Epatite, suppurativa e ascesso epatico (11.4%)
- Traccia domande: poliuria e polidipsia=>skip (190->190) | diarrea=>skip (190->190) | anoressia=>yes (190->190) | polidipsia=>skip (190->190) | poliuria=>skip (190->190) | letargia=>yes (190->190) | disidratazione=>yes (190->190) | febbre=>skip (190->190)

### C11 - Sindrome da diarrea emorragica acuta
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/acute-hemorrhagic-diarrhea-syndrome-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 4 | ProbSum: 100
- Top candidati: Nefrotossicità indotta da farmaci (42.7%) ; Parvovirus canino (parvovirosi) (31.6%) ; Pancreatite—Cani (10.4%) ; Gastroenterite, sindrome da diarrea emorragica acuta (7.3%) ; Infezioni da coronavirus canino (7.0%)
- Traccia domande: Vomito e/o diarrea=>yes (19->19) | Poliuria e polidipsia=>skip (19->19) | ittero=>skip (19->19) | inappetenza=>skip (19->19) | debolezza ittero=>skip (19->19) | ascite=>skip (19->19) | polidipsia=>skip (19->19) | poliuria=>skip (19->19)

### C12 - Malattia renale cronica
- Fonte: https://www.merckvetmanual.com/urinary-system/renal-dysfunction-in-small-animals/renal-dysfunction-in-small-animals
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Ipertensione arteriosa sistemica (12.0%) ; Anemia da malattia renale cronica (9.4%) ; Iperglicemia (9.4%) ; Sindrome epatocutanea (9.4%) ; Amiloidosi (9.0%)
- Traccia domande: poliuria e polidipsia=>yes (62->62) | polifagia=>skip (62->62) | diarrea=>skip (62->62) | anoressia=>yes (62->62) | ittero=>skip (62->62) | coma=>skip (62->62) | debolezza=>skip (62->62) | disidratazione=>skip (62->62)

### C14 - Ostruzione urinaria
- Fonte: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/obstructive-uropathy-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Pielonefrite (65.7%) ; Parassiti delle vie urinarie (11.7%) ; Nefrolitiasi (8.0%) ; Urolitiasi, pseudo (sangue essiccato, materiale ossificato) (8.0%) ; Anomalia vascolare portosistemica, congenita (5.7%)
- Traccia domande: stranguria=>skip (18->18) | incontinenza=>skip (18->18) | pollachiuria=>yes (18->18) | vomito=>yes (18->18) | poliuria=>skip (18->18) | polidipsia=>skip (18->18) | anoressia=>skip (18->18) | debolezza=>skip (18->18)

### C15 - Pielonefrite batterica
- Fonte: https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/pyelonephritis-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Aspergillosi, invasiva disseminata (36.2%) ; Leptospirosi (29.6%) ; Amiloidosi (20.3%) ; Epatite, suppurativa e ascesso epatico (6.7%) ; Gastroenterite, sindrome da diarrea emorragica acuta (1.0%)
- Traccia domande: Poliuria e polidipsia=>yes (91->91) | polidipsia=>skip (91->91) | poliuria=>yes (91->91) | inappetenza=>skip (91->91) | ittero=>skip (91->91) | distensione=>skip (91->91) | melena=>skip (91->91) | disidratazione=>skip (91->91)

### C16 - Filariosi cardiopolmonare
- Fonte: https://www.merckvetmanual.com/circulatory-system/parasitic-diseases-of-the-circulatory-system/heartworm-disease-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Tossicosi rodenticida: anticoagulanti (14.1%) ; Ipertensione polmonare (14.0%) ; Versamento pleurico (14.0%) ; Febbre maculosa delle Montagne Rocciose (11.8%) ; Polmonite eosinofila (11.6%)
- Traccia domande: tachipnea=>skip (68->68) | sincope=>skip (68->68) | dispnea=>yes (68->68) | tachipnea o dispnea=>yes (68->68) | epatomegalia=>skip (68->68) | distensione=>skip (68->68) | ascite=>skip (68->68) | letargia=>yes (68->68)

### C17 - Malattia mixomatosa valvola mitrale
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/chronic-valvular-heart-disease-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Ipossiemia (19.0%) ; Stenosi valvolare atrioventricolare (17.2%) ; Stenosi aortica (14.9%) ; Carcinoma a cellule squamose, polmone (5.2%) ; Chemodectoma (5.0%)
- Traccia domande: tachipnea=>yes (65->65) | tachipnea o dispnea=>yes (65->65) | sincope=>skip (65->65) | epatomegalia=>skip (65->65) | distensione=>skip (65->65) | ascite=>skip (65->65) | edema=>skip (65->65) | debolezza letargia=>skip (65->65)

### C18 - Cardiomiopatia dilatativa cane
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/dilated-cardiomyopathy-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Malattia di Chagas (tripanosomiasi americana) (99.8%) ; Cardiomiopatia Dilatativa: Cani (0.1%) ; Tachicardia sinusale (0.0%) ; Cianosi (0.0%)
- Traccia domande: letargia=>yes (108->108) | letargia debolezza=>yes (108->108) | debolezza anoressia=>yes (108->108) | debolezza atassia=>yes (108->108) | epatomegalia=>skip (108->108) | distensione=>skip (108->108) | sincope=>yes (108->108) | ascite=>skip (108->108)

### C19 - Cardiomiopatia ipertrofica gatto
- Fonte: https://www.merckvetmanual.com/circulatory-system/heart-disease-in-small-animals/hypertrophic-cardiomyopathy-in-cats
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 5 | ProbSum: 100
- Top candidati: Malattia di Chagas (tripanosomiasi americana) (37.6%) ; Feocromocitoma (21.6%) ; Linfoma: gatti (7.0%) ; Leptospirosi (6.9%) ; Cardiomiopatia, ventricolo destro aritmogeno - Gatti (6.4%)
- Traccia domande: Tachipnea o dispnea=>yes (60->60) | sincope=>skip (60->60) | tosse=>skip (60->60) | distensione=>skip (60->60) | ascite=>skip (60->60) | dispnea=>yes (60->60) | epatomegalia=>skip (60->60) | edema=>skip (60->60)

### C20 - Asma felino
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-asthma
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Lesioni al cavo elettrico (6.0%) ; Polmonite, funghi (5.8%) ; Emangiosarcoma, Milza e Fegato (5.5%) ; Malattia di Chagas (tripanosomiasi americana) (5.1%) ; Tossicosi rodenticida: anticoagulanti (5.1%)
- Traccia domande: tachipnea=>yes (63->63) | sincope=>skip (63->63) | letargia=>skip (63->63) | dispnea=>yes (63->63) | inappetenza=>skip (63->63) | distensione=>skip (63->63) | febbre=>skip (63->63) | vomito=>skip (63->63)

### C21 - Cimurro canino
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/distemper-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Tossicosi da idrocarburi del petrolio (22.0%) ; Linfoma: cani (19.7%) ; Infezioni da coronavirus canino (18.7%) ; Criptococcosi (17.5%) ; Aspergillosi, invasiva disseminata (17.3%)
- Traccia domande: anoressia=>skip (86->86) | letargia=>skip (86->86) | diarrea=>yes (86->86) | Poliuria e polidipsia=>skip (86->86) | disidratazione=>skip (86->86) | emorragia=>skip (86->86) | inappetenza=>skip (86->86) | melena=>skip (86->86)

### C22 - Ehrlichiosi/Anaplasmosi
- Fonte: https://www.merckvetmanual.com/infectious-diseases/rickettsiae/ehrlichiosis-and-anaplasmosis-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 6 | ProbSum: 100
- Top candidati: Pancreatite—Cani (14.5%) ; Linfoma: cani (11.1%) ; Mastite (10.7%) ; Parvovirus canino (parvovirosi) (10.7%) ; Gastroenterite, sindrome da diarrea emorragica acuta (10.6%)
- Traccia domande: anoressia=>yes (91->91) | Poliuria e polidipsia=>skip (91->91) | disidratazione=>skip (91->91) | ittero=>skip (91->91) | diarrea=>skip (91->91) | scolo=>skip (91->91) | depressione=>skip (91->91) | dolore=>skip (91->91)

### C23 - Borreliosi di Lyme
- Fonte: https://www.merckvetmanual.com/infectious-diseases/spirochetes/lyme-disease-in-dogs
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Ehrlichiosi e anaplasmosi (36.6%) ; Aspergillosi, invasiva disseminata (34.7%) ; Artrite, settico (24.0%) ; Panosteite (4.7%)
- Traccia domande: zoppia dolore=>yes (45->45) | febbre=>yes (45->45) | inappetenza=>skip (45->45) | nodulo=>skip (45->45) | atassia=>skip (45->45) | tosse=>skip (45->45) | scolo=>skip (45->45) | convulsioni=>skip (45->45)

### C24 - Anemia immunomediata
- Fonte: https://www.merckvetmanual.com/blood-disorders-of-dogs-and-cats/anemia-in-dogs-and-cats/autoimmune-hemolytic-anemia-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Ittero (82.1%) ; Linfoma: cani (10.5%) ; Leptospirosi (7.4%)
- Traccia domande: poliuria e polidipsia=>skip (128->128) | polidipsia=>skip (128->128) | debolezza=>yes (128->128) | letargia debolezza=>yes (128->128) | debolezza anoressia=>yes (128->128) | epatomegalia=>skip (128->128) | sincope=>skip (128->128) | ascite=>skip (128->128)

### C25 - Ipotiroidismo canino
- Fonte: https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hypothyroidism-in-dogs
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Malattia di Chagas (tripanosomiasi americana) (19.1%) ; Anemia immunomediata (13.2%) ; Micosi cutanee profonde (9.7%) ; Epatopatia associata al rame (9.5%) ; Ittero (8.8%)
- Traccia domande: poliuria e polidipsia=>skip (128->128) | polidipsia=>skip (128->128) | debolezza=>yes (128->128) | letargia debolezza=>yes (128->128) | debolezza anoressia=>yes (128->128) | epatomegalia=>skip (128->128) | sincope=>skip (128->128) | ascite=>skip (128->128)

### C26 - Dermatite atopica canina
- Fonte: https://www.merckvetmanual.com/integumentary-system/skin-diseases-of-dogs-and-cats/canine-atopic-dermatitis
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 3 | ProbSum: 100
- Top candidati: Reazioni alimentari, dermatologiche (73.9%) ; Demodicosi (13.9%) ; Dermatite da Malassezia (12.2%)
- Traccia domande: alopecia=>skip (31->31) | croste=>skip (31->31) | congiuntivite=>skip (31->31) | pustole=>skip (31->31) | diarrea=>skip (31->31) | nodulo=>skip (31->31) | ulcere=>skip (31->31) | dispnea=>skip (31->31)

### C28 - Malattia del legamento crociato craniale
- Fonte: https://www.merckvetmanual.com/musculoskeletal-system/joint-disease-and-trauma-in-small-animals/cruciate-ligament-disease-in-dogs
- Stato: KO
- Flusso: OK | Match: OK (top1=false) | Posizione: 2 | ProbSum: 100
- Top candidati: Sarcoma dei tessuti molli (39.9%) ; Malattia Del Legamento Crociato, Craniale (9.5%) ; Tumori della guaina nervosa (9.0%) ; Panosteite (8.7%) ; Disturbi degli artigli e delle pieghe (4.1%)
- Traccia domande: zoppia dolore=>yes (45->45) | febbre=>skip (45->45) | nodulo=>skip (45->45) | convulsioni=>skip (45->45) | anoressia=>skip (45->45) | emorragia=>skip (45->45) | scolo=>skip (45->45) | tosse=>skip (45->45)

### C29 - Malattia del disco intervertebrale
- Fonte: https://www.merckvetmanual.com/musculoskeletal-system/bone-joint-and-muscle-disorders-in-small-animals/intervertebral-disk-disease-in-dogs-and-cats
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Spondilomielopatia cervicale (sindrome di Wobbler) (24.9%) ; Paralisi (23.4%) ; Toxoplasmosi (14.9%) ; Siringomielia e malformazione tipo Chiari (4.7%) ; Aspergillosi, invasiva disseminata (4.3%)
- Traccia domande: zoppia=>skip (156->156) | vomito=>skip (156->156) | febbre=>skip (156->156) | diarrea=>skip (156->156) | anoressia=>skip (156->156) | letargia=>skip (156->156) | debolezza=>yes (156->156) | debolezza arti=>yes (156->156)

### C30 - Anomalia portosistemica congenita
- Fonte: https://www.merckvetmanual.com/digestive-system/liver-and-gallbladder-diseases-in-small-animals/portosystemic-shunts-and-hepatic-vascular-anomalies-in-small-animals
- Stato: KO
- Flusso: OK | Match: KO (top1=false) | Posizione: - | ProbSum: 100
- Top candidati: Infezioni da coronavirus canino (13.1%) ; Malattia renale cronica (12.3%) ; Sindrome ipereosinofila (HES) (10.9%) ; Tossicosi da piombo (10.9%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (10.1%)
- Traccia domande: poliuria e polidipsia=>skip (110->110) | debolezza=>skip (110->110) | anoressia=>yes (110->110) | polidipsia=>skip (110->110) | poliuria=>skip (110->110) | febbre=>skip (110->110) | disidratazione=>skip (110->110) | atassia=>skip (110->110)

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
