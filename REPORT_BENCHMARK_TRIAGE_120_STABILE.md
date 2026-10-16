# REPORT REGRESSIONE SINTETICA TRIAGE STABILE (>=100 CASI)

> **Limite di validita:** casi, segni e diagnosi attesa sono derivati dallo stesso database e dagli stessi profili usati dal motore. I segni assenti indicano solo che non sono menzionati nella scheda. Questo benchmark rileva regressioni interne, ma non misura accuratezza diagnostica o validita clinica indipendente.

- Data: 2026-07-31T15:02:09.054Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi benchmark: `benchmark_triage_cases_stabile_120.json`
- Casi valutati: **120**
- Recupero atteso sintetico Top-1: **80.8%**
- Recupero atteso sintetico Top-3: **95.8%**
- Riduzione media candidati: **32.4%**
- Riduzione mediana candidati: **0.0%**
- Domande medie per caso: **5.75**
- Domande non cliniche: **0.00%**
- Domande con IG > 0: **100.00%**
- Flusso monotono: **100.0%**

| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |
|---|---|---:|---:|---:|---|---:|---|---|---:|---:|
| S001 | 1\| DDC | 40 | 8 | 80.0% | 1\| DDC | 54.4% | si | si | 8 | 8 |
| S002 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 60 | 15 | 75.0% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 30.4% | si | si | 8 | 8 |
| S003 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 66 | 20 | 69.7% | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | 19.5% | si | si | 8 | 8 |
| S004 | Aborto, interruzione della gravidanza | 202 | 202 | 0.0% | Piometra | 3.1% | no | si | 8 | 8 |
| S005 | Acari dell'orecchio | 24 | 24 | 0.0% | Dermatite atopica | 8.3% | no | no | 8 | 8 |
| S006 | Accidenti cerebrovascolari | 88 | 18 | 79.5% | Lacerazioni corneali e sclerali | 6.9% | no | si | 8 | 8 |
| S007 | Acidosi Metabolica | 10 | 3 | 70.0% | Acidosi Metabolica | 61.1% | si | si | 8 | 8 |
| S008 | Acne: gatti | 7 | 7 | 0.0% | Piodermite | 45.0% | no | si | 8 | 8 |
| S009 | Acquisita la Manovra Portosistemica | 46 | 3 | 93.5% | 1\| DDC | 33.7% | no | si | 8 | 8 |
| S010 | Addome acuto | 1 | 1 | 0.0% | Addome acuto | 100.0% | si | si | 0 | 0 |
| S011 | Adenite sebacea, granulomatosa | 7 | 3 | 57.1% | Adenite sebacea, granulomatosa | 83.2% | si | si | 8 | 8 |
| S012 | Adenocarcinoma del sacco anale | 120 | 120 | 0.0% | Tumori mastocitari | 2.2% | no | si | 8 | 8 |
| S013 | Adenocarcinoma della tiroide: cani | 1 | 1 | 0.0% | Adenocarcinoma della tiroide: cani | 100.0% | si | si | 0 | 0 |
| S014 | Adenocarcinoma nasale | 1 | 1 | 0.0% | Adenocarcinoma nasale | 100.0% | si | si | 0 | 0 |
| S015 | Adenocarcinoma renale | 23 | 3 | 87.0% | Adenocarcinoma renale | 97.4% | si | si | 8 | 8 |
| S016 | Adenocarcinoma, Pancreas | 3 | 3 | 0.0% | Adenocarcinoma, Pancreas | 91.4% | si | si | 8 | 8 |
| S017 | Adenoma epatocellulare | 1 | 1 | 0.0% | Adenoma epatocellulare | 100.0% | si | si | 0 | 0 |
| S018 | Aggressione verso gli esseri umani: gatti | 1 | 1 | 0.0% | Aggressione verso gli esseri umani: gatti | 100.0% | si | si | 0 | 0 |
| S019 | Aggressione verso i bambini: cani | 2 | 2 | 0.0% | Aggressione verso i bambini: cani | 98.9% | si | si | 4 | 4 |
| S020 | Aggressione verso persone familiari: cani | 17 | 3 | 82.4% | Aggressione verso persone familiari: cani | 88.2% | si | si | 8 | 8 |
| S021 | Aggressione, aggressione intergatto | 4 | 4 | 0.0% | Aggressione, aggressione intergatto | 87.5% | si | si | 3 | 3 |
| S022 | Aggressione, protezione del cibo e delle risorse: cani | 17 | 3 | 82.4% | Aggressione verso persone familiari: cani | 47.4% | no | si | 8 | 8 |
| S023 | Aggressività, Panoramica: Cani | 1 | 1 | 0.0% | Aggressività, Panoramica: Cani | 100.0% | si | si | 0 | 0 |
| S024 | Aggressività, Panoramica: Gatti | 21 | 21 | 0.0% | Paura e aggressività nelle visite veterinarie: gatti | 11.9% | no | no | 8 | 8 |
| S025 | Alcalosi metabolica | 2 | 2 | 0.0% | Alcalosi metabolica | 98.6% | si | si | 3 | 3 |
| S026 | Allevamento, tempistica | 88 | 14 | 84.1% | Uveite anteriore: cani | 8.2% | no | si | 8 | 8 |
| S027 | Alopecia non infiammatoria: cani | 31 | 4 | 87.1% | Alopecia non infiammatoria: cani | 50.9% | si | si | 8 | 8 |
| S028 | Alopecia paraneoplastica felina | 35 | 15 | 57.1% | Alopecia paraneoplastica felina | 9.0% | si | si | 8 | 8 |
| S029 | Alopecia—Gatti | 19 | 19 | 0.0% | Dermatite atopica | 14.3% | no | si | 8 | 8 |
| S030 | Amiloide epatica | 2 | 2 | 0.0% | Amiloide epatica | 99.8% | si | si | 5 | 5 |
| S031 | Amiloidosi | 3 | 3 | 0.0% | Amiloidosi | 99.7% | si | si | 8 | 8 |
| S032 | Anafilassi | 20 | 20 | 0.0% | Anafilassi | 95.7% | si | si | 8 | 8 |
| S033 | Anemia da malattia renale cronica | 2 | 2 | 0.0% | Anemia da malattia renale cronica | 99.9% | si | si | 8 | 8 |
| S034 | Anemia immunomediata | 4 | 4 | 0.0% | Anemia immunomediata | 97.6% | si | si | 6 | 6 |
| S035 | Anemia, aplastica | 3 | 3 | 0.0% | Anemia, aplastica | 99.1% | si | si | 6 | 6 |
| S036 | Anemia, carenza di ferro | 1 | 1 | 0.0% | Anemia, carenza di ferro | 100.0% | si | si | 0 | 0 |
| S037 | Anemia, non rigenerativa | 2 | 2 | 0.0% | Anemia, non rigenerativa | 89.1% | si | si | 8 | 8 |
| S038 | Anemia, rigenerativa | 2 | 2 | 0.0% | Anemia, rigenerativa | 99.1% | si | si | 3 | 3 |
| S039 | Anfetamine e tossicosi da farmaci ADD/ADHD | 21 | 6 | 71.4% | Anfetamine e tossicosi da farmaci ADD/ADHD | 44.1% | si | si | 8 | 8 |
| S040 | Anomalia vascolare portosistemica, congenita | 1 | 1 | 0.0% | Anomalia vascolare portosistemica, congenita | 100.0% | si | si | 0 | 0 |
| S041 | Anomalie oculari congenite | 32 | 4 | 87.5% | Anomalie oculari congenite | 89.0% | si | si | 8 | 8 |
| S042 | Ansia da viaggio in macchina: cani e gatti | 25 | 8 | 68.0% | Ansia da viaggio in macchina: cani e gatti | 71.4% | si | si | 8 | 8 |
| S043 | Ansimare e Tachipnea | 22 | 5 | 77.3% | Ansimare e Tachipnea | 78.0% | si | si | 8 | 8 |
| S044 | Appestare | 4 | 4 | 0.0% | Tossicosi da glicole etilenico | 50.5% | no | si | 8 | 8 |
| S045 | Aritmia sinusale | 1 | 1 | 0.0% | Aritmia sinusale | 100.0% | si | si | 0 | 0 |
| S046 | Arresto atriale | 34 | 9 | 73.5% | Bradicardia sinusale | 18.2% | no | si | 8 | 8 |
| S047 | Arresto sinusale e blocco senoatriale | 34 | 34 | 0.0% | Sindrome del seno malato | 18.4% | no | no | 8 | 8 |
| S048 | Artrite, settico | 1 | 1 | 0.0% | Artrite, settico | 100.0% | si | si | 0 | 0 |
| S049 | Ascesso | 2 | 2 | 0.0% | Ascesso | 99.9% | si | si | 6 | 6 |
| S050 | Ascite | 2 | 2 | 0.0% | Ascite | 90.3% | si | si | 8 | 8 |
| S051 | Asma, bronchite – Gatti | 19 | 19 | 0.0% | Asma, bronchite – Gatti | 88.2% | si | si | 8 | 8 |
| S052 | Aspergillosi nasale | 1 | 1 | 0.0% | Aspergillosi nasale | 100.0% | si | si | 0 | 0 |
| S053 | Aspergillosi, invasiva disseminata | 1 | 1 | 0.0% | Aspergillosi, invasiva disseminata | 100.0% | si | si | 0 | 0 |
| S054 | Azotemia e Uremia | 32 | 4 | 87.5% | Azotemia e Uremia | 76.7% | si | si | 8 | 8 |
| S055 | Bartonellosi | 1 | 1 | 0.0% | Bartonellosi | 100.0% | si | si | 0 | 0 |
| S056 | Blastomicosi | 11 | 11 | 0.0% | Blastomicosi | 91.3% | si | si | 8 | 8 |
| S057 | Blefarite | 7 | 7 | 0.0% | Blefarite | 73.0% | si | si | 8 | 8 |
| S058 | Blocco atrioventricolare completo (terzo grado) | 1 | 1 | 0.0% | Blocco atrioventricolare completo (terzo grado) | 100.0% | si | si | 0 | 0 |
| S059 | Blocco atrioventricolare di primo grado | 2 | 2 | 0.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 52.5% | no | si | 2 | 2 |
| S060 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 2 | 2 | 0.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo I | 91.8% | si | si | 2 | 2 |
| S061 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 1 | 1 | 0.0% | Blocco atrioventricolare di secondo grado – Mobitz tipo II | 100.0% | si | si | 0 | 0 |
| S062 | Botulismo | 1 | 1 | 0.0% | Botulismo | 100.0% | si | si | 0 | 0 |
| S063 | Bradicardia sinusale | 3 | 3 | 0.0% | Bradicardia sinusale | 98.7% | si | si | 5 | 5 |
| S064 | Bronchiectasie | 64 | 5 | 92.2% | Linfoma: gatti | 25.7% | no | si | 8 | 8 |
| S065 | Bronchite cronica | 31 | 4 | 87.1% | Bronchite cronica | 38.0% | si | si | 8 | 8 |
| S066 | Brucellosi | 1 | 1 | 0.0% | Brucellosi | 100.0% | si | si | 0 | 0 |
| S067 | Campilobatteriosi | 105 | 39 | 62.9% | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | 5.0% | no | no | 8 | 8 |
| S068 | Carcinoide e sindrome carcinoide | 30 | 5 | 83.3% | Carcinoide e sindrome carcinoide | 88.5% | si | si | 8 | 8 |
| S069 | Carcinoma a cellule di transizione | 14 | 4 | 71.4% | Carcinoma a cellule di transizione | 49.4% | si | si | 8 | 8 |
| S070 | Carcinoma a cellule squamose del piano nasale | 20 | 20 | 0.0% | Carcinoma a cellule squamose del piano nasale | 29.2% | si | si | 8 | 8 |
| S071 | Carcinoma a cellule squamose, lingua | 13 | 3 | 76.9% | Carcinoma a cellule squamose, lingua | 97.3% | si | si | 8 | 8 |
| S072 | Carcinoma a cellule squamose, orecchio | 1 | 1 | 0.0% | Carcinoma a cellule squamose, orecchio | 100.0% | si | si | 0 | 0 |
| S073 | Carcinoma a cellule squamose, polmone | 1 | 1 | 0.0% | Carcinoma a cellule squamose, polmone | 100.0% | si | si | 0 | 0 |
| S074 | Cardiomiopatia dilatativa – Gatti | 66 | 3 | 95.5% | Cardiomiopatia dilatativa – Gatti | 34.4% | si | si | 8 | 8 |
| S075 | Cardiomiopatia Dilatativa: Cani | 1 | 1 | 0.0% | Cardiomiopatia Dilatativa: Cani | 100.0% | si | si | 0 | 0 |
| S076 | Cardiomiopatia ipertrofica – Gatti | 1 | 1 | 0.0% | Cardiomiopatia ipertrofica – Gatti | 100.0% | si | si | 0 | 0 |
| S077 | Cardiomiopatia ipertrofica: cani | 31 | 13 | 58.1% | Blastomicosi | 20.9% | no | si | 8 | 8 |
| S078 | Cardiomiopatia restrittiva: gatti | 66 | 66 | 0.0% | Polmonite batterica | 3.2% | no | si | 8 | 8 |
| S079 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 39 | 12 | 69.2% | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | 21.0% | si | si | 8 | 8 |
| S080 | Carenza del fattore della coagulazione | 35 | 12 | 65.7% | Carenza del fattore della coagulazione | 14.1% | si | si | 8 | 8 |
| S081 | Carenza di cobalamina | 20 | 6 | 70.0% | Carenza di cobalamina | 78.8% | si | si | 8 | 8 |
| S082 | Carenza di fosfofruttochinasi | 1 | 1 | 0.0% | Carenza di fosfofruttochinasi | 100.0% | si | si | 0 | 0 |
| S083 | Chemodectoma | 4 | 4 | 0.0% | Chemodectoma | 90.8% | si | si | 8 | 8 |
| S084 | Cheratite ulcerosa | 42 | 3 | 92.9% | Cheratite ulcerosa | 47.2% | si | si | 8 | 8 |
| S085 | Cheratite, non ulcerosa | 32 | 4 | 87.5% | Cheratite, non ulcerosa | 76.5% | si | si | 8 | 8 |
| S086 | Cheratocongiuntivite secca | 32 | 6 | 81.3% | Cheratocongiuntivite secca | 21.2% | si | si | 8 | 8 |
| S087 | Chilotorace | 55 | 55 | 0.0% | Chilotorace | 4.8% | si | si | 8 | 8 |
| S088 | Cianosi | 1 | 1 | 0.0% | Cianosi | 100.0% | si | si | 0 | 0 |
| S089 | Cimurro canino | 68 | 15 | 77.9% | Cimurro canino | 34.3% | si | si | 8 | 8 |
| S090 | Cirrosi e fibrosi del fegato | 25 | 7 | 72.0% | Cirrosi e fibrosi del fegato | 92.7% | si | si | 8 | 8 |
| S091 | Cisti subaracnoidea (diverticolo aracnoideo) | 1 | 1 | 0.0% | Cisti subaracnoidea (diverticolo aracnoideo) | 100.0% | si | si | 0 | 0 |
| S092 | Citauxzoonosi | 19 | 3 | 84.2% | Citauxzoonosi | 80.1% | si | si | 8 | 8 |
| S093 | Clamidiosi: gatti | 19 | 4 | 78.9% | Infezioni respiratorie feline (superiori). | 32.7% | no | si | 8 | 8 |
| S094 | Coagulopatia della malattia epatica | 10 | 4 | 60.0% | Coagulopatia della malattia epatica | 44.9% | si | si | 8 | 8 |
| S095 | Coccidioidomicosi | 2 | 2 | 0.0% | Coccidioidomicosi | 98.7% | si | si | 3 | 3 |
| S096 | Coccidiosi | 25 | 3 | 88.0% | Coccidiosi | 97.0% | si | si | 8 | 8 |
| S097 | Colecistite e coledochite | 40 | 15 | 62.5% | Sindrome da colangite/colangioepatite | 7.6% | no | si | 8 | 8 |
| S098 | Colelitiasi | 3 | 3 | 0.0% | Colelitiasi | 45.9% | si | si | 8 | 8 |
| S099 | Colibacillosi | 1 | 1 | 0.0% | Colibacillosi | 100.0% | si | si | 0 | 0 |
| S100 | Colite e proctite | 13 | 13 | 0.0% | Colite e proctite | 23.0% | si | si | 8 | 8 |
| S101 | Collasso tracheale | 20 | 5 | 75.0% | Collasso tracheale | 72.9% | si | si | 8 | 8 |
| S102 | Colle diisocianiche | 10 | 3 | 70.0% | Colle diisocianiche | 97.7% | si | si | 8 | 8 |
| S103 | Colpo di calore e ipertermia | 25 | 3 | 88.0% | Colpo di calore e ipertermia | 84.4% | si | si | 8 | 8 |
| S104 | Complessi ventricolari prematuri | 4 | 4 | 0.0% | Complessi ventricolari prematuri | 45.1% | si | si | 8 | 8 |
| S105 | Comportamento di marcatura, vagabondaggio e monta: gatti | 4 | 4 | 0.0% | Comportamento di marcatura, vagabondaggio e monta: gatti | 76.8% | si | si | 8 | 8 |
| S106 | Comportamento distruttivo: cani | 4 | 4 | 0.0% | Comportamento distruttivo: cani | 83.8% | si | si | 7 | 7 |
| S107 | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | 50 | 7 | 86.0% | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | 28.7% | si | si | 8 | 8 |
| S108 | Condrosarcoma, seni nasali e paranasali | 3 | 3 | 0.0% | Condrosarcoma, seni nasali e paranasali | 50.0% | si | si | 5 | 5 |
| S109 | Convulsioni (convulsioni, stato epilettico) - Cani | 18 | 5 | 72.2% | Convulsioni (convulsioni, stato epilettico) - Cani | 62.3% | si | si | 8 | 8 |
| S110 | Convulsioni (convulsioni, stato epilettico) - Gatti | 19 | 5 | 73.7% | Convulsioni (convulsioni, stato epilettico) - Gatti | 81.9% | si | si | 8 | 8 |
| S111 | Coprofagia e Pica | 24 | 3 | 87.5% | Coprofagia e Pica | 84.4% | si | si | 8 | 8 |
| S112 | Corioretinite | 30 | 9 | 70.0% | Corioretinite | 17.7% | si | si | 8 | 8 |
| S113 | Criptococcosi | 24 | 24 | 0.0% | Criptococcosi | 95.9% | si | si | 8 | 8 |
| S114 | Criptorchidismo | 1 | 1 | 0.0% | Criptorchidismo | 100.0% | si | si | 0 | 0 |
| S115 | Danno renale acuto | 62 | 3 | 95.2% | Danno renale acuto | 49.3% | si | si | 8 | 8 |
| S116 | Debolezza/collasso indotto dall'esercizio fisico nei Labrador Retriever | 1 | 1 | 0.0% | Debolezza/collasso indotto dall'esercizio fisico nei Labrador Retriever | 100.0% | si | si | 0 | 0 |
| S117 | Degenerazione retinica | 32 | 32 | 0.0% | Aggressività, Panoramica: Cani | 29.7% | no | si | 8 | 8 |
| S118 | Demodicosi | 24 | 24 | 0.0% | Dermatite atopica | 11.6% | no | no | 8 | 8 |
| S119 | Dente/Denti scoloriti | 8 | 8 | 0.0% | Amiloide epatica | 12.7% | no | si | 6 | 6 |
| S120 | Dermatite atopica | 20 | 3 | 85.0% | Dermatite atopica | 50.5% | si | si | 8 | 8 |

## Casi critici (Top-3 miss)

### S005 - Acari dell'orecchio
- Init: 24 | Final: 24 | Riduzione: 0.0%
- Top1: Dermatite atopica (8.3%)
- Trace: pustole=>skip (24->24, IG 0.82) | prurito=>yes (24->24, IG 1.00) | ulcere=>skip (24->24, IG 0.92) | alopecia=>skip (24->24, IG 0.91) | nodulo=>skip (24->24, IG 0.87) | congiuntivite=>skip (24->24, IG 0.77)

### S024 - Aggressività, Panoramica: Gatti
- Init: 21 | Final: 21 | Riduzione: 0.0%
- Top1: Paura e aggressività nelle visite veterinarie: gatti (11.9%)
- Trace: ansia=>yes (21->21, IG 1.00) | dolore=>skip (21->21, IG 0.70) | salivazione=>skip (21->21, IG 0.37) | tremori=>skip (21->21, IG 0.39) | diarrea=>skip (21->21, IG 0.52) | tosse=>skip (21->21, IG 0.42)

### S047 - Arresto sinusale e blocco senoatriale
- Init: 34 | Final: 34 | Riduzione: 0.0%
- Top1: Sindrome del seno malato (18.4%)
- Trace: tosse=>skip (34->34, IG 0.98) | collasso=>skip (34->34, IG 0.93) | debolezza=>yes (34->34, IG 1.00) | debolezza sincope=>yes (34->34, IG 0.74) | sincope debolezza=>skip (34->34, IG 0.42) | convulsioni=>skip (34->34, IG 0.74)

### S067 - Campilobatteriosi
- Init: 105 | Final: 39 | Riduzione: 62.9%
- Top1: Aborto spontaneo (interruzione precoce della gravidanza) - Cani (5.0%)
- Trace: anoressia=>yes (105->105, IG 1.00) | Poliuria e polidipsia=>skip (105->105, IG 0.52) | disidratazione=>skip (105->105, IG 0.95) | ittero=>skip (105->105, IG 0.80) | scolo=>skip (105->105, IG 0.88) | depressione=>skip (105->105, IG 0.86)

### S118 - Demodicosi
- Init: 24 | Final: 24 | Riduzione: 0.0%
- Top1: Dermatite atopica (11.6%)
- Trace: pustole=>skip (24->24, IG 0.82) | prurito=>yes (24->24, IG 1.00) | ulcere=>skip (24->24, IG 0.92) | alopecia=>yes (24->24, IG 0.91) | nodulo=>skip (24->24, IG 0.89) | congiuntivite=>skip (24->24, IG 0.78)
