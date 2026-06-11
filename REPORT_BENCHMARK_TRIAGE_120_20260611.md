# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-06-11T13:32:12.646Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi benchmark: `tmp_benchmark_cases_20260611.json`
- Casi valutati: **120**
- Top-1 accuracy: **51.7%**
- Top-3 accuracy: **75.0%**
- Riduzione media candidati: **84.1%**
- Riduzione mediana candidati: **89.6%**
- Domande medie per caso: **7.17**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | [EM] Classificazione e gestione iniziale | 110 | 22 | 80.0% | Ulcerazione/erosione gastroduodenale | 6.5% | no | no | 8 | 8 |
| S002 | [EM] Fisiopatologia dello shock | 115 | 36 | 68.7% | Ulcerazione/erosione gastroduodenale | 3.7% | no | no | 8 | 8 |
| S003 | [EM] Gestione dello shock emorragico | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S004 | [EM] Meccanismi aggiuntivi dello shock | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S005 | [EM] Sepsi e shock settico | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S006 | 1\| DDC | 79 | 6 | 92.4% | Epatite, suppurativa e ascesso epatico | 26.4% | no | si | 8 | 8 |
| S007 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 125 | 20 | 84.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 7.9% | si | si | 8 | 8 |
| S008 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 120 | 7 | 94.2% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 40.5% | si | si | 8 | 8 |
| S009 | Acari dell'orecchio | 30 | 12 | 60.0% | Acari dell'orecchio | 13.1% | si | si | 8 | 8 |
| S010 | Acidosi Metabolica | 138 | 14 | 89.9% | Toxoplasmosi | 8.8% | no | no | 8 | 8 |
| S011 | Acne: gatti | 14 | 7 | 50.0% | Piodermite | 19.3% | no | si | 3 | 3 |
| S012 | Acquisita la Manovra Portosistemica | 139 | 32 | 77.0% | Sindrome da colangite/colangioepatite | 7.5% | no | si | 8 | 8 |
| S013 | Addome acuto | 43 | 19 | 55.8% | Gastroenterite eosinofila | 9.3% | no | no | 8 | 8 |
| S014 | Adenite sebacea, granulomatosa | 12 | 2 | 83.3% | Adenite sebacea, granulomatosa | 59.9% | si | si | 4 | 4 |
| S015 | Adenocarcinoma del sacco anale | 217 | 114 | 47.5% | Peritonite Infettiva Felina (FIP) | 1.8% | no | no | 8 | 8 |
| S016 | Adenocarcinoma della tiroide: cani | 25 | 1 | 96.0% | Adenocarcinoma della tiroide: cani | 100.0% | si | si | 5 | 5 |
| S017 | Adenocarcinoma nasale | 20 | 1 | 95.0% | Adenocarcinoma nasale | 100.0% | si | si | 4 | 4 |
| S018 | Adenocarcinoma renale | 68 | 3 | 95.6% | Adenocarcinoma renale | 48.5% | si | si | 6 | 6 |
| S019 | Adenocarcinoma, Pancreas | 50 | 5 | 90.0% | Adenocarcinoma, Pancreas | 32.9% | si | si | 8 | 8 |
| S020 | Adenoma epatocellulare | 302 | 117 | 61.3% | Epatite cronica | 2.0% | no | no | 8 | 8 |
| S021 | Aggressione verso gli esseri umani: gatti | 77 | 6 | 92.2% | Aggressione verso gli esseri umani: gatti | 27.9% | si | si | 8 | 8 |
| S022 | Aggressione verso persone familiari: cani | 25 | 2 | 92.0% | Insulinoma | 58.0% | no | si | 8 | 8 |
| S023 | Alopecia non infiammatoria: cani | 40 | 5 | 87.5% | Alopecia non infiammatoria: cani | 30.8% | si | si | 8 | 8 |
| S024 | Alopecia paraneoplastica felina | 42 | 16 | 61.9% | Alopecia paraneoplastica felina | 9.2% | si | si | 8 | 8 |
| S025 | Alopecia—Gatti | 42 | 5 | 88.1% | Pododermite | 22.6% | no | no | 4 | 4 |
| S026 | Amiloide epatica | 200 | 45 | 77.5% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 2.8% | no | no | 8 | 8 |
| S027 | Amiloidosi | 56 | 7 | 87.5% | Epatite, suppurativa e ascesso epatico | 16.1% | no | si | 8 | 8 |
| S028 | Anafilassi | 34 | 1 | 97.1% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S029 | Anemia da malattia renale cronica | 90 | 15 | 83.3% | Epatite, suppurativa e ascesso epatico | 7.8% | no | no | 8 | 8 |
| S030 | Anemia immunomediata | 56 | 1 | 98.2% | Anemia immunomediata | 100.0% | si | si | 7 | 7 |
| S031 | Anemia, aplastica | 46 | 3 | 93.5% | Anemia, aplastica | 37.8% | si | si | 7 | 7 |
| S032 | Anemia, carenza di ferro | 27 | 3 | 88.9% | Anemia, carenza di ferro | 38.4% | si | si | 5 | 5 |
| S033 | Anemia, non rigenerativa | 115 | 46 | 60.0% | Diarrea infettiva felina | 3.0% | no | no | 8 | 8 |
| S034 | Anemia, rigenerativa | 40 | 5 | 87.5% | Leptospirosi | 25.6% | no | si | 8 | 8 |
| S035 | Anfetamine e tossicosi da farmaci ADD/ADHD | 73 | 3 | 95.9% | Anfetamine e tossicosi da farmaci ADD/ADHD | 47.9% | si | si | 8 | 8 |
| S036 | Anomalia vascolare portosistemica, congenita | 76 | 12 | 84.2% | Malattia idiopatica delle basse vie urinarie feline | 12.4% | no | no | 8 | 8 |
| S037 | Anomalie oculari congenite | 68 | 1 | 98.5% | Anomalie oculari congenite | 100.0% | si | si | 8 | 8 |
| S038 | Ansia da viaggio in macchina: cani e gatti | 302 | 22 | 92.7% | Linfoma: cani | 9.9% | no | si | 8 | 8 |
| S039 | Ansimare e Tachipnea | 38 | 1 | 97.4% | Ansimare e Tachipnea | 100.0% | si | si | 8 | 8 |
| S040 | Appestare | 85 | 5 | 94.1% | Appestare | 36.1% | si | si | 8 | 8 |
| S041 | Arresto atriale | 47 | 6 | 87.2% | Ritenzione urinaria, Funzionale | 19.1% | no | no | 8 | 8 |
| S042 | Arresto sinusale e blocco senoatriale | 47 | 5 | 89.4% | Tachicardia sinusale | 32.9% | no | si | 8 | 8 |
| S043 | Artrite, settico | 58 | 2 | 96.6% | Aspergillosi, invasiva disseminata | 60.2% | no | si | 8 | 8 |
| S044 | Ascesso | 178 | 61 | 65.7% | Linfoma: cani | 2.7% | no | no | 8 | 8 |
| S045 | Ascite | 85 | 7 | 91.8% | Proteinuria | 17.2% | no | si | 8 | 8 |
| S046 | Asma, bronchite – Gatti | 25 | 2 | 92.0% | Asma, bronchite – Gatti | 61.4% | si | si | 8 | 8 |
| S047 | Aspergillosi, invasiva disseminata | 184 | 1 | 99.5% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 8 | 8 |
| S048 | Azotemia e Uremia | 90 | 15 | 83.3% | Epatite, suppurativa e ascesso epatico | 7.8% | no | no | 8 | 8 |
| S049 | Bartonellosi | 20 | 3 | 85.0% | Bartonellosi | 44.4% | si | si | 7 | 7 |
| S050 | Blastomicosi | 45 | 1 | 97.8% | Blastomicosi | 100.0% | si | si | 8 | 8 |
| S051 | Blefarite | 42 | 2 | 95.2% | Blefarite | 61.8% | si | si | 3 | 3 |
| S052 | Blocco atrioventricolare di primo grado | 200 | 76 | 62.0% | Diarrea, reattiva agli antibiotici | 2.1% | no | no | 8 | 8 |
| S053 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 51 | 2 | 96.1% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 57.9% | si | si | 5 | 5 |
| S054 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 51 | 2 | 96.1% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 60.1% | si | si | 8 | 8 |
| S055 | Botulismo | 73 | 12 | 83.6% | Rabbia | 13.8% | no | si | 8 | 8 |
| S056 | Bradicardia sinusale | 47 | 5 | 89.4% | Bradicardia sinusale | 27.4% | si | si | 8 | 8 |
| S057 | Bronchiectasie | 107 | 18 | 83.2% | Tachicardia sinusale | 7.1% | no | no | 8 | 8 |
| S058 | Bronchite cronica | 47 | 2 | 95.7% | Bronchite cronica | 60.3% | si | si | 7 | 7 |
| S059 | Brucellosi | 79 | 21 | 73.4% | Brucellosi | 8.3% | si | si | 8 | 8 |
| S060 | Campilobatteriosi | 200 | 32 | 84.0% | Aspergillosi, invasiva disseminata | 4.5% | no | no | 8 | 8 |
| S061 | Carcinoide e sindrome carcinoide | 46 | 4 | 91.3% | Ematemesi | 34.7% | no | si | 8 | 8 |
| S062 | Carcinoma a cellule di transizione | 68 | 18 | 73.5% | Carcinoma a cellule di transizione | 16.6% | si | si | 8 | 8 |
| S063 | Carcinoma a cellule squamose del piano nasale | 26 | 2 | 92.3% | Carcinoma a cellule squamose del piano nasale | 57.9% | si | si | 8 | 8 |
| S064 | Carcinoma a cellule squamose, lingua | 19 | 1 | 94.7% | Carcinoma a cellule squamose, lingua | 100.0% | si | si | 8 | 8 |
| S065 | Carcinoma a cellule squamose, orecchio | 20 | 3 | 85.0% | Carcinoma a cellule squamose, orecchio | 45.5% | si | si | 4 | 4 |
| S066 | Carcinoma a cellule squamose, polmone | 58 | 2 | 96.6% | Carcinoma a cellule squamose, polmone | 59.7% | si | si | 8 | 8 |
| S067 | Cardiomiopatia dilatativa – Gatti | 120 | 11 | 90.8% | Cardiomiopatia dilatativa – Gatti | 17.6% | si | si | 8 | 8 |
| S068 | Cardiomiopatia Dilatativa: Cani | 34 | 4 | 88.2% | Cardiomiopatia Dilatativa: Cani | 35.0% | si | si | 5 | 5 |
| S069 | Cardiomiopatia ipertrofica – Gatti | 42 | 1 | 97.6% | Cardiomiopatia ipertrofica – Gatti | 100.0% | si | si | 8 | 8 |
| S070 | Cardiomiopatia ipertrofica: cani | 44 | 13 | 70.5% | Blastomicosi | 11.2% | no | si | 8 | 8 |
| S071 | Cardiomiopatia restrittiva: gatti | 120 | 31 | 74.2% | Cardiomiopatia restrittiva: gatti | 4.8% | si | si | 8 | 8 |
| S072 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 85 | 6 | 92.9% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 19.7% | si | si | 8 | 8 |
| S073 | Carenza di cobalamina | 30 | 3 | 90.0% | Carenza di cobalamina | 43.6% | si | si | 8 | 8 |
| S074 | Carenza di fosfofruttochinasi | 110 | 4 | 96.4% | Carenza di fosfofruttochinasi | 29.7% | si | si | 7 | 7 |
| S075 | Chemodectoma | 103 | 4 | 96.1% | Chemodectoma | 30.1% | si | si | 8 | 8 |
| S076 | Cheratite ulcerosa | 231 | 12 | 94.8% | Infezioni respiratorie feline (superiori). | 13.7% | no | si | 8 | 8 |
| S077 | Cianosi | 51 | 5 | 90.2% | Blastomicosi | 20.8% | no | si | 6 | 6 |
| S078 | Cimurro canino | 98 | 5 | 94.9% | Infezioni da coronavirus canino | 25.5% | no | si | 8 | 8 |
| S079 | Cirrosi e fibrosi del fegato | 56 | 1 | 98.2% | Cirrosi e fibrosi del fegato | 100.0% | si | si | 5 | 5 |
| S080 | Cisti subaracnoidea (diverticolo aracnoideo) | 85 | 44 | 48.2% | Tumori al cervello | 2.8% | no | no | 8 | 8 |
| S081 | Citauxzoonosi | 33 | 1 | 97.0% | Citauxzoonosi | 100.0% | si | si | 8 | 8 |
| S082 | Clamidiosi: gatti | 57 | 3 | 94.7% | Micoplasmosi | 37.6% | no | si | 3 | 3 |
| S083 | Coagulopatia della malattia epatica | 18 | 2 | 88.9% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S084 | Coccidioidomicosi | 20 | 2 | 90.0% | Coccidioidomicosi | 63.9% | si | si | 5 | 5 |
| S085 | Coccidiosi | 76 | 4 | 94.7% | Coccidiosi | 48.4% | si | si | 8 | 8 |
| S086 | Colecistite e coledochite | 56 | 21 | 62.5% | Toxoplasmosi | 6.8% | no | si | 8 | 8 |
| S087 | Colibacillosi | 139 | 20 | 85.6% | Colibacillosi | 7.7% | si | si | 8 | 8 |
| S088 | Colite e proctite | 27 | 8 | 70.4% | Diarrea, reattiva agli antibiotici | 23.8% | no | si | 8 | 8 |
| S089 | Collasso tracheale | 38 | 1 | 97.4% | Collasso tracheale | 100.0% | si | si | 8 | 8 |
| S090 | Colle diisocianiche | 18 | 1 | 94.4% | [EM] Emorragia gastrointestinale | 100.0% | no | no | 4 | 4 |
| S091 | Colpo di calore e ipertermia | 46 | 2 | 95.7% | Colpo di calore e ipertermia | 79.9% | si | si | 8 | 8 |
| S092 | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | 58 | 9 | 84.5% | Pododermite | 20.1% | no | si | 8 | 8 |
| S093 | Condrosarcoma, seni nasali e paranasali | 26 | 6 | 76.9% | Condrosarcoma, seni nasali e paranasali | 20.7% | si | si | 8 | 8 |
| S094 | Convulsioni (convulsioni, stato epilettico) - Cani | 68 | 1 | 98.5% | Febbre maculosa delle Montagne Rocciose | 100.0% | no | no | 8 | 8 |
| S095 | Convulsioni (convulsioni, stato epilettico) - Gatti | 64 | 3 | 95.3% | Convulsioni (convulsioni, stato epilettico) - Gatti | 37.6% | si | si | 8 | 8 |
| S096 | Criptococcosi | 81 | 5 | 93.8% | Aspergillosi, invasiva disseminata | 22.7% | no | si | 8 | 8 |
| S097 | Criptorchidismo | 45 | 3 | 93.3% | Criptorchidismo | 69.4% | si | si | 8 | 8 |
| S098 | Danno renale acuto | 83 | 19 | 77.1% | Tossicosi da cioccolato | 6.7% | no | no | 8 | 8 |
| S099 | Demodicosi | 16 | 4 | 75.0% | Piodermite | 32.7% | no | si | 3 | 3 |
| S100 | Dermatite atopica | 45 | 2 | 95.6% | Dermatite atopica | 53.5% | si | si | 5 | 5 |
| S101 | Dermatite da Malassezia | 30 | 11 | 63.3% | Pododermite | 12.8% | no | si | 7 | 7 |
| S102 | Dermatite necrolitica superficiale | 45 | 9 | 80.0% | Pododermite | 14.3% | no | no | 6 | 6 |
| S103 | Dermatofitosi | 12 | 3 | 75.0% | Dermatofitosi | 50.0% | si | si | 4 | 4 |
| S104 | Dermatosi erosive o ulcerative | 30 | 2 | 93.3% | Dermatosi erosive o ulcerative | 67.4% | si | si | 6 | 6 |
| S105 | Dermatosi indotte dal sole | 48 | 15 | 68.8% | Pododermite | 9.2% | no | no | 8 | 8 |
| S106 | Dermatosi nasali: canine | 40 | 1 | 97.5% | Dermatosi nasali: canine | 100.0% | si | si | 4 | 4 |
| S107 | Dermatosi vescicolopustolose | 30 | 4 | 86.7% | Adenocarcinoma della tiroide: cani | 26.4% | no | si | 4 | 4 |
| S108 | Dermatosi, disturbi depigmentanti | 42 | 5 | 88.1% | Piodermite | 27.1% | no | si | 3 | 3 |
| S109 | Dermatosi, esfoliativa | 45 | 19 | 57.8% | Dermatite atopica | 7.4% | no | no | 8 | 8 |
| S110 | Diabete insipido | 90 | 82 | 8.9% | Glomerulonefrite | 1.8% | no | no | 8 | 8 |
| S111 | Diabete mellito con chetoacidosi | 90 | 13 | 85.6% | Mucocele della cistifellea | 8.9% | no | no | 8 | 8 |
| S112 | Diabete mellito senza complicazioni: cani | 24 | 7 | 70.8% | Diabete mellito senza complicazioni: cani | 16.0% | si | si | 8 | 8 |
| S113 | Diabete mellito senza complicazioni: gatti | 22 | 2 | 90.9% | Diabete mellito senza complicazioni: gatti | 65.5% | si | si | 6 | 6 |
| S114 | Diarrea cronica - Gatti | 163 | 7 | 95.7% | Encefalite | 19.8% | no | si | 8 | 8 |
| S115 | Diarrea cronica—Cani | 206 | 2 | 99.0% | Linfoma: cani | 60.6% | no | si | 8 | 8 |
| S116 | Diarrea dell'intestino crasso sensibile alle fibre | 25 | 1 | 96.0% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 8 | 8 |
| S117 | Diarrea infettiva felina | 43 | 2 | 95.3% | Diarrea infettiva felina | 59.3% | si | si | 8 | 8 |
| S118 | Diarrea, reattiva agli antibiotici | 25 | 7 | 72.0% | Diarrea, reattiva agli antibiotici | 32.6% | si | si | 8 | 8 |
| S119 | Difetti palatali | 20 | 9 | 55.0% | Micoplasmosi | 13.2% | no | si | 8 | 8 |
| S120 | Difetto del setto ventricolare | 231 | 13 | 94.4% | Glomerulonefrite | 12.8% | no | no | 8 | 8 |

## Casi critici (Top-3 miss)

### S001 - [EM] Classificazione e gestione iniziale
- Init: 110 | Final: 22 | Riduzione: 80.0%
- Top1: Ulcerazione/erosione gastroduodenale (6.5%)
- Trace: anoressia=>skip (110->110, IG 0.91) | Poliuria e polidipsia=>skip (110->110, IG 0.55) | letargia=>yes (110->42, IG 1.00) | inappetenza=>skip (42->42, IG 1.00) | melena=>skip (42->42, IG 0.66) | febbre=>no (42->28, IG 0.90)

### S002 - [EM] Fisiopatologia dello shock
- Init: 115 | Final: 36 | Riduzione: 68.7%
- Top1: Ulcerazione/erosione gastroduodenale (3.7%)
- Trace: anoressia=>skip (115->115, IG 0.92) | Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | inappetenza=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>no (46->36, IG 0.67)

### S003 - [EM] Gestione dello shock emorragico
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: anoressia=>skip (115->115, IG 0.92) | Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | inappetenza=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67)

### S004 - [EM] Meccanismi aggiuntivi dello shock
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: anoressia=>skip (115->115, IG 0.92) | Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | inappetenza=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67)

### S005 - [EM] Sepsi e shock settico
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: anoressia=>skip (115->115, IG 0.92) | Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | inappetenza=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67)

### S010 - Acidosi Metabolica
- Init: 138 | Final: 14 | Riduzione: 89.9%
- Top1: Toxoplasmosi (8.8%)
- Trace: poliuria e polidipsia=>skip (138->138, IG 0.61) | anoressia=>skip (138->138, IG 0.90) | atassia=>skip (138->138, IG 0.96) | salivazione=>skip (138->138, IG 0.62) | ptialismo=>skip (138->138, IG 0.59) | febbre=>skip (138->138, IG 0.92)

### S013 - Addome acuto
- Init: 43 | Final: 19 | Riduzione: 55.8%
- Top1: Gastroenterite eosinofila (9.3%)
- Trace: Poliuria e polidipsia=>skip (43->43, IG 0.87) | anoressia=>yes (43->23, IG 0.95) | ematemesi=>skip (23->23, IG 0.71) | polidipsia=>skip (23->23, IG 0.99) | mucose=>skip (23->23, IG 1.00) | poliuria=>skip (23->23, IG 0.98)

### S015 - Adenocarcinoma del sacco anale
- Init: 217 | Final: 114 | Riduzione: 47.5%
- Top1: Peritonite Infettiva Felina (FIP) (1.8%)
- Trace: anoressia=>skip (217->217, IG 0.99) | poliuria e polidipsia=>skip (217->217, IG 0.73) | inappetenza=>yes (217->114, IG 0.99) | disidratazione=>skip (114->114, IG 0.95) | febbre=>skip (114->114, IG 1.00) | diarrea=>skip (114->114, IG 1.00)

### S020 - Adenoma epatocellulare
- Init: 302 | Final: 117 | Riduzione: 61.3%
- Top1: Epatite cronica (2.0%)
- Trace: anoressia=>yes (302->117, IG 0.99) | poliuria e polidipsia=>skip (117->117, IG 0.87) | polidipsia=>skip (117->117, IG 0.86) | disidratazione=>skip (117->117, IG 0.89) | salivazione=>skip (117->117, IG 0.55) | poliuria=>skip (117->117, IG 0.84)

### S025 - Alopecia—Gatti
- Init: 42 | Final: 5 | Riduzione: 88.1%
- Top1: Pododermite (22.6%)
- Trace: squame=>yes (42->13, IG 0.96) | foruncolosi=>no (13->9, IG 0.85) | stomatite=>skip (9->9, IG 0.99) | alopecia=>yes (9->5, IG 0.94)

### S026 - Amiloide epatica
- Init: 200 | Final: 45 | Riduzione: 77.5%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (2.8%)
- Trace: anoressia=>skip (200->200, IG 0.99) | Poliuria e polidipsia=>skip (200->200, IG 0.70) | inappetenza=>skip (200->200, IG 0.99) | letargia=>skip (200->200, IG 0.99) | febbre=>yes (200->51, IG 0.89) | disidratazione=>skip (51->51, IG 0.99)

### S029 - Anemia da malattia renale cronica
- Init: 90 | Final: 15 | Riduzione: 83.3%
- Top1: Epatite, suppurativa e ascesso epatico (7.8%)
- Trace: anoressia=>skip (90->90, IG 1.00) | poliuria e polidipsia=>skip (90->90, IG 0.58) | polifagia=>no (90->77, IG 0.65) | disidratazione=>yes (77->21, IG 0.91) | salivazione=>skip (21->21, IG 0.61) | stomatiti=>skip (21->21, IG 0.61)

### S033 - Anemia, non rigenerativa
- Init: 115 | Final: 46 | Riduzione: 60.0%
- Top1: Diarrea infettiva felina (3.0%)
- Trace: anoressia=>skip (115->115, IG 0.92) | Poliuria e polidipsia=>skip (115->115, IG 0.54) | letargia=>yes (115->46, IG 1.00) | inappetenza=>skip (46->46, IG 1.00) | febbre=>skip (46->46, IG 0.89) | ittero=>skip (46->46, IG 0.67)

### S036 - Anomalia vascolare portosistemica, congenita
- Init: 76 | Final: 12 | Riduzione: 84.2%
- Top1: Malattia idiopatica delle basse vie urinarie feline (12.4%)
- Trace: stranguria=>skip (76->76, IG 0.99) | Poliuria e polidipsia=>skip (76->76, IG 0.70) | disuria=>yes (76->24, IG 0.83) | poliuria=>skip (24->24, IG 0.75) | inappetenza=>no (24->16, IG 0.87) | letargia=>no (16->14, IG 0.60)

### S041 - Arresto atriale
- Init: 47 | Final: 6 | Riduzione: 87.2%
- Top1: Ritenzione urinaria, Funzionale (19.1%)
- Trace: tosse=>skip (47->47, IG 0.93) | dispnea=>skip (47->47, IG 0.88) | epatomegalia=>skip (47->47, IG 0.53) | letargia=>yes (47->11, IG 0.83) | distensione=>skip (11->11, IG 0.87) | atassia=>skip (11->11, IG 0.96)

### S044 - Ascesso
- Init: 178 | Final: 61 | Riduzione: 65.7%
- Top1: Linfoma: cani (2.7%)
- Trace: anoressia=>skip (178->178, IG 1.00) | inappetenza=>yes (178->76, IG 1.00) | Poliuria e polidipsia=>skip (76->76, IG 0.70) | disidratazione=>skip (76->76, IG 0.97) | ittero=>skip (76->76, IG 0.76) | diarrea=>skip (76->76, IG 1.00)

### S048 - Azotemia e Uremia
- Init: 90 | Final: 15 | Riduzione: 83.3%
- Top1: Epatite, suppurativa e ascesso epatico (7.8%)
- Trace: anoressia=>skip (90->90, IG 1.00) | poliuria e polidipsia=>skip (90->90, IG 0.58) | polifagia=>skip (90->90, IG 0.65) | inappetenza=>skip (90->90, IG 1.00) | diarrea=>skip (90->90, IG 0.97) | disidratazione=>yes (90->21, IG 0.83)

### S052 - Blocco atrioventricolare di primo grado
- Init: 200 | Final: 76 | Riduzione: 62.0%
- Top1: Diarrea, reattiva agli antibiotici (2.1%)
- Trace: anoressia=>skip (200->200, IG 0.99) | Poliuria e polidipsia=>skip (200->200, IG 0.70) | inappetenza=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.74) | febbre=>skip (77->77, IG 1.00)

### S057 - Bronchiectasie
- Init: 107 | Final: 18 | Riduzione: 83.2%
- Top1: Tachicardia sinusale (7.1%)
- Trace: anoressia=>skip (107->107, IG 0.94) | dispnea=>yes (107->46, IG 1.00) | sincope=>skip (46->46, IG 0.86) | inappetenza=>skip (46->46, IG 1.00) | febbre=>yes (46->18, IG 0.96) | congiuntiva=>skip (18->18, IG 0.95)

### S060 - Campilobatteriosi
- Init: 200 | Final: 32 | Riduzione: 84.0%
- Top1: Aspergillosi, invasiva disseminata (4.5%)
- Trace: anoressia=>skip (200->200, IG 0.99) | Poliuria e polidipsia=>skip (200->200, IG 0.70) | inappetenza=>yes (200->77, IG 0.99) | disidratazione=>skip (77->77, IG 0.96) | melena=>skip (77->77, IG 0.74) | febbre=>yes (77->38, IG 1.00)
