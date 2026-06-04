# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-03-11T15:31:48.399Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Casi benchmark: `benchmark_triage_cases_stabile_120_repair_full_20260311.json`
- Casi valutati: **119**
- Top-1 accuracy: **60.5%**
- Top-3 accuracy: **80.7%**
- Riduzione media candidati: **82.3%**
- Riduzione mediana candidati: **90.5%**
- Domande medie per caso: **7.13**
- Domande non cliniche: **17.90%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 89 | 10 | 88.8% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 14.9% | si | si | 8 | 8 |
| S002 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 88 | 2 | 97.7% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 85.2% | si | si | 6 | 6 |
| S003 | Acari dell'orecchio | 27 | 14 | 48.1% | Dermatite da Malassezia | 9.5% | no | si | 8 | 8 |
| S004 | Acidosi Metabolica | 109 | 4 | 96.3% | Tossicosi da antidepressivi: SSRI e SNRI | 34.5% | no | si | 8 | 8 |
| S005 | Acne: gatti | 10 | 7 | 30.0% | Piodermite | 17.3% | no | si | 6 | 6 |
| S006 | Addome acuto | 34 | 20 | 41.2% | Gastroenterite eosinofila | 9.0% | no | no | 8 | 8 |
| S007 | Adenite sebacea, granulomatosa | 9 | 2 | 77.8% | Adenite sebacea, granulomatosa | 62.4% | si | si | 7 | 7 |
| S008 | Adenocarcinoma della tiroide: cani | 21 | 2 | 90.5% | Adenocarcinoma della tiroide: cani | 55.0% | si | si | 3 | 3 |
| S009 | Adenocarcinoma nasale | 21 | 1 | 95.2% | Adenocarcinoma nasale | 100.0% | si | si | 4 | 4 |
| S010 | Adenocarcinoma renale | 53 | 3 | 94.3% | Adenocarcinoma renale | 50.5% | si | si | 5 | 5 |
| S011 | Adenocarcinoma, Pancreas | 1 | 1 | 0.0% | Colelitiasi | 100.0% | no | no | 0 | 0 |
| S012 | Adenoma epatocellulare | 225 | 97 | 56.9% | Epatite cronica | 2.4% | no | si | 8 | 8 |
| S013 | Alopecia paraneoplastica felina | 35 | 17 | 51.4% | Alopecia paraneoplastica felina | 8.5% | si | si | 8 | 8 |
| S014 | Amiloidosi | 46 | 5 | 89.1% | Amiloidosi | 26.9% | si | si | 8 | 8 |
| S015 | Anafilassi | 32 | 1 | 96.9% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S016 | Anemia da malattia renale cronica | 152 | 20 | 86.8% | Eritrocitosi | 7.2% | no | no | 8 | 8 |
| S017 | Anemia immunomediata | 36 | 2 | 94.4% | Anemia immunomediata | 77.2% | si | si | 8 | 8 |
| S018 | Anemia, aplastica | 58 | 3 | 94.8% | Anemia, aplastica | 49.5% | si | si | 8 | 8 |
| S019 | Anemia, carenza di ferro | 19 | 3 | 84.2% | Anemia, carenza di ferro | 45.8% | si | si | 3 | 3 |
| S020 | Anemia, rigenerativa | 32 | 4 | 87.5% | Anemia, rigenerativa | 27.6% | si | si | 8 | 8 |
| S021 | Anfetamine e tossicosi da farmaci ADD/ADHD | 59 | 3 | 94.9% | Anfetamine e tossicosi da farmaci ADD/ADHD | 50.2% | si | si | 8 | 8 |
| S022 | Anomalia vascolare portosistemica, congenita | 58 | 2 | 96.6% | Anomalia vascolare portosistemica, congenita | 50.2% | si | si | 6 | 6 |
| S023 | Anomalie oculari congenite | 61 | 3 | 95.1% | Clamidiosi: gatti | 37.2% | no | si | 8 | 8 |
| S024 | Ansia da viaggio in macchina: cani e gatti | 225 | 5 | 97.8% | Tumori del miocardio | 23.8% | no | si | 8 | 8 |
| S025 | Ansimare e Tachipnea | 23 | 2 | 91.3% | Epatopatia vacuolare di tipo glicogeno | 50.4% | no | si | 4 | 4 |
| S026 | Appestare | 58 | 1 | 98.3% | Tossicosi da aspirina | 100.0% | no | no | 8 | 8 |
| S027 | Arresto atriale | 38 | 6 | 84.2% | Arresto atriale | 20.1% | si | si | 8 | 8 |
| S028 | Arresto sinusale e blocco senoatriale | 38 | 4 | 89.5% | Arresto sinusale e blocco senoatriale | 35.1% | si | si | 8 | 8 |
| S029 | Artrite, settico | 48 | 2 | 95.8% | Artrite, settico | 58.5% | si | si | 8 | 8 |
| S030 | Ascesso | 129 | 49 | 62.0% | Mucocele della cistifellea | 3.0% | no | no | 8 | 8 |
| S031 | Ascite | 63 | 4 | 93.7% | Ascite | 27.8% | si | si | 8 | 8 |
| S032 | Aspergillosi, invasiva disseminata | 154 | 1 | 99.4% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 8 | 8 |
| S033 | Bartonellosi | 21 | 3 | 85.7% | Bartonellosi | 52.0% | si | si | 8 | 8 |
| S034 | Blastomicosi | 36 | 1 | 97.2% | Blastomicosi | 100.0% | si | si | 8 | 8 |
| S035 | Blefarite | 35 | 2 | 94.3% | Blefarite | 65.8% | si | si | 5 | 5 |
| S036 | Blocco atrioventricolare di primo grado | 149 | 63 | 57.7% | Diarrea, reattiva agli antibiotici | 2.8% | no | no | 8 | 8 |
| S037 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 42 | 2 | 95.2% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 54.6% | si | si | 8 | 8 |
| S038 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 42 | 2 | 95.2% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 58.5% | si | si | 8 | 8 |
| S039 | Botulismo | 59 | 16 | 72.9% | Anfetamine e tossicosi da farmaci ADD/ADHD | 8.6% | no | si | 8 | 8 |
| S040 | Bradicardia sinusale | 38 | 5 | 86.8% | Bradicardia sinusale | 28.5% | si | si | 8 | 8 |
| S041 | Bronchiectasie | 72 | 20 | 72.2% | Pneumocistosi | 7.5% | no | no | 8 | 8 |
| S042 | Bronchite cronica | 38 | 4 | 89.5% | Bronchite cronica | 34.2% | si | si | 7 | 7 |
| S043 | Brucellosi | 71 | 22 | 69.0% | Brucellosi | 7.7% | si | si | 8 | 8 |
| S044 | Campilobatteriosi | 149 | 25 | 83.2% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 6.4% | no | si | 8 | 8 |
| S045 | Carcinoide e sindrome carcinoide | 37 | 9 | 75.7% | Carcinoide e sindrome carcinoide | 22.0% | si | si | 8 | 8 |
| S046 | Carcinoma a cellule di transizione | 52 | 12 | 76.9% | Carcinoma a cellule di transizione | 17.9% | si | si | 8 | 8 |
| S047 | Carcinoma a cellule squamose del piano nasale | 21 | 2 | 90.5% | Carcinoma a cellule squamose del piano nasale | 54.8% | si | si | 8 | 8 |
| S048 | Carcinoma a cellule squamose, lingua | 20 | 1 | 95.0% | Carcinoma a cellule squamose, lingua | 100.0% | si | si | 8 | 8 |
| S049 | Carcinoma a cellule squamose, orecchio | 21 | 1 | 95.2% | Carcinoma a cellule squamose, orecchio | 100.0% | si | si | 8 | 8 |
| S051 | Cardiomiopatia Dilatativa: Cani | 33 | 3 | 90.9% | Cardiomiopatia Dilatativa: Cani | 42.8% | si | si | 7 | 7 |
| S052 | Cardiomiopatia ipertrofica: cani | 34 | 9 | 73.5% | Blastomicosi | 16.5% | no | si | 8 | 8 |
| S053 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 63 | 6 | 90.5% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 26.0% | si | si | 8 | 8 |
| S054 | Carenza di cobalamina | 23 | 1 | 95.7% | Carenza di cobalamina | 100.0% | si | si | 8 | 8 |
| S055 | Carenza di fosfofruttochinasi | 75 | 3 | 96.0% | Carenza di fosfofruttochinasi | 40.2% | si | si | 8 | 8 |
| S056 | Chemodectoma | 104 | 6 | 94.2% | Chemodectoma | 31.6% | si | si | 8 | 8 |
| S057 | Cheratite ulcerosa | 150 | 7 | 95.3% | Cheratite ulcerosa | 20.4% | si | si | 8 | 8 |
| S058 | Cianosi | 42 | 7 | 83.3% | Cianosi | 18.1% | si | si | 8 | 8 |
| S059 | Cisti subaracnoidea (diverticolo aracnoideo) | 77 | 43 | 44.2% | Encefalite | 2.5% | no | no | 8 | 8 |
| S060 | Citauxzoonosi | 32 | 1 | 96.9% | Citauxzoonosi | 100.0% | si | si | 8 | 8 |
| S061 | Clamidiosi: gatti | 21 | 3 | 85.7% | Clamidiosi: gatti | 37.2% | si | si | 3 | 3 |
| S062 | Coagulopatia della malattia epatica | 12 | 2 | 83.3% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S063 | Coccidioidomicosi | 21 | 2 | 90.5% | Coccidioidomicosi | 73.2% | si | si | 8 | 8 |
| S064 | Coccidiosi | 149 | 63 | 57.7% | Gastroenterite eosinofila | 3.4% | no | no | 8 | 8 |
| S065 | Colibacillosi | 58 | 4 | 93.1% | Malattia renale cronica | 35.5% | no | no | 8 | 8 |
| S066 | Colite e proctite | 19 | 4 | 78.9% | Diarrea, reattiva agli antibiotici | 49.5% | no | si | 5 | 5 |
| S067 | Collasso tracheale | 36 | 1 | 97.2% | Collasso tracheale | 100.0% | si | si | 8 | 8 |
| S068 | Colle diisocianiche | 12 | 1 | 91.7% | Colle diisocianiche | 100.0% | si | si | 3 | 3 |
| S069 | Condrosarcoma, seni nasali e paranasali | 21 | 6 | 71.4% | Condrosarcoma, seni nasali e paranasali | 20.9% | si | si | 8 | 8 |
| S070 | Criptococcosi | 68 | 5 | 92.6% | Criptococcosi | 26.4% | si | si | 8 | 8 |
| S071 | Criptorchidismo | 38 | 1 | 97.4% | Criptorchidismo | 100.0% | si | si | 6 | 6 |
| S072 | Demodicosi | 12 | 5 | 58.3% | Piodermite | 26.2% | no | si | 6 | 6 |
| S073 | Dermatite atopica | 41 | 3 | 92.7% | Pododermite | 44.6% | no | si | 5 | 5 |
| S074 | Dermatite da Malassezia | 27 | 10 | 63.0% | Dermatite da Malassezia | 13.6% | si | si | 8 | 8 |
| S075 | Dermatite necrolitica superficiale | 41 | 5 | 87.8% | Dermatite da Malassezia | 26.9% | no | si | 5 | 5 |
| S076 | Dermatofitosi | 9 | 3 | 66.7% | Dermatofitosi | 48.9% | si | si | 7 | 7 |
| S077 | Dermatosi erosive o ulcerative | 27 | 2 | 92.6% | Dermatosi erosive o ulcerative | 65.9% | si | si | 8 | 8 |
| S078 | Dermatosi indotte dal sole | 41 | 14 | 65.9% | Dermatofitosi | 9.4% | no | no | 8 | 8 |
| S079 | Dermatosi nasali: canine | 35 | 5 | 85.7% | Demodicosi | 24.1% | no | no | 7 | 7 |
| S080 | Dermatosi, esfoliativa | 41 | 14 | 65.9% | Dermatosi, esfoliativa | 9.0% | si | si | 8 | 8 |
| S081 | Diarrea dell'intestino crasso sensibile alle fibre | 17 | 1 | 94.1% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 8 | 8 |
| S082 | Diarrea infettiva felina | 35 | 3 | 91.4% | Diarrea infettiva felina | 64.7% | si | si | 8 | 8 |
| S083 | Diarrea, reattiva agli antibiotici | 17 | 7 | 58.8% | Diarrea, reattiva agli antibiotici | 30.0% | si | si | 8 | 8 |
| S084 | Dilatazione gastrica e sindrome del volvolo | 63 | 3 | 95.2% | Ascite | 37.6% | no | si | 8 | 8 |
| S085 | Disbiosi dell'intestino tenue | 149 | 81 | 45.6% | Gastroenterite eosinofila | 1.8% | no | no | 8 | 8 |
| S086 | Dischezia ed ematochezia | 19 | 8 | 57.9% | Enterotossicosi da clostridi | 15.0% | no | no | 8 | 8 |
| S087 | Disfagia | 59 | 2 | 96.6% | Disfagia | 65.7% | si | si | 8 | 8 |
| S088 | Displasia del gomito | 55 | 2 | 96.4% | Displasia del gomito | 58.8% | si | si | 8 | 8 |
| S089 | Displasia della valvola atrioventricolare | 42 | 5 | 88.1% | Ipertensione polmonare | 22.4% | no | si | 8 | 8 |
| S090 | Disturbi compulsivi: gatti | 52 | 6 | 88.5% | Disturbi compulsivi: gatti | 28.9% | si | si | 8 | 8 |
| S091 | Disturbi da immunodeficienza primaria | 152 | 68 | 55.3% | Artrite, settico | 1.8% | no | no | 8 | 8 |
| S092 | Disturbi della motilità gastrica | 63 | 19 | 69.8% | Ascite | 7.3% | no | no | 8 | 8 |
| S093 | Disturbi delle ciglia (trichiasi/distichiasi/ciglia ectopiche) | 25 | 7 | 72.0% | Sindrome simile a Sjögren | 26.2% | no | no | 8 | 8 |
| S094 | Disturbi dello sviluppo sessuale | 74 | 40 | 45.9% | Epatite, suppurativa e ascesso epatico | 2.6% | no | no | 8 | 8 |
| S095 | Disturbi mieloproliferativi | 21 | 1 | 95.2% | Disturbi mieloproliferativi | 100.0% | si | si | 8 | 8 |
| S096 | Disturbi ossei metabolici, nutrizionali ed endocrini | 23 | 1 | 95.7% | Disturbi ossei metabolici, nutrizionali ed endocrini | 100.0% | si | si | 3 | 3 |
| S097 | Diverticoli esofagei | 72 | 24 | 66.7% | Coccidioidomicosi | 5.7% | no | no | 8 | 8 |
| S098 | Ehrlichiosi e anaplasmosi | 21 | 3 | 85.7% | Ehrlichiosi e anaplasmosi | 37.9% | si | si | 8 | 8 |
| S099 | Emangiosarcoma, Milza e Fegato | 57 | 1 | 98.2% | Emangiosarcoma, Milza e Fegato | 100.0% | si | si | 8 | 8 |
| S100 | Ematemesi | 34 | 10 | 70.6% | Ulcerazione/erosione gastroduodenale | 18.0% | no | no | 8 | 8 |
| S101 | Emoglobinuria e mioglobinuria | 2 | 2 | 0.0% | Sindrome epatocutanea | 51.4% | no | no | 0 | 0 |
| S102 | Emopoiesi ciclica | 149 | 7 | 95.3% | Infezione da virus dell’immunodeficienza felina (FIV). | 20.2% | no | si | 8 | 8 |
| S103 | Emotorace | 79 | 9 | 88.6% | Inalazione di fumo | 19.2% | no | si | 8 | 8 |
| S104 | Encefalite | 62 | 2 | 96.8% | Encefalite | 73.5% | si | si | 8 | 8 |
| S105 | Enteropatia con perdita di proteine | 63 | 6 | 90.5% | Ascite | 20.1% | no | si | 8 | 8 |
| S106 | Enteropatia immunoproliferativa dei Basenji | 35 | 3 | 91.4% | Enteropatia immunoproliferativa dei Basenji | 49.5% | si | si | 8 | 8 |
| S107 | Enterotossicosi da clostridi | 19 | 2 | 89.5% | Enterotossicosi da clostridi | 66.1% | si | si | 6 | 6 |
| S108 | Epatite canina infettiva (virale). | 33 | 1 | 97.0% | Epatite canina infettiva (virale). | 100.0% | si | si | 8 | 8 |
| S109 | Epatite cronica | 2 | 1 | 50.0% | Sindrome epatocutanea | 100.0% | no | no | 0 | 0 |
| S110 | Epatite granulomatosa | 36 | 3 | 91.7% | Epatite, suppurativa e ascesso epatico | 33.6% | no | si | 8 | 8 |
| S111 | Epatite, suppurativa e ascesso epatico | 33 | 1 | 97.0% | Epatite, suppurativa e ascesso epatico | 100.0% | si | si | 8 | 8 |
| S112 | Epatopatia associata al rame | 37 | 5 | 86.5% | Infestazione da trematodi epatici | 24.9% | no | si | 8 | 8 |
| S113 | Epatopatia vacuolare di tipo glicogeno | 23 | 1 | 95.7% | Epatopatia vacuolare di tipo glicogeno | 100.0% | si | si | 2 | 2 |
| S114 | Epifora | 61 | 9 | 85.2% | Clamidiosi: gatti | 18.7% | no | no | 8 | 8 |
| S115 | Epilessia genetica (idiopatica): cani | 21 | 1 | 95.2% | Epilessia genetica (idiopatica): cani | 100.0% | si | si | 6 | 6 |
| S116 | Eritrocitosi | 21 | 1 | 95.2% | Eritrocitosi | 100.0% | si | si | 8 | 8 |
| S117 | Ernia diaframmatica peritoneopericardica | 72 | 4 | 94.4% | Ernia diaframmatica peritoneopericardica | 34.9% | si | si | 8 | 8 |
| S118 | Ernia iatale | 225 | 13 | 94.2% | Piotorace | 11.8% | no | si | 8 | 8 |
| S119 | Eruzioni cutanee da farmaci | 41 | 5 | 87.8% | Blefarite | 25.6% | no | si | 8 | 8 |
| S120 | Fallimento ovulatorio | 38 | 2 | 94.7% | Linfoma: cani | 55.0% | no | si | 8 | 8 |

## Casi critici (Top-3 miss)

### S006 - Addome acuto
- Init: 34 | Final: 20 | Riduzione: 41.2%
- Top1: Gastroenterite eosinofila (9.0%)
- Trace: Poliuria/polidipsia=>skip (34->34, IG 0.69) | mucose=>skip (34->34, IG 0.99) | ematochezia=>skip (34->34, IG 0.78) | ematemesi=>skip (34->34, IG 0.73) | febbre=>skip (34->34, IG 0.97) | poliuria=>skip (34->34, IG 0.86)

### S011 - Adenocarcinoma, Pancreas
- Init: 1 | Final: 1 | Riduzione: 0.0%
- Top1: Colelitiasi (100.0%)
- Trace: 

### S016 - Anemia da malattia renale cronica
- Init: 152 | Final: 20 | Riduzione: 86.8%
- Top1: Eritrocitosi (7.2%)
- Trace: anoressia=>skip (152->152, IG 0.95) | febbre=>skip (152->152, IG 0.97) | diarrea=>skip (152->152, IG 0.94) | vomito=>skip (152->152, IG 1.00) | inappetenza=>yes (152->94, IG 0.95) | Poliuria/polidipsia=>skip (94->94, IG 0.61)

### S026 - Appestare
- Init: 58 | Final: 1 | Riduzione: 98.3%
- Top1: Tossicosi da aspirina (100.0%)
- Trace: Mucose pallide=>skip (58->58, IG 0.99) | anoressia=>skip (58->58, IG 0.99) | Intolleranza all'esercizio=>skip (58->58, IG 0.60) | inappetenza=>skip (58->58, IG 0.99) | letargia=>skip (58->58, IG 1.00) | melena=>skip (58->58, IG 0.71)

### S030 - Ascesso
- Init: 129 | Final: 49 | Riduzione: 62.0%
- Top1: Mucocele della cistifellea (3.0%)
- Trace: anoressia=>skip (129->129, IG 1.00) | inappetenza=>yes (129->61, IG 1.00) | disidratazione=>skip (61->61, IG 0.87) | diarrea=>skip (61->61, IG 0.99) | convulsioni=>skip (61->61, IG 0.88) | vomito=>skip (61->61, IG 0.98)

### S036 - Blocco atrioventricolare di primo grado
- Init: 149 | Final: 63 | Riduzione: 57.7%
- Top1: Diarrea, reattiva agli antibiotici (2.8%)
- Trace: anoressia=>skip (149->149, IG 1.00) | inappetenza=>yes (149->64, IG 1.00) | Poliuria/polidipsia=>skip (64->64, IG 0.65) | melena=>skip (64->64, IG 0.81) | febbre=>skip (64->64, IG 0.97) | polidipsia=>skip (64->64, IG 0.84)

### S041 - Bronchiectasie
- Init: 72 | Final: 20 | Riduzione: 72.2%
- Top1: Pneumocistosi (7.5%)
- Trace: Intolleranza all'esercizio=>skip (72->72, IG 0.96) | anoressia=>skip (72->72, IG 0.99) | Tosse, dispnea=>skip (72->72, IG 0.66) | Secrezione nasale=>skip (72->72, IG 0.60) | sincope=>skip (72->72, IG 0.81) | inappetenza=>skip (72->72, IG 0.99)

### S059 - Cisti subaracnoidea (diverticolo aracnoideo)
- Init: 77 | Final: 43 | Riduzione: 44.2%
- Top1: Encefalite (2.5%)
- Trace: anoressia=>skip (77->77, IG 0.97) | convulsioni=>yes (77->43, IG 0.97) | ptialismo=>skip (43->43, IG 0.79) | febbre=>skip (43->43, IG 0.95) | inappetenza=>skip (43->43, IG 0.99) | dispnea=>skip (43->43, IG 0.92)

### S064 - Coccidiosi
- Init: 149 | Final: 63 | Riduzione: 57.7%
- Top1: Gastroenterite eosinofila (3.4%)
- Trace: anoressia=>yes (149->64, IG 1.00) | Poliuria/polidipsia=>skip (64->64, IG 0.69) | melena=>skip (64->64, IG 0.86) | polidipsia=>skip (64->64, IG 0.90) | poliuria=>skip (64->64, IG 0.88) | febbre=>skip (64->64, IG 0.97)

### S065 - Colibacillosi
- Init: 58 | Final: 4 | Riduzione: 93.1%
- Top1: Malattia renale cronica (35.5%)
- Trace: Mucose pallide=>skip (58->58, IG 0.99) | anoressia=>skip (58->58, IG 0.99) | Intolleranza all'esercizio=>skip (58->58, IG 0.59) | inappetenza=>skip (58->58, IG 0.99) | letargia=>yes (58->31, IG 1.00) | melena=>skip (31->31, IG 0.81)

### S078 - Dermatosi indotte dal sole
- Init: 41 | Final: 14 | Riduzione: 65.9%
- Top1: Dermatofitosi (9.4%)
- Trace: prurito=>skip (41->41, IG 1.00) | squame=>yes (41->14, IG 0.95) | foruncolosi=>skip (14->14, IG 1.00) | Bolle emorragiche=>skip (14->14, IG 0.78) | Papule crostose=>skip (14->14, IG 0.73) | circolare=>skip (14->14, IG 0.78)

### S079 - Dermatosi nasali: canine
- Init: 35 | Final: 5 | Riduzione: 85.7%
- Top1: Demodicosi (24.1%)
- Trace: prurito=>skip (35->35, IG 1.00) | squame=>yes (35->12, IG 0.95) | foruncolosi=>yes (12->5, IG 0.98) | Papule crostose=>skip (5->5, IG 0.98) | Bolle emorragiche=>skip (5->5, IG 0.98) | Collaretti epidermici=>skip (5->5, IG 0.98)

### S085 - Disbiosi dell'intestino tenue
- Init: 149 | Final: 81 | Riduzione: 45.6%
- Top1: Gastroenterite eosinofila (1.8%)
- Trace: anoressia=>skip (149->149, IG 1.00) | inappetenza=>skip (149->149, IG 1.00) | letargia=>skip (149->149, IG 0.99) | febbre=>skip (149->149, IG 0.89) | vomito=>yes (149->81, IG 0.94) | Vomito, diarrea=>skip (81->81, IG 0.99)

### S086 - Dischezia ed ematochezia
- Init: 19 | Final: 8 | Riduzione: 57.9%
- Top1: Enterotossicosi da clostridi (15.0%)
- Trace: melena=>skip (19->19, IG 0.99) | anoressia=>skip (19->19, IG 0.99) | ematemesi=>skip (19->19, IG 0.81) | diarrea=>yes (19->11, IG 0.96) | febbre=>skip (11->11, IG 0.99) | disidratazione=>skip (11->11, IG 0.84)

### S091 - Disturbi da immunodeficienza primaria
- Init: 152 | Final: 68 | Riduzione: 55.3%
- Top1: Artrite, settico (1.8%)
- Trace: anoressia=>skip (152->152, IG 0.95) | febbre=>skip (152->152, IG 0.97) | diarrea=>skip (152->152, IG 0.94) | vomito=>skip (152->152, IG 1.00) | inappetenza=>yes (152->94, IG 0.95) | Poliuria/polidipsia=>skip (94->94, IG 0.61)

### S092 - Disturbi della motilità gastrica
- Init: 63 | Final: 19 | Riduzione: 69.8%
- Top1: Ascite (7.3%)
- Trace: anoressia=>skip (63->63, IG 0.99) | versamento=>skip (63->63, IG 0.93) | Intolleranza all'esercizio=>skip (63->63, IG 0.65) | inappetenza=>yes (63->25, IG 0.99) | diarrea=>skip (25->25, IG 1.00) | tosse=>skip (25->25, IG 0.93)

### S093 - Disturbi delle ciglia (trichiasi/distichiasi/ciglia ectopiche)
- Init: 25 | Final: 7 | Riduzione: 72.0%
- Top1: Sindrome simile a Sjögren (26.2%)
- Trace: congiuntiva=>yes (25->10, IG 0.96) | Gengiviti, stomatiti, parodontiti=>skip (10->10, IG 0.69) | anoressia=>no (10->7, IG 0.89) | linfoadenomegalia=>skip (7->7, IG 0.84) | diarrea=>skip (7->7, IG 0.84) | febbre=>skip (7->7, IG 0.84)

### S094 - Disturbi dello sviluppo sessuale
- Init: 74 | Final: 40 | Riduzione: 45.9%
- Top1: Epatite, suppurativa e ascesso epatico (2.6%)
- Trace: Poliuria/polidipsia=>skip (74->74, IG 0.97) | anoressia=>skip (74->74, IG 1.00) | poliuria=>yes (74->40, IG 0.92) | poliuria e polidipsia=>skip (40->40, IG 0.85) | diarrea=>skip (40->40, IG 0.99) | ittero=>skip (40->40, IG 0.84)

### S097 - Diverticoli esofagei
- Init: 72 | Final: 24 | Riduzione: 66.7%
- Top1: Coccidioidomicosi (5.7%)
- Trace: Intolleranza all'esercizio=>skip (72->72, IG 0.96) | anoressia=>skip (72->72, IG 0.99) | Tosse, dispnea=>skip (72->72, IG 0.66) | Secrezione nasale=>skip (72->72, IG 0.60) | sincope=>skip (72->72, IG 0.81) | inappetenza=>yes (72->30, IG 0.99)

### S100 - Ematemesi
- Init: 34 | Final: 10 | Riduzione: 70.6%
- Top1: Ulcerazione/erosione gastroduodenale (18.0%)
- Trace: Poliuria/polidipsia=>skip (34->34, IG 0.69) | mucose=>yes (34->13, IG 0.99) | ematemesi=>skip (13->13, IG 0.78) | ittero=>skip (13->13, IG 0.88) | ematuria=>skip (13->13, IG 0.80) | ematochezia=>skip (13->13, IG 0.75)
