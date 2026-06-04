# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-03-13T18:40:22.511Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi benchmark: `benchmark_triage_cases_stabile_120_prob_prior_20260313.json`
- Casi valutati: **119**
- Top-1 accuracy: **50.4%**
- Top-3 accuracy: **82.4%**
- Riduzione media candidati: **83.0%**
- Riduzione mediana candidati: **90.0%**
- Domande medie per caso: **7.03**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 86 | 10 | 88.4% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 16.7% | si | si | 8 | 8 |
| S002 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 86 | 23 | 73.3% | Colibacillosi | 7.5% | no | si | 8 | 8 |
| S003 | Acari dell'orecchio | 27 | 14 | 48.1% | Pododermite | 10.5% | no | si | 8 | 8 |
| S004 | Acidosi Metabolica | 103 | 17 | 83.5% | Toxoplasmosi | 7.1% | no | no | 8 | 8 |
| S005 | Acne: gatti | 10 | 7 | 30.0% | Piodermite | 19.4% | no | si | 3 | 3 |
| S006 | Addome acuto | 34 | 20 | 41.2% | Gastroenterite eosinofila | 9.2% | no | no | 8 | 8 |
| S007 | Adenite sebacea, granulomatosa | 9 | 2 | 77.8% | Adenite sebacea, granulomatosa | 60.4% | si | si | 4 | 4 |
| S008 | Adenocarcinoma della tiroide: cani | 21 | 2 | 90.5% | Adenocarcinoma della tiroide: cani | 57.2% | si | si | 4 | 4 |
| S009 | Adenocarcinoma nasale | 20 | 1 | 95.0% | Adenocarcinoma nasale | 100.0% | si | si | 3 | 3 |
| S010 | Adenocarcinoma renale | 53 | 3 | 94.3% | Adenocarcinoma renale | 47.9% | si | si | 6 | 6 |
| S011 | Adenocarcinoma, Pancreas | 40 | 4 | 90.0% | Adenocarcinoma, Pancreas | 39.4% | si | si | 8 | 8 |
| S012 | Adenoma epatocellulare | 222 | 97 | 56.3% | Epatite cronica | 2.4% | no | no | 8 | 8 |
| S013 | Alopecia paraneoplastica felina | 35 | 14 | 60.0% | Alopecia paraneoplastica felina | 10.6% | si | si | 8 | 8 |
| S014 | Amiloidosi | 46 | 5 | 89.1% | Sindrome epatocutanea | 22.1% | no | si | 8 | 8 |
| S015 | Anafilassi | 31 | 1 | 96.8% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S016 | Anemia da malattia renale cronica | 151 | 20 | 86.8% | Febbre | 9.5% | no | no | 8 | 8 |
| S017 | Anemia immunomediata | 35 | 2 | 94.3% | Anemia immunomediata | 79.0% | si | si | 8 | 8 |
| S018 | Anemia, aplastica | 58 | 3 | 94.8% | Anemia, aplastica | 37.8% | si | si | 7 | 7 |
| S019 | Anemia, carenza di ferro | 19 | 3 | 84.2% | Anemia, carenza di ferro | 38.4% | si | si | 5 | 5 |
| S020 | Anemia, rigenerativa | 32 | 4 | 87.5% | Anemia, rigenerativa | 28.3% | si | si | 7 | 7 |
| S021 | Anfetamine e tossicosi da farmaci ADD/ADHD | 58 | 3 | 94.8% | Anfetamine e tossicosi da farmaci ADD/ADHD | 47.9% | si | si | 8 | 8 |
| S022 | Anomalia vascolare portosistemica, congenita | 58 | 2 | 96.6% | Pielonefrite | 52.6% | no | si | 6 | 6 |
| S023 | Anomalie oculari congenite | 61 | 3 | 95.1% | Clamidiosi: gatti | 46.9% | no | si | 8 | 8 |
| S024 | Ansia da viaggio in macchina: cani e gatti | 222 | 22 | 90.1% | Linfoma: cani | 9.8% | no | si | 8 | 8 |
| S025 | Ansimare e Tachipnea | 23 | 2 | 91.3% | Epatopatia vacuolare di tipo glicogeno | 51.5% | no | si | 4 | 4 |
| S026 | Appestare | 98 | 5 | 94.9% | Appestare | 36.5% | si | si | 8 | 8 |
| S027 | Arresto atriale | 36 | 6 | 83.3% | Bradicardia sinusale | 20.8% | no | si | 7 | 7 |
| S028 | Arresto sinusale e blocco senoatriale | 36 | 4 | 88.9% | Tachicardia sinusale | 34.8% | no | si | 8 | 8 |
| S029 | Artrite, settico | 48 | 2 | 95.8% | Aspergillosi, invasiva disseminata | 61.4% | no | si | 8 | 8 |
| S030 | Ascesso | 128 | 49 | 61.7% | Febbre | 3.6% | no | no | 8 | 8 |
| S031 | Ascite | 63 | 4 | 93.7% | Proteinuria | 28.6% | no | si | 8 | 8 |
| S032 | Aspergillosi, invasiva disseminata | 154 | 1 | 99.4% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 8 | 8 |
| S033 | Bartonellosi | 20 | 3 | 85.0% | Bartonellosi | 43.7% | si | si | 8 | 8 |
| S034 | Blastomicosi | 34 | 1 | 97.1% | Blastomicosi | 100.0% | si | si | 6 | 6 |
| S035 | Blefarite | 35 | 2 | 94.3% | Blefarite | 61.6% | si | si | 3 | 3 |
| S036 | Blocco atrioventricolare di primo grado | 148 | 63 | 57.4% | Diarrea, reattiva agli antibiotici | 2.5% | no | no | 8 | 8 |
| S037 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 40 | 2 | 95.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 57.9% | si | si | 5 | 5 |
| S038 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 40 | 2 | 95.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 59.6% | si | si | 6 | 6 |
| S039 | Botulismo | 58 | 16 | 72.4% | Rabbia | 9.8% | no | si | 8 | 8 |
| S040 | Bradicardia sinusale | 36 | 4 | 88.9% | Sindrome da iperviscosità | 33.9% | no | si | 8 | 8 |
| S041 | Bronchiectasie | 71 | 10 | 85.9% | Tachicardia sinusale | 12.7% | no | no | 8 | 8 |
| S042 | Bronchite cronica | 36 | 4 | 88.9% | Bronchite cronica | 32.5% | si | si | 6 | 6 |
| S043 | Brucellosi | 69 | 22 | 68.1% | Brucellosi | 7.9% | si | si | 8 | 8 |
| S044 | Campilobatteriosi | 148 | 28 | 81.1% | Linfoma: cani | 6.0% | no | no | 8 | 8 |
| S045 | Carcinoide e sindrome carcinoide | 37 | 9 | 75.7% | Epatopatia associata al rame | 18.2% | no | si | 8 | 8 |
| S046 | Carcinoma a cellule di transizione | 52 | 12 | 76.9% | Pielonefrite | 17.9% | no | si | 8 | 8 |
| S047 | Carcinoma a cellule squamose del piano nasale | 21 | 2 | 90.5% | Carcinoma a cellule squamose del piano nasale | 57.9% | si | si | 8 | 8 |
| S048 | Carcinoma a cellule squamose, lingua | 19 | 1 | 94.7% | Carcinoma a cellule squamose, lingua | 100.0% | si | si | 8 | 8 |
| S049 | Carcinoma a cellule squamose, orecchio | 20 | 1 | 95.0% | Carcinoma a cellule squamose, orecchio | 100.0% | si | si | 8 | 8 |
| S051 | Cardiomiopatia Dilatativa: Cani | 32 | 4 | 87.5% | Cardiomiopatia Dilatativa: Cani | 35.0% | si | si | 8 | 8 |
| S052 | Cardiomiopatia ipertrofica: cani | 33 | 9 | 72.7% | Blastomicosi | 16.2% | no | si | 7 | 7 |
| S053 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 63 | 6 | 90.5% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 19.8% | si | si | 8 | 8 |
| S054 | Carenza di cobalamina | 23 | 1 | 95.7% | Carenza di cobalamina | 100.0% | si | si | 8 | 8 |
| S055 | Carenza di fosfofruttochinasi | 75 | 3 | 96.0% | Carenza di fosfofruttochinasi | 41.9% | si | si | 8 | 8 |
| S056 | Chemodectoma | 101 | 6 | 94.1% | Chemodectoma | 24.6% | si | si | 8 | 8 |
| S057 | Cheratite ulcerosa | 144 | 7 | 95.1% | Cheratite ulcerosa | 23.9% | si | si | 8 | 8 |
| S058 | Cianosi | 40 | 3 | 92.5% | Cianosi | 34.3% | si | si | 7 | 7 |
| S059 | Cisti subaracnoidea (diverticolo aracnoideo) | 75 | 44 | 41.3% | Tumori al cervello | 2.8% | no | no | 8 | 8 |
| S060 | Citauxzoonosi | 31 | 1 | 96.8% | Citauxzoonosi | 100.0% | si | si | 8 | 8 |
| S061 | Clamidiosi: gatti | 21 | 3 | 85.7% | Micoplasmosi | 37.5% | no | si | 3 | 3 |
| S062 | Coagulopatia della malattia epatica | 12 | 2 | 83.3% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S063 | Coccidioidomicosi | 20 | 2 | 90.0% | Coccidioidomicosi | 64.7% | si | si | 8 | 8 |
| S064 | Coccidiosi | 148 | 63 | 57.4% | Gastroenterite eosinofila | 3.2% | no | no | 8 | 8 |
| S065 | Colibacillosi | 98 | 8 | 91.8% | Colibacillosi | 19.9% | si | si | 8 | 8 |
| S066 | Colite e proctite | 19 | 4 | 78.9% | Diarrea, reattiva agli antibiotici | 48.7% | no | si | 5 | 5 |
| S067 | Collasso tracheale | 35 | 1 | 97.1% | Collasso tracheale | 100.0% | si | si | 8 | 8 |
| S068 | Colle diisocianiche | 12 | 1 | 91.7% | Colle diisocianiche | 100.0% | si | si | 3 | 3 |
| S069 | Condrosarcoma, seni nasali e paranasali | 21 | 6 | 71.4% | Condrosarcoma, seni nasali e paranasali | 20.7% | si | si | 8 | 8 |
| S070 | Criptococcosi | 67 | 5 | 92.5% | Polmonite, funghi | 22.3% | no | si | 8 | 8 |
| S071 | Criptorchidismo | 38 | 3 | 92.1% | Criptorchidismo | 59.4% | si | si | 8 | 8 |
| S072 | Demodicosi | 12 | 5 | 58.3% | Piodermite | 30.4% | no | si | 3 | 3 |
| S073 | Dermatite atopica | 41 | 3 | 92.7% | Pododermite | 45.1% | no | si | 5 | 5 |
| S074 | Dermatite da Malassezia | 27 | 10 | 63.0% | Pododermite | 14.2% | no | si | 7 | 7 |
| S075 | Dermatite necrolitica superficiale | 41 | 5 | 87.8% | Pododermite | 27.6% | no | no | 4 | 4 |
| S076 | Dermatofitosi | 9 | 3 | 66.7% | Dermatofitosi | 51.1% | si | si | 4 | 4 |
| S077 | Dermatosi erosive o ulcerative | 27 | 2 | 92.6% | Dermatosi erosive o ulcerative | 68.0% | si | si | 6 | 6 |
| S078 | Dermatosi indotte dal sole | 41 | 12 | 70.7% | Pododermite | 11.5% | no | no | 8 | 8 |
| S079 | Dermatosi nasali: canine | 35 | 5 | 85.7% | Piodermite | 22.5% | no | no | 3 | 3 |
| S080 | Dermatosi, esfoliativa | 41 | 14 | 65.9% | Reazioni alimentari, dermatologiche | 9.5% | no | no | 8 | 8 |
| S081 | Diarrea dell'intestino crasso sensibile alle fibre | 17 | 1 | 94.1% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 8 | 8 |
| S082 | Diarrea infettiva felina | 35 | 2 | 94.3% | Diarrea infettiva felina | 58.3% | si | si | 8 | 8 |
| S083 | Diarrea, reattiva agli antibiotici | 17 | 7 | 58.8% | Diarrea, reattiva agli antibiotici | 32.7% | si | si | 8 | 8 |
| S084 | Dilatazione gastrica e sindrome del volvolo | 63 | 3 | 95.2% | Dilatazione gastrica e sindrome del volvolo | 36.3% | si | si | 8 | 8 |
| S085 | Disbiosi dell'intestino tenue | 148 | 115 | 22.3% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 1.6% | no | no | 8 | 8 |
| S086 | Dischezia ed ematochezia | 19 | 11 | 42.1% | Enterotossicosi da clostridi | 11.8% | no | si | 8 | 8 |
| S087 | Disfagia | 58 | 2 | 96.6% | Infezioni respiratorie feline (superiori). | 59.7% | no | si | 8 | 8 |
| S088 | Displasia del gomito | 55 | 2 | 96.4% | Displasia del gomito | 61.4% | si | si | 6 | 6 |
| S089 | Displasia della valvola atrioventricolare | 40 | 4 | 90.0% | Displasia della valvola atrioventricolare | 28.1% | si | si | 6 | 6 |
| S090 | Disturbi compulsivi: gatti | 51 | 7 | 86.3% | Disturbi compulsivi: gatti | 24.4% | si | si | 8 | 8 |
| S091 | Disturbi da immunodeficienza primaria | 151 | 68 | 55.0% | Febbre | 2.4% | no | no | 8 | 8 |
| S092 | Disturbi della motilità gastrica | 63 | 19 | 69.8% | Aspergillosi, invasiva disseminata | 8.6% | no | no | 8 | 8 |
| S093 | Disturbi delle ciglia (trichiasi/distichiasi/ciglia ectopiche) | 25 | 7 | 72.0% | Sindrome simile a Sjögren | 31.3% | no | no | 8 | 8 |
| S094 | Disturbi dello sviluppo sessuale | 74 | 40 | 45.9% | Glomerulonefrite | 2.9% | no | no | 8 | 8 |
| S095 | Disturbi mieloproliferativi | 20 | 1 | 95.0% | Disturbi mieloproliferativi | 100.0% | si | si | 8 | 8 |
| S096 | Disturbi ossei metabolici, nutrizionali ed endocrini | 23 | 1 | 95.7% | Disturbi ossei metabolici, nutrizionali ed endocrini | 100.0% | si | si | 3 | 3 |
| S097 | Diverticoli esofagei | 71 | 24 | 66.2% | Linfoma: cani | 6.8% | no | no | 8 | 8 |
| S098 | Ehrlichiosi e anaplasmosi | 21 | 3 | 85.7% | Micoplasmosi | 34.3% | no | si | 5 | 5 |
| S099 | Emangiosarcoma, Milza e Fegato | 57 | 1 | 98.2% | Emangiosarcoma, Milza e Fegato | 100.0% | si | si | 8 | 8 |
| S100 | Ematemesi | 34 | 10 | 70.6% | Ulcerazione/erosione gastroduodenale | 17.1% | no | no | 8 | 8 |
| S101 | Emoglobinuria e mioglobinuria | 46 | 11 | 76.1% | Diarrea infettiva felina | 12.4% | no | si | 8 | 8 |
| S102 | Emopoiesi ciclica | 148 | 7 | 95.3% | Infezione da virus dell’immunodeficienza felina (FIV). | 18.0% | no | si | 8 | 8 |
| S103 | Emotorace | 79 | 16 | 79.7% | Emangiosarcoma, Milza e Fegato | 8.7% | no | si | 8 | 8 |
| S104 | Encefalite | 61 | 2 | 96.7% | Encefalite | 54.4% | si | si | 8 | 8 |
| S105 | Enteropatia con perdita di proteine | 63 | 6 | 90.5% | Proteinuria | 19.3% | no | si | 8 | 8 |
| S106 | Enteropatia immunoproliferativa dei Basenji | 35 | 3 | 91.4% | Linfoma: cani | 39.4% | no | si | 8 | 8 |
| S107 | Enterotossicosi da clostridi | 19 | 2 | 89.5% | Linfoma: gatti | 50.2% | no | si | 5 | 5 |
| S108 | Epatite canina infettiva (virale). | 32 | 1 | 96.9% | Epatite canina infettiva (virale). | 100.0% | si | si | 8 | 8 |
| S109 | Epatite cronica | 41 | 17 | 58.5% | Epatopatia associata al rame | 12.5% | no | si | 8 | 8 |
| S110 | Epatite granulomatosa | 35 | 3 | 91.4% | Epatite, suppurativa e ascesso epatico | 33.6% | no | si | 8 | 8 |
| S111 | Epatite, suppurativa e ascesso epatico | 32 | 1 | 96.9% | Epatite, suppurativa e ascesso epatico | 100.0% | si | si | 6 | 6 |
| S112 | Epatopatia associata al rame | 37 | 5 | 86.5% | Epatopatia associata al rame | 26.0% | si | si | 8 | 8 |
| S113 | Epatopatia vacuolare di tipo glicogeno | 23 | 1 | 95.7% | Epatopatia vacuolare di tipo glicogeno | 100.0% | si | si | 3 | 3 |
| S114 | Epifora | 61 | 9 | 85.2% | Micoplasmosi | 21.1% | no | si | 8 | 8 |
| S115 | Epilessia genetica (idiopatica): cani | 21 | 1 | 95.2% | Epilessia genetica (idiopatica): cani | 100.0% | si | si | 6 | 6 |
| S116 | Eritrocitosi | 21 | 1 | 95.2% | Eritrocitosi | 100.0% | si | si | 8 | 8 |
| S117 | Ernia diaframmatica peritoneopericardica | 71 | 2 | 97.2% | Ernia diaframmatica peritoneopericardica | 55.0% | si | si | 8 | 8 |
| S118 | Ernia iatale | 222 | 13 | 94.1% | Piotorace | 11.4% | no | si | 8 | 8 |
| S119 | Eruzioni cutanee da farmaci | 41 | 9 | 78.0% | Pododermite | 21.2% | no | si | 8 | 8 |
| S120 | Fallimento ovulatorio | 38 | 2 | 94.7% | Linfoma: cani | 67.2% | no | si | 8 | 8 |

## Casi critici (Top-3 miss)

### S004 - Acidosi Metabolica
- Init: 103 | Final: 17 | Riduzione: 83.5%
- Top1: Toxoplasmosi (7.1%)
- Trace: poliuria e polidipsia=>skip (103->103, IG 0.65) | anoressia=>skip (103->103, IG 0.97) | salivazione=>skip (103->103, IG 0.66) | atassia=>skip (103->103, IG 1.00) | febbre=>skip (103->103, IG 0.97) | ptialismo=>skip (103->103, IG 0.62)

### S006 - Addome acuto
- Init: 34 | Final: 20 | Riduzione: 41.2%
- Top1: Gastroenterite eosinofila (9.2%)
- Trace: Poliuria e polidipsia=>skip (34->34, IG 0.90) | ematemesi=>skip (34->34, IG 0.74) | ematochezia=>skip (34->34, IG 0.79) | mucose=>skip (34->34, IG 0.99) | poliuria=>skip (34->34, IG 0.85) | polidipsia=>skip (34->34, IG 0.86)

### S012 - Adenoma epatocellulare
- Init: 222 | Final: 97 | Riduzione: 56.3%
- Top1: Epatite cronica (2.4%)
- Trace: anoressia=>yes (222->97, IG 1.00) | poliuria e polidipsia=>skip (97->97, IG 0.87) | ittero=>skip (97->97, IG 0.79) | melena=>skip (97->97, IG 0.77) | polidipsia=>skip (97->97, IG 0.86) | salivazione=>skip (97->97, IG 0.60)

### S016 - Anemia da malattia renale cronica
- Init: 151 | Final: 20 | Riduzione: 86.8%
- Top1: Febbre (9.5%)
- Trace: poliuria e polidipsia=>skip (151->151, IG 0.77) | anoressia=>skip (151->151, IG 0.94) | febbre=>skip (151->151, IG 0.97) | diarrea=>skip (151->151, IG 0.95) | convulsioni=>skip (151->151, IG 0.84) | atassia=>skip (151->151, IG 0.83)

### S030 - Ascesso
- Init: 128 | Final: 49 | Riduzione: 61.7%
- Top1: Febbre (3.6%)
- Trace: anoressia=>skip (128->128, IG 1.00) | diarrea=>skip (128->128, IG 0.94) | inappetenza=>yes (128->61, IG 1.00) | Poliuria e polidipsia=>skip (61->61, IG 0.76) | disidratazione=>skip (61->61, IG 0.87) | ittero=>skip (61->61, IG 0.82)

### S036 - Blocco atrioventricolare di primo grado
- Init: 148 | Final: 63 | Riduzione: 57.4%
- Top1: Diarrea, reattiva agli antibiotici (2.5%)
- Trace: Vomito e/o diarrea=>skip (148->148, IG 0.71) | Poliuria e polidipsia=>skip (148->148, IG 0.74) | anoressia=>skip (148->148, IG 1.00) | inappetenza=>yes (148->64, IG 1.00) | melena=>skip (64->64, IG 0.82) | poliuria=>skip (64->64, IG 0.87)

### S041 - Bronchiectasie
- Init: 71 | Final: 10 | Riduzione: 85.9%
- Top1: Tachicardia sinusale (12.7%)
- Trace: anoressia=>skip (71->71, IG 0.99) | sincope=>skip (71->71, IG 0.81) | dispnea=>yes (71->45, IG 0.91) | febbre=>yes (45->18, IG 0.97) | congiuntiva=>skip (18->18, IG 0.95) | starnuti=>skip (18->18, IG 0.89)

### S044 - Campilobatteriosi
- Init: 148 | Final: 28 | Riduzione: 81.1%
- Top1: Linfoma: cani (6.0%)
- Trace: Vomito e/o diarrea=>skip (148->148, IG 0.71) | Poliuria e polidipsia=>skip (148->148, IG 0.74) | anoressia=>skip (148->148, IG 1.00) | inappetenza=>yes (148->64, IG 1.00) | melena=>skip (64->64, IG 0.82) | poliuria=>skip (64->64, IG 0.87)

### S059 - Cisti subaracnoidea (diverticolo aracnoideo)
- Init: 75 | Final: 44 | Riduzione: 41.3%
- Top1: Tumori al cervello (2.8%)
- Trace: anoressia=>skip (75->75, IG 0.97) | ptialismo=>skip (75->75, IG 0.73) | poliuria e polidipsia=>skip (75->75, IG 0.53) | convulsioni=>yes (75->44, IG 0.95) | saliva=>skip (44->44, IG 0.75) | febbre=>skip (44->44, IG 0.97)

### S064 - Coccidiosi
- Init: 148 | Final: 63 | Riduzione: 57.4%
- Top1: Gastroenterite eosinofila (3.2%)
- Trace: Vomito e/o diarrea=>skip (148->148, IG 0.71) | Poliuria e polidipsia=>skip (148->148, IG 0.74) | anoressia=>yes (148->64, IG 1.00) | melena=>skip (64->64, IG 0.88) | polidipsia=>skip (64->64, IG 0.92) | ittero=>skip (64->64, IG 0.82)

### S075 - Dermatite necrolitica superficiale
- Init: 41 | Final: 5 | Riduzione: 87.8%
- Top1: Pododermite (27.6%)
- Trace: squame=>yes (41->14, IG 0.95) | foruncolosi=>no (14->7, IG 1.00) | stomatite=>skip (7->7, IG 0.97) | prurito=>yes (7->5, IG 0.84)

### S078 - Dermatosi indotte dal sole
- Init: 41 | Final: 12 | Riduzione: 70.7%
- Top1: Pododermite (11.5%)
- Trace: squame=>yes (41->14, IG 0.95) | foruncolosi=>skip (14->14, IG 1.00) | circolare=>skip (14->14, IG 0.79) | prurito=>skip (14->14, IG 0.95) | stomatite=>skip (14->14, IG 0.74) | edema=>skip (14->14, IG 0.78)

### S079 - Dermatosi nasali: canine
- Init: 35 | Final: 5 | Riduzione: 85.7%
- Top1: Piodermite (22.5%)
- Trace: squame=>yes (35->12, IG 0.95) | foruncolosi=>yes (12->5, IG 0.97) | circolare=>skip (5->5, IG 0.98)

### S080 - Dermatosi, esfoliativa
- Init: 41 | Final: 14 | Riduzione: 65.9%
- Top1: Reazioni alimentari, dermatologiche (9.5%)
- Trace: squame=>skip (41->41, IG 0.96) | prurito=>yes (41->18, IG 1.00) | foruncolosi=>skip (18->18, IG 0.81) | stomatite=>skip (18->18, IG 0.78) | congiuntiva=>no (18->14, IG 0.76) | circolare=>skip (14->14, IG 0.64)

### S085 - Disbiosi dell'intestino tenue
- Init: 148 | Final: 115 | Riduzione: 22.3%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (1.6%)
- Trace: Vomito e/o diarrea=>skip (148->148, IG 0.70) | Poliuria e polidipsia=>skip (148->148, IG 0.73) | anoressia=>skip (148->148, IG 1.00) | inappetenza=>skip (148->148, IG 1.00) | febbre=>skip (148->148, IG 0.91) | letargia=>skip (148->148, IG 1.00)

### S091 - Disturbi da immunodeficienza primaria
- Init: 151 | Final: 68 | Riduzione: 55.0%
- Top1: Febbre (2.4%)
- Trace: poliuria e polidipsia=>skip (151->151, IG 0.77) | anoressia=>skip (151->151, IG 0.94) | febbre=>skip (151->151, IG 0.97) | diarrea=>skip (151->151, IG 0.95) | convulsioni=>skip (151->151, IG 0.84) | atassia=>skip (151->151, IG 0.83)

### S092 - Disturbi della motilità gastrica
- Init: 63 | Final: 19 | Riduzione: 69.8%
- Top1: Aspergillosi, invasiva disseminata (8.6%)
- Trace: anoressia=>skip (63->63, IG 0.99) | versamento=>skip (63->63, IG 0.95) | dispnea=>skip (63->63, IG 0.91) | inappetenza=>yes (63->25, IG 0.99) | epatomegalia=>skip (25->25, IG 0.81) | tosse=>skip (25->25, IG 0.94)

### S093 - Disturbi delle ciglia (trichiasi/distichiasi/ciglia ectopiche)
- Init: 25 | Final: 7 | Riduzione: 72.0%
- Top1: Sindrome simile a Sjögren (31.3%)
- Trace: poliuria e polidipsia=>skip (25->25, IG 0.77) | salivazione=>skip (25->25, IG 0.83) | congiuntiva=>yes (25->10, IG 0.97) | anoressia=>no (10->7, IG 0.89) | linfoadenomegalia=>skip (7->7, IG 0.82) | diarrea=>skip (7->7, IG 0.82)

### S094 - Disturbi dello sviluppo sessuale
- Init: 74 | Final: 40 | Riduzione: 45.9%
- Top1: Glomerulonefrite (2.9%)
- Trace: poliuria e polidipsia=>skip (74->74, IG 0.78) | anoressia=>skip (74->74, IG 1.00) | poliuria=>yes (74->40, IG 0.88) | ittero=>skip (40->40, IG 0.84) | epatomegalia=>skip (40->40, IG 0.81) | diarrea=>skip (40->40, IG 0.99)

### S097 - Diverticoli esofagei
- Init: 71 | Final: 24 | Riduzione: 66.2%
- Top1: Linfoma: cani (6.8%)
- Trace: anoressia=>skip (71->71, IG 0.99) | sincope=>skip (71->71, IG 0.81) | dispnea=>yes (71->45, IG 0.91) | febbre=>skip (45->45, IG 0.97) | edema=>skip (45->45, IG 0.82) | inappetenza=>yes (45->24, IG 1.00)
