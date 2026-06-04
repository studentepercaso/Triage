# REPORT BENCHMARK TRIAGE STABILE (>=100 CASI)

- Data: 2026-02-07T10:40:38.227Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi benchmark: `benchmark_triage_cases_stabile_120.json`
- Casi valutati: **116**
- Top-1 accuracy: **67.2%**
- Top-3 accuracy: **83.6%**
- Riduzione media candidati: **78.7%**
- Riduzione mediana candidati: **86.7%**
- Domande medie per caso: **5.90**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 26 | 4 | 84.6% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 30.8% | si | si | 4 | 4 |
| S002 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 26 | 3 | 88.5% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 41.5% | si | si | 7 | 7 |
| S003 | Acidosi Metabolica | 48 | 3 | 93.8% | Anfetamine e tossicosi da farmaci ADD/ADHD | 41.1% | no | si | 4 | 4 |
| S004 | Addome acuto | 24 | 1 | 95.8% | Addome acuto | 100.0% | si | si | 5 | 5 |
| S005 | Adenite sebacea, granulomatosa | 25 | 16 | 36.0% | Dermatite atopica | 7.2% | no | no | 8 | 8 |
| S006 | Adenocarcinoma della tiroide: cani | 7 | 2 | 71.4% | Adenocarcinoma della tiroide: cani | 63.1% | si | si | 2 | 2 |
| S007 | Adenocarcinoma nasale | 14 | 1 | 92.9% | Adenocarcinoma nasale | 100.0% | si | si | 2 | 2 |
| S008 | Adenocarcinoma renale | 15 | 5 | 66.7% | Adenocarcinoma renale | 25.7% | si | si | 8 | 8 |
| S010 | Alopecia paraneoplastica felina | 21 | 10 | 52.4% | Alopecia paraneoplastica felina | 13.0% | si | si | 3 | 3 |
| S011 | Amiloidosi | 22 | 3 | 86.4% | Amiloidosi | 35.7% | si | si | 6 | 6 |
| S012 | Anafilassi | 20 | 1 | 95.0% | Anafilassi | 100.0% | si | si | 8 | 8 |
| S013 | Anemia da malattia renale cronica | 48 | 2 | 95.8% | Anemia da malattia renale cronica | 66.1% | si | si | 7 | 7 |
| S014 | Anemia immunomediata | 15 | 1 | 93.3% | Anemia immunomediata | 100.0% | si | si | 6 | 6 |
| S015 | Anemia, aplastica | 16 | 3 | 81.3% | Anemia, aplastica | 45.7% | si | si | 8 | 8 |
| S016 | Anemia, carenza di ferro | 11 | 2 | 81.8% | Anemia, carenza di ferro | 62.6% | si | si | 6 | 6 |
| S017 | Anemia, rigenerativa | 20 | 2 | 90.0% | Anemia immunomediata | 51.4% | no | si | 4 | 4 |
| S018 | Anfetamine e tossicosi da farmaci ADD/ADHD | 48 | 5 | 89.6% | Anfetamine e tossicosi da farmaci ADD/ADHD | 24.6% | si | si | 8 | 8 |
| S019 | Anomalia vascolare portosistemica, congenita | 12 | 2 | 83.3% | Anomalia vascolare portosistemica, congenita | 50.2% | si | si | 4 | 4 |
| S020 | Ansia da viaggio in macchina: cani e gatti | 139 | 38 | 72.7% | Filariosi cardiopolmonare: gatti | 3.6% | no | no | 8 | 8 |
| S021 | Ansimare e Tachipnea | 12 | 1 | 91.7% | Ansimare e Tachipnea | 100.0% | si | si | 3 | 3 |
| S022 | Appestare | 1 | 1 | 0.0% | Rianimazione neonatale e assistenza neonatale precoce | 100.0% | no | no | 0 | 0 |
| S023 | Arresto atriale | 20 | 5 | 75.0% | Arresto atriale | 24.6% | si | si | 8 | 8 |
| S024 | Artrite, settico | 22 | 2 | 90.9% | Artrite, settico | 55.4% | si | si | 5 | 5 |
| S025 | Ascesso | 102 | 17 | 83.3% | Polmonite eosinofila | 7.9% | no | si | 8 | 8 |
| S026 | Ascite | 38 | 5 | 86.8% | Ascite | 27.4% | si | si | 8 | 8 |
| S028 | Bartonellosi | 14 | 2 | 85.7% | Bartonellosi | 57.8% | si | si | 2 | 2 |
| S029 | Blastomicosi | 15 | 1 | 93.3% | Blastomicosi | 100.0% | si | si | 8 | 8 |
| S030 | Blefarite | 31 | 4 | 87.1% | Blefarite | 46.2% | si | si | 2 | 2 |
| S031 | Blocco atrioventricolare di primo grado | 91 | 12 | 86.8% | Gastroenterite eosinofila | 9.5% | no | no | 8 | 8 |
| S032 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 18 | 2 | 88.9% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 54.6% | si | si | 8 | 8 |
| S033 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 23 | 1 | 95.7% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 100.0% | si | si | 8 | 8 |
| S034 | Bradicardia sinusale | 20 | 1 | 95.0% | Bradicardia sinusale | 100.0% | si | si | 5 | 5 |
| S035 | Bronchiectasie | 57 | 3 | 94.7% | Pneumocistosi | 45.3% | no | si | 6 | 6 |
| S036 | Bronchite cronica | 14 | 2 | 85.7% | Bronchite cronica | 54.0% | si | si | 7 | 7 |
| S037 | Brucellosi | 39 | 15 | 61.5% | Brucellosi | 9.8% | si | si | 8 | 8 |
| S038 | Campilobatteriosi | 91 | 9 | 90.1% | Epatite canina infettiva (virale). | 14.5% | no | si | 8 | 8 |
| S039 | Carcinoide e sindrome carcinoide | 22 | 1 | 95.5% | Carcinoide e sindrome carcinoide | 100.0% | si | si | 8 | 8 |
| S040 | Carcinoma a cellule di transizione | 7 | 2 | 71.4% | Carcinoma a cellule di transizione | 58.9% | si | si | 2 | 2 |
| S041 | Carcinoma a cellule squamose, orecchio | 11 | 3 | 72.7% | Carcinoma a cellule squamose, orecchio | 42.9% | si | si | 1 | 1 |
| S043 | Cardiomiopatia Dilatativa: Cani | 14 | 2 | 85.7% | Cardiomiopatia Dilatativa: Cani | 54.6% | si | si | 6 | 6 |
| S044 | Cardiomiopatia ipertrofica: cani | 15 | 4 | 73.3% | Blastomicosi | 30.4% | no | si | 8 | 8 |
| S045 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 22 | 1 | 95.5% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 100.0% | si | si | 5 | 5 |
| S046 | Carenza di cobalamina | 12 | 1 | 91.7% | Carenza di cobalamina | 100.0% | si | si | 5 | 5 |
| S047 | Carenza di fosfofruttochinasi | 45 | 18 | 60.0% | Appestare | 7.2% | no | si | 8 | 8 |
| S048 | Chemodectoma | 21 | 3 | 85.7% | Chemodectoma | 48.4% | si | si | 4 | 4 |
| S049 | Cisti subaracnoidea (diverticolo aracnoideo) | 58 | 21 | 63.8% | Iperosmolarità | 5.2% | no | no | 8 | 8 |
| S050 | Citauxzoonosi | 20 | 1 | 95.0% | Citauxzoonosi | 100.0% | si | si | 4 | 4 |
| S051 | Clamidiosi: gatti | 16 | 1 | 93.8% | Clamidiosi: gatti | 100.0% | si | si | 2 | 2 |
| S052 | Coagulopatia della malattia epatica | 7 | 2 | 71.4% | Coagulopatia della malattia epatica | 50.8% | si | si | 2 | 2 |
| S053 | Coccidioidomicosi | 7 | 1 | 85.7% | Coccidioidomicosi | 100.0% | si | si | 2 | 2 |
| S054 | Coccidiosi | 91 | 15 | 83.5% | Polmonite interstiziale | 7.6% | no | no | 8 | 8 |
| S055 | Colibacillosi | 1 | 1 | 0.0% | Rianimazione neonatale e assistenza neonatale precoce | 100.0% | no | no | 0 | 0 |
| S056 | Colite e proctite | 11 | 1 | 90.9% | Colite e proctite | 100.0% | si | si | 4 | 4 |
| S057 | Collasso tracheale | 15 | 3 | 80.0% | Collasso tracheale | 43.7% | si | si | 8 | 8 |
| S058 | Colle diisocianiche | 7 | 1 | 85.7% | Colle diisocianiche | 100.0% | si | si | 2 | 2 |
| S059 | Condrosarcoma, seni nasali e paranasali | 15 | 2 | 86.7% | Condrosarcoma, seni nasali e paranasali | 50.2% | si | si | 4 | 4 |
| S060 | Corioretinite | 58 | 16 | 72.4% | Corioretinite | 8.8% | si | si | 8 | 8 |
| S061 | Criptococcosi | 43 | 3 | 93.0% | Criptococcosi | 42.5% | si | si | 8 | 8 |
| S063 | Demodicosi | 33 | 18 | 45.5% | Dermatite atopica | 5.9% | no | no | 8 | 8 |
| S064 | Dermatite atopica | 33 | 18 | 45.5% | Dermatite atopica | 5.9% | si | si | 8 | 8 |
| S065 | Dermatite da Malassezia | 33 | 18 | 45.5% | Dermatite atopica | 5.9% | no | no | 8 | 8 |
| S066 | Dermatite necrolitica superficiale | 33 | 15 | 54.5% | Dermatite atopica | 7.1% | no | no | 5 | 5 |
| S067 | Dermatosi erosive o ulcerative | 33 | 2 | 93.9% | Dermatosi erosive o ulcerative | 57.6% | si | si | 4 | 4 |
| S068 | Dermatosi, esfoliativa | 25 | 16 | 36.0% | Dermatite atopica | 7.2% | no | si | 8 | 8 |
| S069 | Diarrea dell'intestino crasso sensibile alle fibre | 8 | 1 | 87.5% | Diarrea dell'intestino crasso sensibile alle fibre | 100.0% | si | si | 8 | 8 |
| S070 | Diarrea infettiva felina | 22 | 1 | 95.5% | Diarrea infettiva felina | 100.0% | si | si | 6 | 6 |
| S071 | Diarrea, reattiva agli antibiotici | 11 | 1 | 90.9% | Diarrea, reattiva agli antibiotici | 100.0% | si | si | 5 | 5 |
| S072 | Dilatazione gastrica e sindrome del volvolo | 38 | 3 | 92.1% | Dilatazione gastrica e sindrome del volvolo | 33.4% | si | si | 7 | 7 |
| S073 | Disbiosi dell'intestino tenue | 76 | 61 | 19.7% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 2.2% | no | no | 8 | 8 |
| S074 | Dischezia ed ematochezia | 13 | 2 | 84.6% | Dischezia ed ematochezia | 50.4% | si | si | 5 | 5 |
| S075 | Displasia del gomito | 17 | 1 | 94.1% | Displasia del gomito | 100.0% | si | si | 8 | 8 |
| S076 | Displasia della valvola atrioventricolare | 23 | 3 | 87.0% | Stenosi valvolare atrioventricolare | 33.6% | no | si | 5 | 5 |
| S077 | Disturbi da immunodeficienza primaria | 112 | 9 | 92.0% | Eritrocitosi | 15.1% | no | no | 8 | 8 |
| S078 | Disturbi della motilità gastrica | 38 | 3 | 92.1% | Colle diisocianiche | 33.4% | no | si | 7 | 7 |
| S079 | Disturbi dello sviluppo sessuale | 44 | 31 | 29.5% | Aspergillosi, invasiva disseminata | 3.4% | no | no | 8 | 8 |
| S080 | Disturbi mieloproliferativi | 14 | 2 | 85.7% | Bartonellosi | 50.4% | no | si | 4 | 4 |
| S081 | Disturbi ossei metabolici, nutrizionali ed endocrini | 6 | 1 | 83.3% | Disturbi ossei metabolici, nutrizionali ed endocrini | 100.0% | si | si | 2 | 2 |
| S082 | Diverticoli esofagei | 57 | 19 | 66.7% | Tossicosi da batteria | 8.6% | no | no | 8 | 8 |
| S083 | Ehrlichiosi e anaplasmosi | 16 | 1 | 93.8% | Ehrlichiosi e anaplasmosi | 100.0% | si | si | 4 | 4 |
| S084 | Emangiosarcoma, Milza e Fegato | 35 | 4 | 88.6% | Emangiosarcoma, Milza e Fegato | 38.9% | si | si | 8 | 8 |
| S085 | Ematemesi | 24 | 16 | 33.3% | Tumori mastocitari | 10.3% | no | si | 8 | 8 |
| S086 | Ematuria | 13 | 7 | 46.2% | Ematuria | 15.4% | si | si | 3 | 3 |
| S087 | Emoglobinuria e mioglobinuria | 1 | 1 | 0.0% | Sindrome epatocutanea | 100.0% | no | no | 0 | 0 |
| S088 | Emopoiesi ciclica | 76 | 5 | 93.4% | Infezione da virus dell’immunodeficienza felina (FIV). | 24.2% | no | si | 7 | 7 |
| S089 | Emotorace | 5 | 2 | 60.0% | Polmonite batterica | 50.0% | no | no | 1 | 1 |
| S090 | Encefalite | 46 | 3 | 93.5% | Encefalite | 42.9% | si | si | 8 | 8 |
| S091 | Enteropatia con perdita di proteine | 29 | 1 | 96.6% | Enteropatia con perdita di proteine | 100.0% | si | si | 5 | 5 |
| S092 | Enteropatia immunoproliferativa dei Basenji | 22 | 2 | 90.9% | Enteropatia immunoproliferativa dei Basenji | 66.3% | si | si | 8 | 8 |
| S093 | Enterotossicosi da clostridi | 13 | 2 | 84.6% | Enterotossicosi da clostridi | 58.0% | si | si | 4 | 4 |
| S094 | Epatite canina infettiva (virale). | 13 | 1 | 92.3% | Epatite canina infettiva (virale). | 100.0% | si | si | 3 | 3 |
| S095 | Epatite granulomatosa | 23 | 1 | 95.7% | Epatite granulomatosa | 100.0% | si | si | 6 | 6 |
| S096 | Epatite, suppurativa e ascesso epatico | 21 | 1 | 95.2% | Epatite, suppurativa e ascesso epatico | 100.0% | si | si | 3 | 3 |
| S097 | Epatopatia associata al rame | 25 | 1 | 96.0% | Epatopatia associata al rame | 100.0% | si | si | 7 | 7 |
| S098 | Epatopatia vacuolare di tipo glicogeno | 7 | 1 | 85.7% | Epatopatia vacuolare di tipo glicogeno | 100.0% | si | si | 2 | 2 |
| S099 | Epilessia genetica (idiopatica): cani | 11 | 2 | 81.8% | Epilessia genetica (idiopatica): cani | 50.0% | si | si | 3 | 3 |
| S100 | Eritrocitosi | 10 | 1 | 90.0% | Eritrocitosi | 100.0% | si | si | 6 | 6 |
| S101 | Ernia diaframmatica peritoneopericardica | 46 | 7 | 84.8% | Ernia diaframmatica peritoneopericardica | 25.5% | si | si | 8 | 8 |
| S102 | Ernia iatale | 122 | 66 | 45.9% | Ileo | 2.1% | no | no | 8 | 8 |
| S103 | Eruzioni cutanee da farmaci | 33 | 7 | 78.8% | Anafilassi | 20.4% | no | si | 8 | 8 |
| S104 | Fallimento ovulatorio | 24 | 2 | 91.7% | Linfoma: cani | 55.0% | no | si | 8 | 8 |
| S105 | Febbre | 34 | 2 | 94.1% | Mixedema e coma mixedema | 50.4% | no | si | 5 | 5 |
| S106 | Febbre maculosa delle Montagne Rocciose | 16 | 1 | 93.8% | Febbre maculosa delle Montagne Rocciose | 100.0% | si | si | 8 | 8 |
| S107 | Febbre Q | 48 | 13 | 72.9% | Peritonite Infettiva Felina (FIP) | 10.8% | no | si | 8 | 8 |
| S108 | Feocromocitoma | 22 | 1 | 95.5% | Feocromocitoma | 100.0% | si | si | 8 | 8 |
| S109 | Fibrosarcoma, seno nasale e paranasale | 15 | 4 | 73.3% | Condrosarcoma, seni nasali e paranasali | 28.2% | no | si | 4 | 4 |
| S110 | Filariosi cardiopolmonare: gatti | 53 | 15 | 71.7% | Filariosi cardiopolmonare: gatti | 10.8% | si | si | 8 | 8 |
| S111 | Fistola artero-venosa e malformazione artero-venosa | 29 | 1 | 96.6% | Fistola artero-venosa e malformazione artero-venosa | 100.0% | si | si | 8 | 8 |
| S112 | Flatulenza | 38 | 1 | 97.4% | Flatulenza | 100.0% | si | si | 8 | 8 |
| S113 | Gastrite cronica | 25 | 1 | 96.0% | Gastrite cronica | 100.0% | si | si | 8 | 8 |
| S114 | Gastroenterite eosinofila | 22 | 2 | 90.9% | Gastroenterite eosinofila | 55.4% | si | si | 7 | 7 |
| S115 | Gastroenterite, sindrome da diarrea emorragica acuta | 26 | 3 | 88.5% | Gastroenterite, sindrome da diarrea emorragica acuta | 43.6% | si | si | 7 | 7 |
| S116 | Gastropatia ipertrofica del piloro, cronica | 94 | 51 | 45.7% | Piotorace | 2.9% | no | no | 8 | 8 |
| S117 | Glicosuria | 32 | 20 | 37.5% | Aspergillosi, invasiva disseminata | 5.9% | no | no | 8 | 8 |
| S118 | Glomerulonefrite | 30 | 1 | 96.7% | Glomerulonefrite | 100.0% | si | si | 8 | 8 |
| S119 | Glucagonoma | 44 | 16 | 63.6% | Sindrome epatocutanea | 10.4% | no | si | 8 | 8 |
| S120 | Ileo | 38 | 2 | 94.7% | Ileo | 66.3% | si | si | 8 | 8 |

## Casi critici (Top-3 miss)

### S005 - Adenite sebacea, granulomatosa
- Init: 25 | Final: 16 | Riduzione: 36.0%
- Top1: Dermatite atopica (7.2%)
- Trace: alopecia=>yes (25->16, IG 0.92) | diarrea=>skip (16->16, IG 0.74) | edema=>skip (16->16, IG 0.69) | vomito=>skip (16->16, IG 0.74) | febbre=>skip (16->16, IG 0.69) | convulsioni=>skip (16->16, IG 0.59)

### S020 - Ansia da viaggio in macchina: cani e gatti
- Init: 139 | Final: 38 | Riduzione: 72.7%
- Top1: Filariosi cardiopolmonare: gatti (3.6%)
- Trace: diarrea=>skip (139->139, IG 1.00) | letargia=>skip (139->139, IG 0.98) | anoressia=>skip (139->139, IG 0.99) | febbre=>skip (139->139, IG 0.93) | dispnea=>yes (139->38, IG 0.83) | tosse=>skip (38->38, IG 1.00)

### S022 - Appestare
- Init: 1 | Final: 1 | Riduzione: 0.0%
- Top1: Rianimazione neonatale e assistenza neonatale precoce (100.0%)
- Trace: 

### S031 - Blocco atrioventricolare di primo grado
- Init: 91 | Final: 12 | Riduzione: 86.8%
- Top1: Gastroenterite eosinofila (9.5%)
- Trace: febbre=>no (91->49, IG 0.99) | anoressia=>yes (49->26, IG 1.00) | melena=>skip (26->26, IG 0.81) | letargia=>no (26->13, IG 1.00) | disidratazione=>skip (13->13, IG 0.74) | distensione=>skip (13->13, IG 0.74)

### S049 - Cisti subaracnoidea (diverticolo aracnoideo)
- Init: 58 | Final: 21 | Riduzione: 63.8%
- Top1: Iperosmolarità (5.2%)
- Trace: depressione=>no (58->36, IG 0.95) | convulsioni=>yes (36->21, IG 0.98) | febbre=>skip (21->21, IG 1.00) | letargia=>skip (21->21, IG 1.00) | vomito=>skip (21->21, IG 1.00) | anoressia=>skip (21->21, IG 0.95)

### S054 - Coccidiosi
- Init: 91 | Final: 15 | Riduzione: 83.5%
- Top1: Polmonite interstiziale (7.6%)
- Trace: febbre=>no (91->49, IG 0.99) | anoressia=>no (49->23, IG 1.00) | polidipsia=>skip (23->23, IG 0.80) | vomito=>yes (23->15, IG 0.93) | tachipnea=>skip (15->15, IG 0.85) | dispnea=>skip (15->15, IG 0.81)

### S055 - Colibacillosi
- Init: 1 | Final: 1 | Riduzione: 0.0%
- Top1: Rianimazione neonatale e assistenza neonatale precoce (100.0%)
- Trace: 

### S063 - Demodicosi
- Init: 33 | Final: 18 | Riduzione: 45.5%
- Top1: Dermatite atopica (5.9%)
- Trace: alopecia=>yes (33->18, IG 0.99) | edema=>skip (18->18, IG 0.66) | diarrea=>skip (18->18, IG 0.66) | febbre=>skip (18->18, IG 0.66) | vomito=>skip (18->18, IG 0.66) | ascite=>skip (18->18, IG 0.46)

### S065 - Dermatite da Malassezia
- Init: 33 | Final: 18 | Riduzione: 45.5%
- Top1: Dermatite atopica (5.9%)
- Trace: alopecia=>yes (33->18, IG 0.99) | edema=>skip (18->18, IG 0.66) | diarrea=>skip (18->18, IG 0.66) | febbre=>skip (18->18, IG 0.66) | vomito=>skip (18->18, IG 0.66) | ascite=>skip (18->18, IG 0.46)

### S066 - Dermatite necrolitica superficiale
- Init: 33 | Final: 15 | Riduzione: 54.5%
- Top1: Dermatite atopica (7.1%)
- Trace: alopecia=>yes (33->18, IG 0.99) | edema=>skip (18->18, IG 0.66) | diarrea=>skip (18->18, IG 0.66) | febbre=>skip (18->18, IG 0.66) | vomito=>no (18->15, IG 0.66)

### S073 - Disbiosi dell'intestino tenue
- Init: 76 | Final: 61 | Riduzione: 19.7%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (2.2%)
- Trace: febbre=>skip (76->76, IG 1.00) | letargia=>skip (76->76, IG 0.99) | anoressia=>skip (76->76, IG 0.99) | polidipsia=>skip (76->76, IG 0.80) | disidratazione=>skip (76->76, IG 0.77) | poliuria=>skip (76->76, IG 0.77)

### S077 - Disturbi da immunodeficienza primaria
- Init: 112 | Final: 9 | Riduzione: 92.0%
- Top1: Eritrocitosi (15.1%)
- Trace: febbre=>no (112->56, IG 1.00) | tachipnea=>skip (56->56, IG 0.92) | anoressia=>yes (56->31, IG 0.99) | diarrea=>no (31->18, IG 1.00) | dispnea=>skip (18->18, IG 0.96) | ascite=>skip (18->18, IG 0.81)

### S079 - Disturbi dello sviluppo sessuale
- Init: 44 | Final: 31 | Riduzione: 29.5%
- Top1: Aspergillosi, invasiva disseminata (3.4%)
- Trace: ittero=>skip (44->44, IG 0.84) | diarrea=>skip (44->44, IG 0.99) | febbre=>skip (44->44, IG 0.99) | epatomegalia=>no (44->34, IG 0.78) | disidratazione=>skip (34->34, IG 0.87) | anoressia=>skip (34->34, IG 0.98)

### S082 - Diverticoli esofagei
- Init: 57 | Final: 19 | Riduzione: 66.7%
- Top1: Tossicosi da batteria (8.6%)
- Trace: tachipnea=>skip (57->57, IG 1.00) | letargia=>skip (57->57, IG 1.00) | dispnea=>yes (57->39, IG 0.91) | febbre=>skip (39->39, IG 0.96) | anoressia=>yes (39->19, IG 0.99) | convulsioni=>skip (19->19, IG 0.97)

### S087 - Emoglobinuria e mioglobinuria
- Init: 1 | Final: 1 | Riduzione: 0.0%
- Top1: Sindrome epatocutanea (100.0%)
- Trace: 

### S089 - Emotorace
- Init: 5 | Final: 2 | Riduzione: 60.0%
- Top1: Polmonite batterica (50.0%)
- Trace: tosse=>yes (5->2, IG 0.97)

### S102 - Ernia iatale
- Init: 122 | Final: 66 | Riduzione: 45.9%
- Top1: Ileo (2.1%)
- Trace: diarrea=>skip (122->122, IG 0.98) | febbre=>skip (122->122, IG 0.99) | letargia=>skip (122->122, IG 1.00) | depressione=>no (122->92, IG 0.81) | dispnea=>skip (92->92, IG 0.77) | tosse=>skip (92->92, IG 0.75)

### S116 - Gastropatia ipertrofica del piloro, cronica
- Init: 94 | Final: 51 | Riduzione: 45.7%
- Top1: Piotorace (2.9%)
- Trace: diarrea=>skip (94->94, IG 1.00) | febbre=>skip (94->94, IG 0.99) | letargia=>skip (94->94, IG 1.00) | disidratazione=>skip (94->94, IG 0.77) | depressione=>no (94->71, IG 0.80) | tosse=>skip (71->71, IG 0.75)

### S117 - Glicosuria
- Init: 32 | Final: 20 | Riduzione: 37.5%
- Top1: Aspergillosi, invasiva disseminata (5.9%)
- Trace: ittero=>skip (32->32, IG 0.93) | epatomegalia=>no (32->22, IG 0.90) | disidratazione=>skip (22->22, IG 0.93) | diarrea=>skip (22->22, IG 0.98) | febbre=>skip (22->22, IG 0.99) | letargia=>skip (22->22, IG 0.99)
