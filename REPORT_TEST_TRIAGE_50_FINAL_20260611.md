# REPORT TEST TRIAGE (50 CASI REALI ONLINE)

- Data: 2026-06-11T14:53:12.805Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Casi: `triage_cases_50_case_reports.json`
- Esito globale: **50/50 OK** | Parziali: 0 | KO: 0
- Flusso triage valido: **50/50**
- Match patologia attesa (top-10): **50/50**
- Match patologia attesa (top-5): **50/50**
- Match patologia attesa (top-1): **49/50**
- Normalizzazione probabilita (somma=100): **50/50**
- Riduzione media candidati: **87%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|---|
| CR01 | Pancreatite canina / necrosi pancreatica incapsulata | 281 | 110 | 61% | poliuria e polidipsia | Mucocele della cistifellea (14.0%) | 1 | si | no | OK |
| CR02 | Pancreatite canina | 258 | 33 | 87% | poliuria e polidipsia | Aborto spontaneo (interruzione precoce della gravidanza) - Cani (5.7%) | 1 | si | no | OK |
| CR03 | Pancreatite canina / torsione pancreatica | 224 | 26 | 88% | poliuria e polidipsia | Addome acuto (15.4%) | 1 | si | no | OK |
| CR04 | Ostruzione biliare extraepatica / massa duodenale | 281 | 22 | 92% | poliuria e polidipsia | Adenocarcinoma, Pancreas (9.1%) | 1 | si | no | OK |
| CR05 | Intussuscezione gastrica | 281 | 16 | 94% | poliuria e polidipsia | Ascite (20.7%) | 1 | si | no | OK |
| CR06 | Helicobacter spp. / gastrite | 210 | 23 | 89% | poliuria e polidipsia | Sarcoma dei tessuti molli (31.2%) | 1 | si | no | OK |
| CR07 | Intussuscezione gastrica | 261 | 96 | 63% | poliuria e polidipsia | Aspergillosi, invasiva disseminata (5.0%) | 1 | si | no | OK |
| CR08 | Gastroenterite eosinofila | 154 | 11 | 93% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (10.9%) | 1 | si | no | OK |
| CR09 | Neoplasia pancreatica / carcinoma pancreatico | 255 | 20 | 92% | poliuria e polidipsia | Amiloidosi (9.0%) | 1 | si | no | OK |
| CR10 | Malattia idiopatica delle basse vie urinarie feline | 66 | 15 | 77% | pollachiuria | Infezione del tratto urinario inferiore, batterica (89.0%) | 1 | si | no | OK |
| CR11 | Urolitiasi da struvite nel gatto | 62 | 4 | 94% | pollachiuria | Infezione del tratto urinario inferiore, batterica (39.9%) | 1 | si | no | OK |
| CR12 | Tossicosi del giglio / danno renale acuto | 202 | 3 | 99% | poliuria e polidipsia | Nefrotossicità indotta da farmaci (70.8%) | 1 | si | no | OK |
| CR13 | Tossicosi da FANS / ibuprofene | 202 | 18 | 91% | poliuria e polidipsia | Nefrotossicità indotta da farmaci (35.2%) | 1 | si | no | OK |
| CR14 | Tossicosi da minoxidil / edema polmonare non cardiogeno | 191 | 7 | 96% | poliuria e polidipsia | Tossicosi antidepressiva – Triciclici (41.7%) | 1 | si | no | OK |
| CR15 | Tossicosi da baclofen | 188 | 32 | 83% | poliuria e polidipsia | Anfetamine e tossicosi da farmaci ADD/ADHD (11.7%) | 1 | si | no | OK |
| CR16 | Tossicosi da tramadolo / sindrome serotoninergica | 60 | 5 | 92% | atassia | Anfetamine e tossicosi da farmaci ADD/ADHD (43.7%) | 1 | si | no | OK |
| CR17 | Tossicosi da organofosfati/piretroidi | 34 | 5 | 85% | atassia | Anfetamine e tossicosi da farmaci ADD/ADHD (23.7%) | 1 | si | no | OK |
| CR18 | Tossicosi da FANS / ibuprofene | 228 | 28 | 88% | poliuria e polidipsia | Infestazione da trematodi epatici (18.6%) | 2 | no | no | OK |
| CR19 | Tossicosi da pseudoefedrina/fenilefrina | 24 | 5 | 79% | sincope | Anfetamine e tossicosi da farmaci ADD/ADHD (40.4%) | 1 | si | no | OK |
| CR20 | Metaemoglobinemia | 228 | 7 | 97% | dispnea | Tossicosi antidepressiva – Triciclici (74.3%) | 1 | si | no | OK |
| CR21 | Tossicosi da cioccolato | 228 | 5 | 98% | poliuria e polidipsia | Tossicosi da cioccolato (77.2%) | 1 | si | no | OK |
| CR22 | Tossicosi da FANS / carprofene | 224 | 18 | 92% | poliuria e polidipsia | Infestazione da trematodi epatici (15.6%) | 1 | si | no | OK |
| CR23 | Ipertensione polmonare | 107 | 13 | 88% | tosse | Fibrillazione atriale e flutter atriale (17.3%) | 1 | si | no | OK |
| CR24 | Polmonite / consolidamento polmonare | 98 | 15 | 85% | dispnea | Linfoma: cani (20.2%) | 1 | si | no | OK |
| CR25 | Babesiosi con distress respiratorio acuto | 162 | 5 | 97% | anoressia | Leptospirosi (38.4%) | 1 | si | no | OK |
| CR26 | Piotorace | 108 | 5 | 95% | tosse | Anfetamine e tossicosi da farmaci ADD/ADHD (30.0%) | 1 | si | no | OK |
| CR27 | Toxoplasmosi respiratoria | 108 | 16 | 85% | tosse | Coccidioidomicosi (12.4%) | 1 | si | no | OK |
| CR28 | Collasso tracheale | 92 | 41 | 55% | dispnea | Polmonite, funghi (8.3%) | 1 | si | no | OK |
| CR29 | Linfoma felino con ostruzione delle alte vie aeree | 84 | 3 | 96% | tosse | Infezioni respiratorie feline (superiori). (70.8%) | 1 | si | no | OK |
| CR30 | Ipertensione polmonare / stenosi vena polmonare | 108 | 38 | 65% | tosse | Ipertensione polmonare (44.3%) | 1 | si | no | OK |
| CR31 | Malformazione cardiovascolare / drenaggio venoso polmonare anomalo | 268 | 13 | 95% | tosse | Displasia della valvola atrioventricolare (21.9%) | 1 | si | no | OK |
| CR32 | Sincope | 50 | 14 | 72% | tosse | Ipertensione polmonare (27.7%) | 1 | si | no | OK |
| CR33 | Sincope da deglutizione | 77 | 5 | 94% | tosse | Malattie della laringe (82.7%) | 1 | si | no | OK |
| CR34 | Torsione del lobo polmonare / sincope tussiva | 98 | 13 | 87% | dispnea | Malattia di Chagas (tripanosomiasi americana) (26.3%) | 1 | si | no | OK |
| CR35 | Malattia mitralica degenerativa / rottura atriale | 106 | 8 | 92% | mucose | Chemodectoma (18.6%) | 1 | si | no | OK |
| CR36 | Ipotiroidismo / crisi mixedematosa | 223 | 29 | 87% | poliuria e polidipsia | Mixedema e coma mixedema (13.7%) | 1 | si | no | OK |
| CR37 | Diabete mellito con complicazioni / blocco atrioventricolare | 87 | 8 | 91% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (15.0%) | 1 | si | no | OK |
| CR38 | Iperadrenocorticismo canino | 87 | 2 | 98% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (55.0%) | 1 | si | no | OK |
| CR39 | Diabete Mellito Con Stato Iperglicemico Iperosmolare | 87 | 18 | 79% | poliuria e polidipsia | Malattia renale cronica (8.3%) | 1 | si | no | OK |
| CR40 | Diabete insipido / polidipsia primaria | 79 | 3 | 96% | poliuria e polidipsia | Epatopatia associata al rame (72.5%) | 1 | si | no | OK |
| CR41 | Iperaldosteronismo primario | 131 | 3 | 98% | Poliuria e polidipsia | Ipertensione arteriosa sistemica (59.3%) | 1 | si | no | OK |
| CR42 | Linfoma renale felino | 122 | 16 | 87% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (20.1%) | 1 | si | no | OK |
| CR43 | Diabete insipido centrale | 72 | 3 | 96% | poliuria e polidipsia | Iperosmolarità (69.0%) | 1 | si | no | OK |
| CR44 | Malformazione neurologica / meningoencefalocele | 116 | 4 | 97% | atassia | Peritonite Infettiva Felina (FIP) (57.7%) | 1 | si | no | OK |
| CR45 | Epilessia / malformazione tipo Dandy-Walker | 125 | 3 | 98% | atassia | Encefalite (37.9%) | 1 | si | no | OK |
| CR46 | Ipoadrenocorticismo / demielinizzazione osmotica | 281 | 29 | 90% | poliuria e polidipsia | Tossicosi da aspirina (27.4%) | 1 | si | no | OK |
| CR47 | Epilessia / stato epilettico | 87 | 15 | 83% | poliuria e polidipsia | Sindrome del seno malato (14.9%) | 1 | si | no | OK |
| CR48 | Reazione avversa a farmaco / dermatite immunomediata | 9 | 4 | 56% | foruncolosi | Vasculite cutanea (38.6%) | 1 | si | no | OK |
| CR49 | Dermatite parassitaria da Leporacarus | 42 | 4 | 90% | alopecia | Dermatosi, esfoliativa (37.2%) | 1 | si | no | OK |
| CR50 | Demodicosi / dermatite da Malassezia | 37 | 3 | 92% | circolare | Reazioni alimentari, dermatologiche (48.9%) | 1 | si | no | OK |

## Fonti online usate
- CR01 Pancreatite canina / necrosi pancreatica incapsulata: https://pmc.ncbi.nlm.nih.gov/articles/PMC11927101/
- CR02 Pancreatite canina: https://pmc.ncbi.nlm.nih.gov/articles/PMC2808289/
- CR03 Pancreatite canina / torsione pancreatica: https://pmc.ncbi.nlm.nih.gov/articles/PMC4399732/
- CR04 Ostruzione biliare extraepatica / massa duodenale: https://pmc.ncbi.nlm.nih.gov/articles/PMC12540088/
- CR05 Intussuscezione gastrica: https://pmc.ncbi.nlm.nih.gov/articles/PMC7296876/
- CR06 Helicobacter spp. / gastrite: https://pmc.ncbi.nlm.nih.gov/articles/PMC9372449/
- CR07 Intussuscezione gastrica: https://pmc.ncbi.nlm.nih.gov/articles/PMC9677410/
- CR08 Gastroenterite eosinofila: https://pmc.ncbi.nlm.nih.gov/articles/PMC10507168/
- CR09 Neoplasia pancreatica / carcinoma pancreatico: https://pmc.ncbi.nlm.nih.gov/articles/PMC11322092/
- CR10 Malattia idiopatica delle basse vie urinarie feline: https://pmc.ncbi.nlm.nih.gov/articles/PMC8062804/
- CR11 Urolitiasi da struvite nel gatto: https://pmc.ncbi.nlm.nih.gov/articles/PMC12375161/
- CR12 Tossicosi del giglio / danno renale acuto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10354244/
- CR13 Tossicosi da FANS / ibuprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC9218894/
- CR14 Tossicosi da minoxidil / edema polmonare non cardiogeno: https://pmc.ncbi.nlm.nih.gov/articles/PMC11296221/
- CR15 Tossicosi da baclofen: https://pmc.ncbi.nlm.nih.gov/articles/PMC8312170/
- CR16 Tossicosi da tramadolo / sindrome serotoninergica: https://pmc.ncbi.nlm.nih.gov/articles/PMC11148885/
- CR17 Tossicosi da organofosfati/piretroidi: https://pmc.ncbi.nlm.nih.gov/articles/PMC8488412/
- CR18 Tossicosi da FANS / ibuprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC13000437/
- CR19 Tossicosi da pseudoefedrina/fenilefrina: https://pmc.ncbi.nlm.nih.gov/articles/PMC3377463/
- CR20 Metaemoglobinemia: https://pmc.ncbi.nlm.nih.gov/articles/PMC12152687/
- CR21 Tossicosi da cioccolato: https://pmc.ncbi.nlm.nih.gov/articles/PMC12477733/
- CR22 Tossicosi da FANS / carprofene: https://pmc.ncbi.nlm.nih.gov/articles/PMC9790471/
- CR23 Ipertensione polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC6282261/
- CR24 Polmonite / consolidamento polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC10752369/
- CR25 Babesiosi con distress respiratorio acuto: https://pmc.ncbi.nlm.nih.gov/articles/PMC9361806/
- CR26 Piotorace: https://pmc.ncbi.nlm.nih.gov/articles/PMC12071059/
- CR27 Toxoplasmosi respiratoria: https://pmc.ncbi.nlm.nih.gov/articles/PMC10818954/
- CR28 Collasso tracheale: https://pmc.ncbi.nlm.nih.gov/articles/PMC9297796/
- CR29 Linfoma felino con ostruzione delle alte vie aeree: https://pmc.ncbi.nlm.nih.gov/articles/PMC6656815/
- CR30 Ipertensione polmonare / stenosi vena polmonare: https://pmc.ncbi.nlm.nih.gov/articles/PMC12020107/
- CR31 Malformazione cardiovascolare / drenaggio venoso polmonare anomalo: https://pmc.ncbi.nlm.nih.gov/articles/PMC7694797/
- CR32 Sincope: https://pmc.ncbi.nlm.nih.gov/articles/PMC9597924/
- CR33 Sincope da deglutizione: https://pmc.ncbi.nlm.nih.gov/articles/PMC5880826/
- CR34 Torsione del lobo polmonare / sincope tussiva: https://pmc.ncbi.nlm.nih.gov/articles/PMC3095166/
- CR35 Malattia mitralica degenerativa / rottura atriale: https://pmc.ncbi.nlm.nih.gov/articles/PMC12833564/
- CR36 Ipotiroidismo / crisi mixedematosa: https://pmc.ncbi.nlm.nih.gov/articles/PMC12752831/
- CR37 Diabete mellito con complicazioni / blocco atrioventricolare: https://pmc.ncbi.nlm.nih.gov/articles/PMC12309405/
- CR38 Iperadrenocorticismo canino: https://pmc.ncbi.nlm.nih.gov/articles/PMC4137925/
- CR39 Diabete Mellito Con Stato Iperglicemico Iperosmolare: https://pmc.ncbi.nlm.nih.gov/articles/PMC9484192/
- CR40 Diabete insipido / polidipsia primaria: https://pmc.ncbi.nlm.nih.gov/articles/PMC5362011/
- CR41 Iperaldosteronismo primario: https://pmc.ncbi.nlm.nih.gov/articles/PMC11092530/
- CR42 Linfoma renale felino: https://pmc.ncbi.nlm.nih.gov/articles/PMC11132148/
- CR43 Diabete insipido centrale: https://pmc.ncbi.nlm.nih.gov/articles/PMC7934035/
- CR44 Malformazione neurologica / meningoencefalocele: https://pmc.ncbi.nlm.nih.gov/articles/PMC7472124/
- CR45 Epilessia / malformazione tipo Dandy-Walker: https://pmc.ncbi.nlm.nih.gov/articles/PMC10291414/
- CR46 Ipoadrenocorticismo / demielinizzazione osmotica: https://pmc.ncbi.nlm.nih.gov/articles/PMC9247564/
- CR47 Epilessia / stato epilettico: https://pmc.ncbi.nlm.nih.gov/articles/PMC11185869/
- CR48 Reazione avversa a farmaco / dermatite immunomediata: https://pmc.ncbi.nlm.nih.gov/articles/PMC9478576/
- CR49 Dermatite parassitaria da Leporacarus: https://pmc.ncbi.nlm.nih.gov/articles/PMC7786979/
- CR50 Demodicosi / dermatite da Malassezia: https://pmc.ncbi.nlm.nih.gov/articles/PMC2654875/
