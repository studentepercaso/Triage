# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-06-11T14:23:28.532Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi benchmark: `tmp_benchmark_cases_postfix_20260611.json`
- Casi valutati: **120**
- Top-1 accuracy: **51.7%**
- Top-3 accuracy: **75.0%**
- Riduzione media candidati: **84.6%**
- Riduzione mediana candidati: **89.8%**
- Domande medie per caso: **6.99**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | [EM] Classificazione e gestione iniziale | 110 | 22 | 80.0% | Ulcerazione/erosione gastroduodenale | 6.5% | no | no | 8 | 8 |
| S002 | [EM] Fisiopatologia dello shock | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S003 | [EM] Gestione dello shock emorragico | 115 | 36 | 68.7% | Ulcerazione/erosione gastroduodenale | 3.7% | no | no | 8 | 8 |
| S004 | [EM] Meccanismi aggiuntivi dello shock | 115 | 24 | 79.1% | Diarrea infettiva felina | 5.8% | no | no | 8 | 8 |
| S005 | [EM] Sepsi e shock settico | 115 | 19 | 83.5% | Anemia, non rigenerativa | 5.8% | no | no | 8 | 8 |
| S006 | 1\| DDC | 79 | 6 | 92.4% | Epatite, suppurativa e ascesso epatico | 26.4% | no | si | 8 | 8 |
| S007 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 122 | 17 | 86.1% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 9.3% | si | si | 8 | 8 |
| S008 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 119 | 7 | 94.1% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 41.2% | si | si | 8 | 8 |
| S009 | Acari dell'orecchio | 30 | 15 | 50.0% | Pododermite | 9.7% | no | si | 8 | 8 |
| S010 | Acidosi Metabolica | 138 | 21 | 84.8% | Toxoplasmosi | 6.0% | no | no | 8 | 8 |
| S011 | Acne: gatti | 14 | 7 | 50.0% | Piodermite | 19.3% | no | si | 3 | 3 |
| S012 | Acquisita la Manovra Portosistemica | 139 | 32 | 77.0% | Sindrome da colangite/colangioepatite | 7.5% | no | si | 8 | 8 |
| S013 | Addome acuto | 43 | 5 | 88.4% | Addome acuto | 31.2% | si | si | 8 | 8 |
| S014 | Adenite sebacea, granulomatosa | 12 | 2 | 83.3% | Adenite sebacea, granulomatosa | 59.9% | si | si | 4 | 4 |
| S015 | Adenocarcinoma del sacco anale | 183 | 98 | 46.4% | Polmonite batterica | 1.6% | no | no | 8 | 8 |
| S016 | Adenocarcinoma della tiroide: cani | 22 | 2 | 90.9% | Adenocarcinoma della tiroide: cani | 57.2% | si | si | 3 | 3 |
| S017 | Adenocarcinoma nasale | 20 | 1 | 95.0% | Adenocarcinoma nasale | 100.0% | si | si | 3 | 3 |
| S018 | Adenocarcinoma renale | 66 | 3 | 95.5% | Febbre maculosa delle Montagne Rocciose | 35.7% | no | si | 8 | 8 |
| S019 | Adenocarcinoma, Pancreas | 46 | 2 | 95.7% | Adenocarcinoma, Pancreas | 80.1% | si | si | 8 | 8 |
| S020 | Adenoma epatocellulare | 267 | 94 | 64.8% | Tumori mastocitari | 1.6% | no | no | 8 | 8 |
| S021 | Aggressione verso gli esseri umani: gatti | 77 | 23 | 70.1% | Toxoplasmosi | 5.6% | no | no | 8 | 8 |
| S022 | Aggressione verso persone familiari: cani | 25 | 2 | 92.0% | Aggressione verso persone familiari: cani | 51.4% | si | si | 8 | 8 |
| S023 | Alopecia non infiammatoria: cani | 38 | 5 | 86.8% | Alopecia non infiammatoria: cani | 25.4% | si | si | 8 | 8 |
| S024 | Alopecia paraneoplastica felina | 35 | 13 | 62.9% | Alopecia paraneoplastica felina | 10.8% | si | si | 6 | 6 |
| S025 | Alopecia—Gatti | 34 | 9 | 73.5% | Pododermite | 13.7% | no | no | 6 | 6 |
| S026 | Amiloide epatica | 200 | 45 | 77.5% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 2.8% | no | no | 8 | 8 |
| S027 | Amiloidosi | 50 | 3 | 94.0% | Sindrome epatocutanea | 35.7% | no | si | 4 | 4 |
| S028 | Anafilassi | 34 | 1 | 97.1% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S029 | Anemia da malattia renale cronica | 90 | 13 | 85.6% | Epatite, suppurativa e ascesso epatico | 9.1% | no | no | 8 | 8 |
| S030 | Anemia immunomediata | 50 | 2 | 96.0% | Anemia immunomediata | 51.5% | si | si | 4 | 4 |
| S031 | Anemia, aplastica | 46 | 2 | 95.7% | Anemia, aplastica | 54.4% | si | si | 6 | 6 |
| S032 | Anemia, carenza di ferro | 27 | 3 | 88.9% | Anemia, carenza di ferro | 38.4% | si | si | 5 | 5 |
| S033 | Anemia, non rigenerativa | 115 | 35 | 69.6% | Diarrea infettiva felina | 3.7% | no | no | 8 | 8 |
| S034 | Anemia, rigenerativa | 40 | 5 | 87.5% | Leptospirosi | 25.6% | no | si | 8 | 8 |
| S035 | Anfetamine e tossicosi da farmaci ADD/ADHD | 73 | 3 | 95.9% | Anfetamine e tossicosi da farmaci ADD/ADHD | 47.9% | si | si | 8 | 8 |
| S036 | Anomalia vascolare portosistemica, congenita | 66 | 1 | 98.5% | Anomalia vascolare portosistemica, congenita | 100.0% | si | si | 8 | 8 |
| S037 | Anomalie oculari congenite | 68 | 1 | 98.5% | Anomalie oculari congenite | 100.0% | si | si | 8 | 8 |
| S038 | Ansia da viaggio in macchina: cani e gatti | 302 | 10 | 96.7% | Ascite | 13.6% | no | no | 8 | 8 |
| S039 | Ansimare e Tachipnea | 38 | 1 | 97.4% | Ansimare e Tachipnea | 100.0% | si | si | 5 | 5 |
| S040 | Appestare | 85 | 4 | 95.3% | Appestare | 41.5% | si | si | 8 | 8 |
| S041 | Arresto atriale | 47 | 11 | 76.6% | Ritenzione urinaria, Funzionale | 11.3% | no | no | 8 | 8 |
| S042 | Arresto sinusale e blocco senoatriale | 47 | 5 | 89.4% | Tachicardia sinusale | 32.9% | no | si | 8 | 8 |
| S043 | Artrite, settico | 52 | 2 | 96.2% | Aspergillosi, invasiva disseminata | 50.9% | no | si | 8 | 8 |
| S044 | Ascesso | 178 | 61 | 65.7% | Colibacillosi | 2.2% | no | no | 8 | 8 |
| S045 | Ascite | 85 | 5 | 94.1% | Proteinuria | 24.3% | no | si | 8 | 8 |
| S046 | Asma, bronchite – Gatti | 25 | 2 | 92.0% | Asma, bronchite – Gatti | 61.4% | si | si | 8 | 8 |
| S047 | Aspergillosi, invasiva disseminata | 84 | 1 | 98.8% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 8 | 8 |
| S048 | Azotemia e Uremia | 90 | 4 | 95.6% | Tossicosi da glicole etilenico | 25.9% | no | si | 7 | 7 |
| S049 | Bartonellosi | 20 | 3 | 85.0% | Bartonellosi | 44.4% | si | si | 6 | 6 |
| S050 | Blastomicosi | 43 | 1 | 97.7% | Blastomicosi | 100.0% | si | si | 8 | 8 |
| S051 | Blefarite | 42 | 2 | 95.2% | Blefarite | 61.8% | si | si | 3 | 3 |
| S052 | Blocco atrioventricolare di primo grado | 200 | 76 | 62.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 1.7% | no | no | 8 | 8 |
| S053 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 48 | 2 | 95.8% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 93.2% | si | si | 8 | 8 |
| S054 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 51 | 1 | 98.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 100.0% | si | si | 8 | 8 |
| S055 | Botulismo | 73 | 16 | 78.1% | Rabbia | 9.8% | no | si | 8 | 8 |
| S056 | Bradicardia sinusale | 47 | 2 | 95.7% | Bradicardia sinusale | 64.7% | si | si | 7 | 7 |
| S057 | Bronchiectasie | 107 | 18 | 83.2% | Tachicardia sinusale | 7.1% | no | no | 8 | 8 |
| S058 | Bronchite cronica | 44 | 4 | 90.9% | Bronchite cronica | 31.7% | si | si | 7 | 7 |
| S059 | Brucellosi | 72 | 15 | 79.2% | Brucellosi | 11.1% | si | si | 8 | 8 |
| S060 | Campilobatteriosi | 200 | 28 | 86.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 4.6% | no | no | 8 | 8 |
| S061 | Carcinoide e sindrome carcinoide | 46 | 5 | 89.1% | Carcinoide e sindrome carcinoide | 31.1% | si | si | 8 | 8 |
| S062 | Carcinoma a cellule di transizione | 59 | 16 | 72.9% | Pielonefrite | 12.0% | no | si | 8 | 8 |
| S063 | Carcinoma a cellule squamose del piano nasale | 23 | 1 | 95.7% | Carcinoma a cellule squamose del piano nasale | 100.0% | si | si | 8 | 8 |
| S064 | Carcinoma a cellule squamose, lingua | 15 | 1 | 93.3% | Carcinoma a cellule squamose, lingua | 100.0% | si | si | 8 | 8 |
| S065 | Carcinoma a cellule squamose, orecchio | 16 | 3 | 81.3% | Carcinoma a cellule squamose, orecchio | 45.5% | si | si | 2 | 2 |
| S066 | Carcinoma a cellule squamose, polmone | 48 | 1 | 97.9% | Carcinoma a cellule squamose, polmone | 100.0% | si | si | 7 | 7 |
| S067 | Cardiomiopatia dilatativa – Gatti | 120 | 11 | 90.8% | Cardiomiopatia dilatativa – Gatti | 17.6% | si | si | 8 | 8 |
| S068 | Cardiomiopatia Dilatativa: Cani | 29 | 3 | 89.7% | Cardiomiopatia Dilatativa: Cani | 46.5% | si | si | 3 | 3 |
| S069 | Cardiomiopatia ipertrofica – Gatti | 42 | 1 | 97.6% | Cardiomiopatia ipertrofica – Gatti | 100.0% | si | si | 7 | 7 |
| S070 | Cardiomiopatia ipertrofica: cani | 42 | 13 | 69.0% | Blastomicosi | 11.2% | no | si | 8 | 8 |
| S071 | Cardiomiopatia restrittiva: gatti | 120 | 42 | 65.0% | Colibacillosi | 3.4% | no | no | 8 | 8 |
| S072 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 75 | 3 | 96.0% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 35.2% | si | si | 7 | 7 |
| S073 | Carenza di cobalamina | 30 | 1 | 96.7% | Carenza di cobalamina | 100.0% | si | si | 8 | 8 |
| S074 | Carenza di fosfofruttochinasi | 110 | 11 | 90.0% | Anemia immunomediata | 12.5% | no | si | 8 | 8 |
| S075 | Chemodectoma | 89 | 3 | 96.6% | Chemodectoma | 37.8% | si | si | 5 | 5 |
| S076 | Cheratite ulcerosa | 231 | 12 | 94.8% | Ehrlichiosi e anaplasmosi | 13.3% | no | si | 8 | 8 |
| S077 | Cianosi | 51 | 5 | 90.2% | Blastomicosi | 20.8% | no | si | 7 | 7 |
| S078 | Cimurro canino | 98 | 3 | 96.9% | Cimurro canino | 40.6% | si | si | 8 | 8 |
| S079 | Cirrosi e fibrosi del fegato | 56 | 5 | 91.1% | Sindrome da colangite/colangioepatite | 32.6% | no | si | 8 | 8 |
| S080 | Cisti subaracnoidea (diverticolo aracnoideo) | 85 | 44 | 48.2% | Tumori al cervello | 2.8% | no | no | 8 | 8 |
| S081 | Citauxzoonosi | 33 | 1 | 97.0% | Citauxzoonosi | 100.0% | si | si | 8 | 8 |
| S082 | Clamidiosi: gatti | 57 | 3 | 94.7% | Micoplasmosi | 37.6% | no | si | 2 | 2 |
| S083 | Coagulopatia della malattia epatica | 18 | 2 | 88.9% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S084 | Coccidioidomicosi | 20 | 2 | 90.0% | Coccidioidomicosi | 63.9% | si | si | 4 | 4 |
| S085 | Coccidiosi | 76 | 4 | 94.7% | Coccidiosi | 48.4% | si | si | 8 | 8 |
| S086 | Colecistite e coledochite | 56 | 18 | 67.9% | Toxoplasmosi | 7.1% | no | no | 8 | 8 |
| S087 | Colibacillosi | 136 | 23 | 83.1% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 7.0% | no | si | 8 | 8 |
| S088 | Colite e proctite | 27 | 7 | 74.1% | Colite e proctite | 23.2% | si | si | 8 | 8 |
| S089 | Collasso tracheale | 33 | 1 | 97.0% | Collasso tracheale | 100.0% | si | si | 8 | 8 |
| S090 | Colle diisocianiche | 18 | 1 | 94.4% | Colle diisocianiche | 100.0% | si | si | 6 | 6 |
| S091 | Colpo di calore e ipertermia | 46 | 2 | 95.7% | Colpo di calore e ipertermia | 79.9% | si | si | 8 | 8 |
| S092 | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | 58 | 14 | 75.9% | Micoplasmosi | 11.3% | no | si | 8 | 8 |
| S093 | Condrosarcoma, seni nasali e paranasali | 23 | 3 | 87.0% | Condrosarcoma, seni nasali e paranasali | 33.5% | si | si | 5 | 5 |
| S094 | Convulsioni (convulsioni, stato epilettico) - Cani | 68 | 3 | 95.6% | Convulsioni (convulsioni, stato epilettico) - Cani | 37.6% | si | si | 8 | 8 |
| S095 | Convulsioni (convulsioni, stato epilettico) - Gatti | 64 | 2 | 96.9% | Convulsioni (convulsioni, stato epilettico) - Gatti | 65.1% | si | si | 8 | 8 |
| S096 | Criptococcosi | 80 | 5 | 93.8% | Aspergillosi, invasiva disseminata | 22.7% | no | si | 8 | 8 |
| S097 | Criptorchidismo | 43 | 3 | 93.0% | Criptorchidismo | 69.4% | si | si | 8 | 8 |
| S098 | Danno renale acuto | 83 | 19 | 77.1% | Tossicosi da cioccolato | 6.7% | no | no | 8 | 8 |
| S099 | Demodicosi | 16 | 4 | 75.0% | Piodermite | 32.7% | no | si | 3 | 3 |
| S100 | Dermatite atopica | 45 | 2 | 95.6% | Dermatite atopica | 53.5% | si | si | 4 | 4 |
| S101 | Dermatite da Malassezia | 30 | 11 | 63.3% | Pododermite | 12.8% | no | si | 7 | 7 |
| S102 | Dermatite necrolitica superficiale | 45 | 9 | 80.0% | Pododermite | 14.3% | no | no | 6 | 6 |
| S103 | Dermatofitosi | 12 | 3 | 75.0% | Dermatofitosi | 50.0% | si | si | 4 | 4 |
| S104 | Dermatosi erosive o ulcerative | 30 | 2 | 93.3% | Dermatosi erosive o ulcerative | 67.4% | si | si | 7 | 7 |
| S105 | Dermatosi indotte dal sole | 48 | 13 | 72.9% | Pododermite | 10.5% | no | no | 8 | 8 |
| S106 | Dermatosi nasali: canine | 37 | 1 | 97.3% | Dermatosi nasali: canine | 100.0% | si | si | 3 | 3 |
| S107 | Dermatosi vescicolopustolose | 30 | 4 | 86.7% | Adenocarcinoma della tiroide: cani | 26.4% | no | si | 4 | 4 |
| S108 | Dermatosi, disturbi depigmentanti | 36 | 4 | 88.9% | Piodermite | 31.8% | no | si | 3 | 3 |
| S109 | Dermatosi, esfoliativa | 44 | 10 | 77.3% | Linfoma: cani | 16.2% | no | no | 8 | 8 |
| S110 | Diabete insipido | 90 | 82 | 8.9% | Linfoma: cani | 1.8% | no | no | 8 | 8 |
| S111 | Diabete mellito con chetoacidosi | 90 | 13 | 85.6% | Epatite, suppurativa e ascesso epatico | 9.1% | no | no | 8 | 8 |
| S112 | Diabete mellito senza complicazioni: cani | 24 | 9 | 62.5% | Diabete mellito senza complicazioni: cani | 12.3% | si | si | 8 | 8 |
| S113 | Diabete mellito senza complicazioni: gatti | 22 | 2 | 90.9% | Diabete mellito senza complicazioni: gatti | 65.5% | si | si | 6 | 6 |
| S114 | Diarrea cronica - Gatti | 163 | 56 | 65.6% | Diarrea infettiva felina | 2.4% | no | no | 8 | 8 |
| S115 | Diarrea cronica—Cani | 206 | 2 | 99.0% | Linfoma: cani | 60.6% | no | si | 8 | 8 |
| S116 | Diarrea dell'intestino crasso sensibile alle fibre | 21 | 1 | 95.2% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 8 | 8 |
| S117 | Diarrea infettiva felina | 43 | 2 | 95.3% | Diarrea infettiva felina | 59.3% | si | si | 8 | 8 |
| S118 | Diarrea, reattiva agli antibiotici | 25 | 6 | 76.0% | Diarrea, reattiva agli antibiotici | 25.9% | si | si | 8 | 8 |
| S119 | Difetti palatali | 20 | 9 | 55.0% | Micoplasmosi | 13.2% | no | si | 8 | 8 |
| S120 | Difetto del setto ventricolare | 231 | 12 | 94.8% | Proteinuria | 11.7% | no | no | 8 | 8 |

## Casi critici (Top-3 miss)

### S001 - [EM] Classificazione e gestione iniziale
- Init: 110 | Final: 22 | Riduzione: 80.0%
- Top1: Ulcerazione/erosione gastroduodenale (6.5%)
- Trace: Poliuria e polidipsia=>skip (110->110, IG 0.56) | letargia=>yes (110->42, IG 1.00) | anoressia=>skip (42->42, IG 1.00) | melena=>skip (42->42, IG 0.66) | febbre=>no (42->28, IG 0.90) | convulsioni=>no (28->22, IG 0.80)

### S002 - [EM] Fisiopatologia dello shock
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S003 - [EM] Gestione dello shock emorragico
- Init: 115 | Final: 36 | Riduzione: 68.7%
- Top1: Ulcerazione/erosione gastroduodenale (3.7%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>no (46->36, IG 0.67) | convulsioni=>skip (36->36, IG 0.81)

### S004 - [EM] Meccanismi aggiuntivi dello shock
- Init: 115 | Final: 24 | Riduzione: 79.1%
- Top1: Diarrea infettiva felina (5.8%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>no (46->30, IG 0.89) | vomito=>skip (30->30, IG 0.94) | convulsioni=>no (30->24, IG 0.76)

### S005 - [EM] Sepsi e shock settico
- Init: 115 | Final: 19 | Riduzione: 83.5%
- Top1: Anemia, non rigenerativa (5.8%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>no (46->19, IG 1.00) | convulsioni=>skip (19->19, IG 0.71) | saliva=>skip (19->19, IG 0.55) | febbre=>skip (19->19, IG 0.72)

### S010 - Acidosi Metabolica
- Init: 138 | Final: 21 | Riduzione: 84.8%
- Top1: Toxoplasmosi (6.0%)
- Trace: poliuria e polidipsia=>skip (138->138, IG 0.61) | atassia=>skip (138->138, IG 0.96) | salivazione=>skip (138->138, IG 0.62) | ptialismo=>skip (138->138, IG 0.59) | febbre=>skip (138->138, IG 0.92) | letargia=>yes (138->48, IG 0.98)

### S015 - Adenocarcinoma del sacco anale
- Init: 183 | Final: 98 | Riduzione: 46.4%
- Top1: Polmonite batterica (1.6%)
- Trace: poliuria e polidipsia=>skip (183->183, IG 0.70) | diarrea=>skip (183->183, IG 0.98) | febbre=>skip (183->183, IG 0.97) | disidratazione=>skip (183->183, IG 0.86) | letargia=>yes (183->98, IG 0.97) | polidipsia=>skip (98->98, IG 0.82)

### S020 - Adenoma epatocellulare
- Init: 267 | Final: 94 | Riduzione: 64.8%
- Top1: Tumori mastocitari (1.6%)
- Trace: poliuria e polidipsia=>skip (267->267, IG 0.65) | diarrea=>skip (267->267, IG 0.97) | anoressia=>yes (267->94, IG 0.98) | disidratazione=>skip (94->94, IG 0.92) | salivazione=>skip (94->94, IG 0.56) | polidipsia=>skip (94->94, IG 0.82)

### S021 - Aggressione verso gli esseri umani: gatti
- Init: 77 | Final: 23 | Riduzione: 70.1%
- Top1: Toxoplasmosi (5.6%)
- Trace: salivazione=>skip (77->77, IG 0.73) | ptialismo=>skip (77->77, IG 0.73) | poliuria e polidipsia=>skip (77->77, IG 0.53) | convulsioni=>skip (77->77, IG 0.96) | saliva=>skip (77->77, IG 0.70) | febbre=>skip (77->77, IG 1.00)

### S025 - Alopecia—Gatti
- Init: 34 | Final: 9 | Riduzione: 73.5%
- Top1: Pododermite (13.7%)
- Trace: squame=>yes (34->13, IG 0.99) | foruncolosi=>skip (13->13, IG 0.85) | stomatite=>skip (13->13, IG 0.92) | alopecia=>yes (13->9, IG 0.86) | congiuntiva=>skip (9->9, IG 0.76) | edema=>skip (9->9, IG 0.90)

### S026 - Amiloide epatica
- Init: 200 | Final: 45 | Riduzione: 77.5%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (2.8%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>skip (200->200, IG 0.99) | letargia=>skip (200->200, IG 0.99) | febbre=>yes (200->51, IG 0.89) | disidratazione=>skip (51->51, IG 0.99) | convulsioni=>skip (51->51, IG 0.86)

### S029 - Anemia da malattia renale cronica
- Init: 90 | Final: 13 | Riduzione: 85.6%
- Top1: Epatite, suppurativa e ascesso epatico (9.1%)
- Trace: poliuria e polidipsia=>skip (90->90, IG 0.58) | polifagia=>skip (90->90, IG 0.65) | diarrea=>skip (90->90, IG 0.97) | anoressia=>yes (90->39, IG 1.00) | ittero=>skip (39->39, IG 0.90) | epatomegalia=>skip (39->39, IG 0.73)

### S033 - Anemia, non rigenerativa
- Init: 115 | Final: 35 | Riduzione: 69.6%
- Top1: Diarrea infettiva felina (3.7%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S038 - Ansia da viaggio in macchina: cani e gatti
- Init: 302 | Final: 10 | Riduzione: 96.7%
- Top1: Ascite (13.6%)
- Trace: poliuria e polidipsia=>skip (302->302, IG 0.66) | diarrea=>no (302->190, IG 0.99) | salivazione=>skip (190->190, IG 0.53) | anoressia=>yes (190->44, IG 0.90) | poliuria=>skip (44->44, IG 0.81) | polidipsia=>skip (44->44, IG 0.81)

### S041 - Arresto atriale
- Init: 47 | Final: 11 | Riduzione: 76.6%
- Top1: Ritenzione urinaria, Funzionale (11.3%)
- Trace: tosse=>skip (47->47, IG 0.93) | dispnea=>skip (47->47, IG 0.88) | epatomegalia=>skip (47->47, IG 0.53) | letargia=>yes (47->11, IG 0.83) | distensione=>skip (11->11, IG 0.87) | atassia=>skip (11->11, IG 0.96)

### S044 - Ascesso
- Init: 178 | Final: 61 | Riduzione: 65.7%
- Top1: Colibacillosi (2.2%)
- Trace: anoressia=>yes (178->76, IG 1.00) | Poliuria e polidipsia=>skip (76->76, IG 0.67) | disidratazione=>skip (76->76, IG 0.98) | diarrea=>skip (76->76, IG 1.00) | ittero=>skip (76->76, IG 0.73) | dispnea=>skip (76->76, IG 0.82)

### S052 - Blocco atrioventricolare di primo grado
- Init: 200 | Final: 76 | Riduzione: 62.0%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (1.7%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.73) | febbre=>skip (77->77, IG 1.00) | polidipsia=>skip (77->77, IG 0.82)

### S057 - Bronchiectasie
- Init: 107 | Final: 18 | Riduzione: 83.2%
- Top1: Tachicardia sinusale (7.1%)
- Trace: dispnea=>yes (107->46, IG 1.00) | sincope=>skip (46->46, IG 0.86) | febbre=>yes (46->18, IG 0.96) | congiuntiva=>skip (18->18, IG 0.95) | starnuti=>skip (18->18, IG 0.89) | zoppia=>skip (18->18, IG 0.89)

### S060 - Campilobatteriosi
- Init: 200 | Final: 28 | Riduzione: 86.0%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (4.6%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.73) | febbre=>yes (77->38, IG 1.00) | polidipsia=>skip (38->38, IG 0.75)

### S071 - Cardiomiopatia restrittiva: gatti
- Init: 120 | Final: 42 | Riduzione: 65.0%
- Top1: Colibacillosi (3.4%)
- Trace: poliuria e polidipsia=>skip (120->120, IG 0.87) | poliuria=>skip (120->120, IG 0.83) | polidipsia=>skip (120->120, IG 0.82) | anoressia=>yes (120->53, IG 1.00) | febbre=>skip (53->53, IG 0.99) | diarrea=>skip (53->53, IG 1.00)
