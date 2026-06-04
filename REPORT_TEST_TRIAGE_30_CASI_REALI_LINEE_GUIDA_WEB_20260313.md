# REPORT TEST TRIAGE (30 CASI REALI ONLINE)

- Data: 2026-03-13T18:40:05.922Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi: `triage_cases_30_reali_online.json`
- Esito globale: **30/30 OK** | Parziali: 0 | KO: 0
- Flusso triage valido: **30/30**
- Match patologia attesa (top-10): **30/30**
- Match patologia attesa (top-1): **22/30**
- Normalizzazione probabilita (somma=100): **30/30**
- Riduzione media candidati: **79%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| C01 | Parvovirus canino | 139 | 29 | 79% | poliuria e polidipsia | Appestare (14.6%) | 2 | no | no | OK |
| C02 | Panleucopenia felina | 193 | 70 | 64% | anoressia | Aspergillosi, invasiva disseminata (6.5%) | 1 | si | no | OK |
| C03 | Leptospirosi canina | 150 | 24 | 84% | poliuria e polidipsia | Linfoma: cani (12.9%) | 1 | si | no | OK |
| C04 | Diabete mellito cane | 62 | 12 | 81% | anoressia | Epatopatia vacuolare di tipo glicogeno (38.7%) | 1 | si | no | OK |
| C05 | Diabete mellito gatto | 62 | 4 | 94% | anoressia | Glomerulonefrite (35.5%) | 1 | si | no | OK |
| C06 | Ipertiroidismo felino | 110 | 13 | 88% | Poliuria e polidipsia | Ipertensione arteriosa sistemica (10.4%) | 1 | si | no | OK |
| C07 | Iperadrenocorticismo (Cushing) | 73 | 4 | 95% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (82.7%) | 1 | si | no | OK |
| C08 | Ipoadrenocorticismo (Addison) | 208 | 16 | 92% | anoressia | Colibacillosi (11.2%) | 1 | si | no | OK |
| C09 | Piometra | 123 | 10 | 92% | Vomito e/o diarrea | Aspergillosi, invasiva disseminata (20.0%) | 10 | no | no | OK |
| C10 | Pancreatite canina | 208 | 92 | 56% | anoressia | Mucocele della cistifellea (8.6%) | 1 | si | no | OK |
| C11 | Sindrome da diarrea emorragica acuta | 95 | 17 | 82% | Poliuria e polidipsia | Colibacillosi (17.0%) | 1 | si | no | OK |
| C12 | Malattia renale cronica | 69 | 39 | 43% | anoressia | Linfoma: cani (8.1%) | 1 | si | no | OK |
| C13 | Glomerulonefrite | 61 | 3 | 95% | poliuria e polidipsia | Glomerulonefrite (55.1%) | 1 | si | no | OK |
| C14 | Ostruzione urinaria | 46 | 4 | 91% | Poliuria e polidipsia | Pielonefrite (98.1%) | 1 | si | no | OK |
| C15 | Pielonefrite batterica | 115 | 14 | 88% | anoressia | Linfoma: cani (16.5%) | 2 | no | no | OK |
| C16 | Filariosi cardiopolmonare | 67 | 21 | 69% | anoressia | Ipertensione polmonare (13.1%) | 1 | si | no | OK |
| C17 | Malattia mixomatosa valvola mitrale | 67 | 42 | 37% | anoressia | Carcinoma a cellule squamose, polmone (8.5%) | 2 | no | no | OK |
| C18 | Cardiomiopatia dilatativa cane | 115 | 8 | 93% | Vomito e/o diarrea | Malattia di Chagas (tripanosomiasi americana) (53.4%) | 1 | si | no | OK |
| C19 | Cardiomiopatia ipertrofica gatto | 74 | 31 | 58% | Vomito e/o diarrea | Malattia di Chagas (tripanosomiasi americana) (10.7%) | 1 | si | no | OK |
| C20 | Asma felino | 64 | 40 | 38% | anoressia | Lesioni al cavo elettrico (5.5%) | 1 | si | no | OK |
| C21 | Cimurro canino | 115 | 7 | 94% | anoressia | Tossicosi da idrocarburi del petrolio (21.6%) | 2 | no | no | OK |
| C22 | Ehrlichiosi/Anaplasmosi | 115 | 5 | 96% | anoressia | Gastroenterite, sindrome da diarrea emorragica acuta (22.6%) | 2 | no | no | OK |
| C23 | Borreliosi di Lyme | 44 | 10 | 77% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (30.8%) | 3 | no | no | OK |
| C24 | Anemia immunomediata | 140 | 21 | 85% | poliuria e polidipsia | Linfoma: cani (13.4%) | 1 | si | no | OK |
| C25 | Ipotiroidismo canino | 140 | 6 | 96% | poliuria e polidipsia | Linfoma: cani (38.7%) | 1 | si | no | OK |
| C26 | Dermatite atopica canina | 32 | 6 | 81% | squame | Reazioni alimentari, dermatologiche (69.4%) | 1 | si | no | OK |
| C27 | Otite esterna/media | 32 | 7 | 78% | squame | Carcinoma a cellule squamose, orecchio (43.6%) | 1 | si | no | OK |
| C28 | Malattia del legamento crociato craniale | 44 | 10 | 77% | Poliuria e polidipsia | Malattia Del Legamento Crociato, Craniale (14.5%) | 1 | si | no | OK |
| C29 | Malattia del disco intervertebrale | 199 | 23 | 88% | anoressia | Spondilomielopatia cervicale (sindrome di Wobbler) (10.9%) | 1 | si | no | OK |
| C30 | Anomalia portosistemica congenita | 140 | 17 | 88% | poliuria e polidipsia | Linfoma: cani (10.2%) | 3 | no | no | OK |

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
