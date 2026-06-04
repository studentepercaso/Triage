# REPORT TEST TRIAGE (30 CASI REALI ONLINE)

- Data: 2026-06-04T18:07:33.961Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi: `triage_cases_30_reali_online.json`
- Esito globale: **30/30 OK** | Parziali: 0 | KO: 0
- Flusso triage valido: **30/30**
- Match patologia attesa (top-10): **30/30**
- Match patologia attesa (top-5): **30/30**
- Match patologia attesa (top-1): **24/30**
- Normalizzazione probabilita (somma=100): **30/30**
- Riduzione media candidati: **85%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| C01 | Parvovirus canino | 202 | 42 | 79% | anoressia | Farmaco: Parvovirus Canino, Ceppo Cpv 39, Vivo (7.3%) | 1 | si | no | OK |
| C02 | Panleucopenia felina | 261 | 55 | 79% | anoressia | Infezioni da coronavirus canino (5.2%) | 1 | si | no | OK |
| C03 | Leptospirosi canina | 222 | 11 | 95% | anoressia | Amiloidosi (9.1%) | 2 | no | no | OK |
| C04 | Diabete mellito cane | 76 | 4 | 95% | anoressia | Epatopatia vacuolare di tipo glicogeno (31.4%) | 1 | si | no | OK |
| C05 | Diabete mellito gatto | 79 | 4 | 95% | poliuria e polidipsia | Glomerulonefrite (28.5%) | 1 | si | no | OK |
| C06 | Ipertiroidismo felino | 129 | 4 | 97% | Poliuria e polidipsia | Ipertiroidismo (80.0%) | 1 | si | no | OK |
| C07 | Iperadrenocorticismo (Cushing) | 87 | 9 | 90% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (40.4%) | 1 | si | no | OK |
| C08 | Ipoadrenocorticismo (Addison) | 281 | 33 | 88% | anoressia | Aborto spontaneo (interruzione precoce della gravidanza) - Cani (4.5%) | 2 | no | no | OK |
| C09 | Piometra | 181 | 29 | 84% | anoressia | Aspergillosi, invasiva disseminata (8.5%) | 5 | no | no | OK |
| C10 | Pancreatite canina | 281 | 36 | 87% | anoressia | Aborto spontaneo (interruzione precoce della gravidanza) - Cani (5.2%) | 1 | si | no | OK |
| C11 | Sindrome da diarrea emorragica acuta | 139 | 24 | 83% | anoressia | Appestare (6.5%) | 1 | si | no | OK |
| C12 | Malattia renale cronica | 84 | 33 | 61% | poliuria e polidipsia | Amiloidosi (6.2%) | 1 | si | no | OK |
| C13 | Glomerulonefrite | 66 | 6 | 91% | poliuria e polidipsia | Glomerulonefrite (34.2%) | 1 | si | no | OK |
| C14 | Ostruzione urinaria | 58 | 10 | 83% | Poliuria e polidipsia | Pielonefrite (57.4%) | 1 | si | no | OK |
| C15 | Pielonefrite batterica | 162 | 15 | 91% | anoressia | Aspergillosi, invasiva disseminata (10.2%) | 1 | si | no | OK |
| C16 | Filariosi cardiopolmonare | 98 | 21 | 79% | anoressia | Polmonite eosinofila (13.9%) | 1 | si | no | OK |
| C17 | Malattia mixomatosa valvola mitrale | 98 | 43 | 56% | anoressia | Carcinoma a cellule squamose, polmone (7.4%) | 2 | no | no | OK |
| C18 | Cardiomiopatia dilatativa cane | 145 | 9 | 94% | Poliuria e polidipsia | Malattia di Chagas (tripanosomiasi americana) (44.2%) | 1 | si | no | OK |
| C19 | Cardiomiopatia ipertrofica gatto | 118 | 13 | 89% | anoressia | Malattia di Chagas (tripanosomiasi americana) (11.4%) | 1 | si | no | OK |
| C20 | Asma felino | 92 | 41 | 55% | anoressia | Lesioni al cavo elettrico (4.6%) | 1 | si | no | OK |
| C21 | Cimurro canino | 162 | 7 | 96% | anoressia | Infezioni da coronavirus canino (23.5%) | 1 | si | no | OK |
| C22 | Ehrlichiosi/Anaplasmosi | 162 | 7 | 96% | anoressia | Anemia immunomediata (16.1%) | 2 | no | no | OK |
| C23 | Borreliosi di Lyme | 52 | 12 | 77% | anoressia | Artrite, settico (16.5%) | 1 | si | no | OK |
| C24 | Anemia immunomediata | 199 | 25 | 87% | anoressia | Ittero (10.0%) | 1 | si | no | OK |
| C25 | Ipotiroidismo canino | 199 | 8 | 96% | anoressia | Linfoma: cani (25.3%) | 1 | si | no | OK |
| C26 | Dermatite atopica canina | 35 | 7 | 80% | alopecia | Reazioni alimentari, dermatologiche (58.7%) | 1 | si | no | OK |
| C27 | Otite esterna/media | 35 | 8 | 77% | alopecia | Carcinoma a cellule squamose, orecchio (38.9%) | 1 | si | no | OK |
| C28 | Malattia del legamento crociato craniale | 52 | 11 | 79% | anoressia | Malattia Del Legamento Crociato, Craniale (11.2%) | 1 | si | no | OK |
| C29 | Malattia del disco intervertebrale | 274 | 27 | 90% | anoressia | Aspergillosi, invasiva disseminata (7.2%) | 1 | si | no | OK |
| C30 | Anomalia portosistemica congenita | 199 | 14 | 93% | anoressia | Infezioni da coronavirus canino (9.1%) | 2 | no | no | OK |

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
