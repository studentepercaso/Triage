# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-06-11T14:54:32.647Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi benchmark: `tmp_benchmark_cases_final_20260611.json`
- Casi valutati: **120**
- Top-1 accuracy: **55.0%**
- Top-3 accuracy: **77.5%**
- Riduzione media candidati: **84.2%**
- Riduzione mediana candidati: **89.4%**
- Domande medie per caso: **7.13**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | [EM] Classificazione e gestione iniziale | 110 | 31 | 71.8% | Ulcerazione/erosione gastroduodenale | 4.1% | no | no | 8 | 8 |
| S002 | [EM] Fisiopatologia dello shock | 115 | 36 | 68.7% | Ulcerazione/erosione gastroduodenale | 3.7% | no | no | 8 | 8 |
| S003 | [EM] Gestione dello shock emorragico | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S004 | [EM] Meccanismi aggiuntivi dello shock | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S005 | [EM] Sepsi e shock settico | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S006 | 1\| DDC | 79 | 1 | 98.7% | 1\| DDC | 100.0% | si | si | 8 | 8 |
| S007 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 125 | 19 | 84.8% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 8.4% | si | si | 8 | 8 |
| S008 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 120 | 7 | 94.2% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 41.2% | si | si | 8 | 8 |
| S009 | Acari dell'orecchio | 30 | 15 | 50.0% | Pododermite | 9.7% | no | si | 8 | 8 |
| S010 | Acidosi Metabolica | 138 | 20 | 85.5% | Toxoplasmosi | 6.0% | no | no | 8 | 8 |
| S011 | Acne: gatti | 14 | 7 | 50.0% | Piodermite | 19.3% | no | si | 3 | 3 |
| S012 | Acquisita la Manovra Portosistemica | 139 | 23 | 83.5% | Acquisita la Manovra Portosistemica | 7.9% | si | si | 8 | 8 |
| S013 | Addome acuto | 43 | 2 | 95.3% | Addome acuto | 58.8% | si | si | 8 | 8 |
| S014 | Adenite sebacea, granulomatosa | 12 | 2 | 83.3% | Adenite sebacea, granulomatosa | 59.9% | si | si | 4 | 4 |
| S015 | Adenocarcinoma del sacco anale | 183 | 98 | 46.4% | Polmonite batterica | 1.6% | no | no | 8 | 8 |
| S016 | Adenocarcinoma della tiroide: cani | 24 | 2 | 91.7% | Adenocarcinoma della tiroide: cani | 57.2% | si | si | 6 | 6 |
| S017 | Adenocarcinoma nasale | 20 | 1 | 95.0% | Adenocarcinoma nasale | 100.0% | si | si | 3 | 3 |
| S018 | Adenocarcinoma renale | 68 | 3 | 95.6% | Febbre maculosa delle Montagne Rocciose | 35.7% | no | si | 8 | 8 |
| S019 | Adenocarcinoma, Pancreas | 50 | 5 | 90.0% | Adenocarcinoma, Pancreas | 32.1% | si | si | 7 | 7 |
| S020 | Adenoma epatocellulare | 290 | 69 | 76.2% | Tumori mastocitari | 2.2% | no | no | 8 | 8 |
| S021 | Aggressione verso gli esseri umani: gatti | 77 | 23 | 70.1% | Toxoplasmosi | 5.6% | no | no | 8 | 8 |
| S022 | Aggressione verso persone familiari: cani | 25 | 2 | 92.0% | Aggressione verso persone familiari: cani | 51.4% | si | si | 8 | 8 |
| S023 | Alopecia non infiammatoria: cani | 38 | 5 | 86.8% | Alopecia non infiammatoria: cani | 25.4% | si | si | 8 | 8 |
| S024 | Alopecia paraneoplastica felina | 41 | 15 | 63.4% | Alopecia paraneoplastica felina | 9.9% | si | si | 8 | 8 |
| S025 | Alopecia—Gatti | 34 | 7 | 79.4% | Pododermite | 17.5% | no | si | 5 | 5 |
| S026 | Amiloide epatica | 200 | 45 | 77.5% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 2.8% | no | no | 8 | 8 |
| S027 | Amiloidosi | 52 | 7 | 86.5% | Epatite, suppurativa e ascesso epatico | 16.1% | no | si | 8 | 8 |
| S028 | Anafilassi | 34 | 1 | 97.1% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S029 | Anemia da malattia renale cronica | 90 | 12 | 86.7% | Mucocele della cistifellea | 10.4% | no | no | 8 | 8 |
| S030 | Anemia immunomediata | 52 | 1 | 98.1% | Anemia immunomediata | 100.0% | si | si | 5 | 5 |
| S031 | Anemia, aplastica | 46 | 3 | 93.5% | Anemia, aplastica | 37.8% | si | si | 6 | 6 |
| S032 | Anemia, carenza di ferro | 27 | 2 | 92.6% | Anemia, carenza di ferro | 55.7% | si | si | 5 | 5 |
| S033 | Anemia, non rigenerativa | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S034 | Anemia, rigenerativa | 40 | 5 | 87.5% | Leptospirosi | 25.6% | no | si | 8 | 8 |
| S035 | Anfetamine e tossicosi da farmaci ADD/ADHD | 80 | 4 | 95.0% | Tossicosi da antidepressivi: SSRI e SNRI | 29.8% | no | si | 5 | 5 |
| S036 | Anomalia vascolare portosistemica, congenita | 74 | 1 | 98.6% | Anomalia vascolare portosistemica, congenita | 100.0% | si | si | 8 | 8 |
| S037 | Anomalie oculari congenite | 68 | 1 | 98.5% | Anomalie oculari congenite | 100.0% | si | si | 8 | 8 |
| S038 | Ansia da viaggio in macchina: cani e gatti | 302 | 22 | 92.7% | Ascite | 5.7% | no | no | 8 | 8 |
| S039 | Ansimare e Tachipnea | 38 | 1 | 97.4% | Ansimare e Tachipnea | 100.0% | si | si | 5 | 5 |
| S040 | Appestare | 85 | 4 | 95.3% | Appestare | 47.7% | si | si | 8 | 8 |
| S041 | Arresto atriale | 47 | 11 | 76.6% | Ritenzione urinaria, Funzionale | 11.3% | no | no | 8 | 8 |
| S042 | Arresto sinusale e blocco senoatriale | 47 | 5 | 89.4% | Tachicardia sinusale | 32.9% | no | si | 8 | 8 |
| S043 | Artrite, settico | 58 | 2 | 96.6% | Aspergillosi, invasiva disseminata | 50.9% | no | si | 8 | 8 |
| S044 | Ascesso | 178 | 61 | 65.7% | Colibacillosi | 2.2% | no | no | 8 | 8 |
| S045 | Ascite | 85 | 7 | 91.8% | Proteinuria | 17.2% | no | si | 8 | 8 |
| S046 | Asma, bronchite – Gatti | 25 | 1 | 96.0% | Asma, bronchite – Gatti | 100.0% | si | si | 7 | 7 |
| S047 | Aspergillosi, invasiva disseminata | 85 | 1 | 98.8% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 8 | 8 |
| S048 | Azotemia e Uremia | 90 | 13 | 85.6% | Epatite, suppurativa e ascesso epatico | 9.1% | no | no | 8 | 8 |
| S049 | Bartonellosi | 20 | 3 | 85.0% | Bartonellosi | 44.4% | si | si | 6 | 6 |
| S050 | Blastomicosi | 45 | 1 | 97.8% | Blastomicosi | 100.0% | si | si | 8 | 8 |
| S051 | Blefarite | 42 | 2 | 95.2% | Blefarite | 61.8% | si | si | 3 | 3 |
| S052 | Blocco atrioventricolare di primo grado | 200 | 76 | 62.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 1.7% | no | no | 8 | 8 |
| S053 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 51 | 1 | 98.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 100.0% | si | si | 8 | 8 |
| S054 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 51 | 1 | 98.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 100.0% | si | si | 8 | 8 |
| S055 | Botulismo | 80 | 17 | 78.8% | Rabbia | 7.6% | no | si | 8 | 8 |
| S056 | Bradicardia sinusale | 47 | 5 | 89.4% | Bradicardia sinusale | 27.4% | si | si | 8 | 8 |
| S057 | Bronchiectasie | 107 | 13 | 87.9% | Tachicardia sinusale | 10.2% | no | no | 8 | 8 |
| S058 | Bronchite cronica | 44 | 4 | 90.9% | Bronchite cronica | 31.7% | si | si | 8 | 8 |
| S059 | Brucellosi | 72 | 19 | 73.6% | Brucellosi | 9.0% | si | si | 8 | 8 |
| S060 | Campilobatteriosi | 200 | 37 | 81.5% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 3.5% | no | no | 8 | 8 |
| S061 | Carcinoide e sindrome carcinoide | 46 | 9 | 80.4% | Epatopatia associata al rame | 20.0% | no | si | 8 | 8 |
| S062 | Carcinoma a cellule di transizione | 67 | 28 | 58.2% | Pielonefrite | 11.7% | no | si | 8 | 8 |
| S063 | Carcinoma a cellule squamose del piano nasale | 26 | 2 | 92.3% | Carcinoma a cellule squamose del piano nasale | 57.5% | si | si | 8 | 8 |
| S064 | Carcinoma a cellule squamose, lingua | 19 | 2 | 89.5% | Carcinoma a cellule squamose, lingua | 69.5% | si | si | 8 | 8 |
| S065 | Carcinoma a cellule squamose, orecchio | 20 | 3 | 85.0% | Carcinoma a cellule squamose, orecchio | 45.5% | si | si | 2 | 2 |
| S066 | Carcinoma a cellule squamose, polmone | 52 | 2 | 96.2% | Carcinoma a cellule squamose, polmone | 59.7% | si | si | 8 | 8 |
| S067 | Cardiomiopatia dilatativa – Gatti | 120 | 11 | 90.8% | Cardiomiopatia dilatativa – Gatti | 17.6% | si | si | 8 | 8 |
| S068 | Cardiomiopatia Dilatativa: Cani | 32 | 4 | 87.5% | Cardiomiopatia Dilatativa: Cani | 35.0% | si | si | 4 | 4 |
| S069 | Cardiomiopatia ipertrofica – Gatti | 42 | 1 | 97.6% | Cardiomiopatia ipertrofica – Gatti | 100.0% | si | si | 7 | 7 |
| S070 | Cardiomiopatia ipertrofica: cani | 44 | 13 | 70.5% | Blastomicosi | 11.2% | no | si | 8 | 8 |
| S071 | Cardiomiopatia restrittiva: gatti | 120 | 53 | 55.8% | Colibacillosi | 2.8% | no | no | 8 | 8 |
| S072 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 84 | 2 | 97.6% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 78.0% | si | si | 8 | 8 |
| S073 | Carenza di cobalamina | 30 | 1 | 96.7% | Carenza di cobalamina | 100.0% | si | si | 7 | 7 |
| S074 | Carenza di fosfofruttochinasi | 110 | 14 | 87.3% | Anemia immunomediata | 9.4% | no | si | 8 | 8 |
| S075 | Chemodectoma | 98 | 4 | 95.9% | Chemodectoma | 30.1% | si | si | 8 | 8 |
| S076 | Cheratite ulcerosa | 231 | 5 | 97.8% | Cheratite ulcerosa | 27.8% | si | si | 8 | 8 |
| S077 | Cianosi | 51 | 5 | 90.2% | Blastomicosi | 20.8% | no | si | 7 | 7 |
| S078 | Cimurro canino | 98 | 5 | 94.9% | Infezioni da coronavirus canino | 25.5% | no | si | 8 | 8 |
| S079 | Cirrosi e fibrosi del fegato | 56 | 1 | 98.2% | Cirrosi e fibrosi del fegato | 100.0% | si | si | 8 | 8 |
| S080 | Cisti subaracnoidea (diverticolo aracnoideo) | 85 | 29 | 65.9% | Tumori al cervello | 4.3% | no | si | 8 | 8 |
| S081 | Citauxzoonosi | 33 | 1 | 97.0% | Citauxzoonosi | 100.0% | si | si | 8 | 8 |
| S082 | Clamidiosi: gatti | 57 | 3 | 94.7% | Micoplasmosi | 37.6% | no | si | 2 | 2 |
| S083 | Coagulopatia della malattia epatica | 18 | 2 | 88.9% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S084 | Coccidioidomicosi | 20 | 2 | 90.0% | Coccidioidomicosi | 63.9% | si | si | 4 | 4 |
| S085 | Coccidiosi | 76 | 4 | 94.7% | Coccidiosi | 48.4% | si | si | 8 | 8 |
| S086 | Colecistite e coledochite | 56 | 7 | 87.5% | Colecistite e coledochite | 28.4% | si | si | 8 | 8 |
| S087 | Colibacillosi | 139 | 25 | 82.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 6.5% | no | si | 8 | 8 |
| S088 | Colite e proctite | 27 | 7 | 74.1% | Colite e proctite | 23.2% | si | si | 8 | 8 |
| S089 | Collasso tracheale | 36 | 1 | 97.2% | Collasso tracheale | 100.0% | si | si | 8 | 8 |
| S090 | Colle diisocianiche | 18 | 1 | 94.4% | Colle diisocianiche | 100.0% | si | si | 6 | 6 |
| S091 | Colpo di calore e ipertermia | 46 | 2 | 95.7% | Colpo di calore e ipertermia | 79.9% | si | si | 8 | 8 |
| S092 | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | 58 | 11 | 81.0% | Micoplasmosi | 16.6% | no | si | 8 | 8 |
| S093 | Condrosarcoma, seni nasali e paranasali | 26 | 6 | 76.9% | Condrosarcoma, seni nasali e paranasali | 20.7% | si | si | 8 | 8 |
| S094 | Convulsioni (convulsioni, stato epilettico) - Cani | 75 | 4 | 94.7% | Convulsioni (convulsioni, stato epilettico) - Cani | 31.3% | si | si | 8 | 8 |
| S095 | Convulsioni (convulsioni, stato epilettico) - Gatti | 71 | 4 | 94.4% | Convulsioni (convulsioni, stato epilettico) - Gatti | 31.3% | si | si | 8 | 8 |
| S096 | Criptococcosi | 81 | 4 | 95.1% | Polmonite, funghi | 28.2% | no | si | 8 | 8 |
| S097 | Criptorchidismo | 43 | 4 | 90.7% | Criptorchidismo | 56.0% | si | si | 8 | 8 |
| S098 | Danno renale acuto | 83 | 19 | 77.1% | Tossicosi da cioccolato | 6.7% | no | no | 8 | 8 |
| S099 | Demodicosi | 16 | 4 | 75.0% | Piodermite | 32.7% | no | si | 3 | 3 |
| S100 | Dermatite atopica | 45 | 1 | 97.8% | Dermatite atopica | 100.0% | si | si | 4 | 4 |
| S101 | Dermatite da Malassezia | 30 | 11 | 63.3% | Pododermite | 12.8% | no | si | 7 | 7 |
| S102 | Dermatite necrolitica superficiale | 45 | 9 | 80.0% | Pododermite | 14.3% | no | no | 6 | 6 |
| S103 | Dermatofitosi | 12 | 3 | 75.0% | Dermatofitosi | 50.0% | si | si | 4 | 4 |
| S104 | Dermatosi erosive o ulcerative | 30 | 2 | 93.3% | Dermatosi erosive o ulcerative | 67.4% | si | si | 7 | 7 |
| S105 | Dermatosi indotte dal sole | 48 | 15 | 68.8% | Pododermite | 9.2% | no | no | 8 | 8 |
| S106 | Dermatosi nasali: canine | 40 | 1 | 97.5% | Dermatosi nasali: canine | 100.0% | si | si | 4 | 4 |
| S107 | Dermatosi vescicolopustolose | 30 | 4 | 86.7% | Adenocarcinoma della tiroide: cani | 26.4% | no | si | 4 | 4 |
| S108 | Dermatosi, disturbi depigmentanti | 41 | 3 | 92.7% | Dermatosi, disturbi depigmentanti | 67.1% | si | si | 8 | 8 |
| S109 | Dermatosi, esfoliativa | 45 | 16 | 64.4% | Dermatite atopica | 10.0% | no | si | 8 | 8 |
| S110 | Diabete insipido | 90 | 82 | 8.9% | Linfoma: cani | 1.8% | no | no | 8 | 8 |
| S111 | Diabete mellito con chetoacidosi | 90 | 4 | 95.6% | Tossicosi da glicole etilenico | 25.9% | no | no | 7 | 7 |
| S112 | Diabete mellito senza complicazioni: cani | 24 | 9 | 62.5% | Diabete mellito senza complicazioni: cani | 12.3% | si | si | 8 | 8 |
| S113 | Diabete mellito senza complicazioni: gatti | 22 | 2 | 90.9% | Diabete mellito senza complicazioni: gatti | 65.5% | si | si | 6 | 6 |
| S114 | Diarrea cronica - Gatti | 163 | 56 | 65.6% | Diarrea infettiva felina | 2.4% | no | no | 8 | 8 |
| S115 | Diarrea cronica—Cani | 206 | 1 | 99.5% | Diarrea cronica—Cani | 100.0% | si | si | 8 | 8 |
| S116 | Diarrea dell'intestino crasso sensibile alle fibre | 25 | 1 | 96.0% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 7 | 7 |
| S117 | Diarrea infettiva felina | 43 | 1 | 97.7% | Diarrea infettiva felina | 100.0% | si | si | 8 | 8 |
| S118 | Diarrea, reattiva agli antibiotici | 25 | 3 | 88.0% | Diarrea, reattiva agli antibiotici | 55.9% | si | si | 6 | 6 |
| S119 | Difetti palatali | 20 | 9 | 55.0% | Micoplasmosi | 13.2% | no | si | 8 | 8 |
| S120 | Difetto del setto ventricolare | 231 | 27 | 88.3% | Glomerulonefrite | 5.8% | no | no | 8 | 8 |

## Casi critici (Top-3 miss)

### S001 - [EM] Classificazione e gestione iniziale
- Init: 110 | Final: 31 | Riduzione: 71.8%
- Top1: Ulcerazione/erosione gastroduodenale (4.1%)
- Trace: Poliuria e polidipsia=>skip (110->110, IG 0.56) | letargia=>yes (110->42, IG 1.00) | anoressia=>skip (42->42, IG 1.00) | melena=>skip (42->42, IG 0.66) | febbre=>skip (42->42, IG 0.90) | polidipsia=>no (42->31, IG 0.72)

### S002 - [EM] Fisiopatologia dello shock
- Init: 115 | Final: 36 | Riduzione: 68.7%
- Top1: Ulcerazione/erosione gastroduodenale (3.7%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>no (46->36, IG 0.67) | convulsioni=>skip (36->36, IG 0.81)

### S003 - [EM] Gestione dello shock emorragico
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S004 - [EM] Meccanismi aggiuntivi dello shock
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S005 - [EM] Sepsi e shock settico
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S010 - Acidosi Metabolica
- Init: 138 | Final: 20 | Riduzione: 85.5%
- Top1: Toxoplasmosi (6.0%)
- Trace: poliuria e polidipsia=>skip (138->138, IG 0.61) | atassia=>skip (138->138, IG 0.96) | febbre=>skip (138->138, IG 0.92) | letargia=>yes (138->48, IG 0.98) | polidipsia=>skip (48->48, IG 0.87) | dispnea=>skip (48->48, IG 0.91)

### S015 - Adenocarcinoma del sacco anale
- Init: 183 | Final: 98 | Riduzione: 46.4%
- Top1: Polmonite batterica (1.6%)
- Trace: poliuria e polidipsia=>skip (183->183, IG 0.70) | diarrea=>skip (183->183, IG 0.98) | febbre=>skip (183->183, IG 0.97) | disidratazione=>skip (183->183, IG 0.86) | letargia=>yes (183->98, IG 0.97) | polidipsia=>skip (98->98, IG 0.82)

### S020 - Adenoma epatocellulare
- Init: 290 | Final: 69 | Riduzione: 76.2%
- Top1: Tumori mastocitari (2.2%)
- Trace: poliuria e polidipsia=>skip (290->290, IG 0.68) | diarrea=>skip (290->290, IG 0.98) | anoressia=>yes (290->113, IG 1.00) | disidratazione=>skip (113->113, IG 0.90) | polidipsia=>skip (113->113, IG 0.83) | poliuria=>skip (113->113, IG 0.82)

### S021 - Aggressione verso gli esseri umani: gatti
- Init: 77 | Final: 23 | Riduzione: 70.1%
- Top1: Toxoplasmosi (5.6%)
- Trace: poliuria e polidipsia=>skip (77->77, IG 0.53) | convulsioni=>skip (77->77, IG 0.96) | febbre=>skip (77->77, IG 1.00) | saliva=>skip (77->77, IG 0.73) | letargia=>skip (77->77, IG 1.00) | anoressia=>skip (77->77, IG 0.95)

### S026 - Amiloide epatica
- Init: 200 | Final: 45 | Riduzione: 77.5%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (2.8%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>skip (200->200, IG 0.99) | letargia=>skip (200->200, IG 0.99) | febbre=>yes (200->51, IG 0.89) | disidratazione=>skip (51->51, IG 0.99) | convulsioni=>skip (51->51, IG 0.87)

### S029 - Anemia da malattia renale cronica
- Init: 90 | Final: 12 | Riduzione: 86.7%
- Top1: Mucocele della cistifellea (10.4%)
- Trace: poliuria e polidipsia=>skip (90->90, IG 0.58) | polifagia=>skip (90->90, IG 0.65) | diarrea=>skip (90->90, IG 0.97) | anoressia=>yes (90->39, IG 1.00) | ittero=>skip (39->39, IG 0.90) | epatomegalia=>no (39->31, IG 0.73)

### S033 - Anemia, non rigenerativa
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | anoressia=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67) | melena=>skip (46->46, IG 0.62)

### S038 - Ansia da viaggio in macchina: cani e gatti
- Init: 302 | Final: 22 | Riduzione: 92.7%
- Top1: Ascite (5.7%)
- Trace: poliuria e polidipsia=>skip (302->302, IG 0.66) | diarrea=>skip (302->302, IG 0.99) | anoressia=>yes (302->117, IG 0.99) | disidratazione=>skip (117->117, IG 0.92) | febbre=>skip (117->117, IG 0.97) | polidipsia=>skip (117->117, IG 0.81)

### S041 - Arresto atriale
- Init: 47 | Final: 11 | Riduzione: 76.6%
- Top1: Ritenzione urinaria, Funzionale (11.3%)
- Trace: tosse=>skip (47->47, IG 0.93) | dispnea=>skip (47->47, IG 0.88) | epatomegalia=>skip (47->47, IG 0.53) | letargia=>yes (47->11, IG 0.83) | distensione=>skip (11->11, IG 0.87) | atassia=>skip (11->11, IG 0.96)

### S044 - Ascesso
- Init: 178 | Final: 61 | Riduzione: 65.7%
- Top1: Colibacillosi (2.2%)
- Trace: anoressia=>yes (178->76, IG 1.00) | Poliuria e polidipsia=>skip (76->76, IG 0.67) | disidratazione=>skip (76->76, IG 0.98) | diarrea=>skip (76->76, IG 1.00) | ittero=>skip (76->76, IG 0.73) | dispnea=>skip (76->76, IG 0.82)

### S048 - Azotemia e Uremia
- Init: 90 | Final: 13 | Riduzione: 85.6%
- Top1: Epatite, suppurativa e ascesso epatico (9.1%)
- Trace: poliuria e polidipsia=>skip (90->90, IG 0.58) | polifagia=>skip (90->90, IG 0.65) | diarrea=>skip (90->90, IG 0.97) | anoressia=>yes (90->39, IG 1.00) | ittero=>skip (39->39, IG 0.90) | epatomegalia=>skip (39->39, IG 0.73)

### S052 - Blocco atrioventricolare di primo grado
- Init: 200 | Final: 76 | Riduzione: 62.0%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (1.7%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.73) | febbre=>skip (77->77, IG 1.00) | polidipsia=>skip (77->77, IG 0.82)

### S057 - Bronchiectasie
- Init: 107 | Final: 13 | Riduzione: 87.9%
- Top1: Tachicardia sinusale (10.2%)
- Trace: dispnea=>yes (107->46, IG 1.00) | sincope=>skip (46->46, IG 0.86) | febbre=>yes (46->18, IG 0.96) | congiuntiva=>skip (18->18, IG 0.95) | starnuti=>skip (18->18, IG 0.89) | zoppia=>no (18->13, IG 0.89)

### S060 - Campilobatteriosi
- Init: 200 | Final: 37 | Riduzione: 81.5%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (3.5%)
- Trace: Poliuria e polidipsia=>skip (200->200, IG 0.70) | anoressia=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.73) | febbre=>yes (77->38, IG 1.00) | polidipsia=>skip (38->38, IG 0.75)

### S071 - Cardiomiopatia restrittiva: gatti
- Init: 120 | Final: 53 | Riduzione: 55.8%
- Top1: Colibacillosi (2.8%)
- Trace: poliuria e polidipsia=>skip (120->120, IG 0.87) | poliuria=>skip (120->120, IG 0.83) | polidipsia=>skip (120->120, IG 0.82) | anoressia=>yes (120->53, IG 1.00) | febbre=>skip (53->53, IG 0.99) | diarrea=>skip (53->53, IG 1.00)
