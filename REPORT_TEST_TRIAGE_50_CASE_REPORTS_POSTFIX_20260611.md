# REPORT TEST TRIAGE (50 CASI REALI ONLINE)

- Data: 2026-06-11T14:25:44.659Z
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
| CR01 | Pancreatite canina / necrosi pancreatica incapsulata | 269 | 106 | 61% | poliuria e polidipsia | Mucocele della cistifellea (14.2%) | 1 | si | no | OK |
| CR02 | Pancreatite canina | 247 | 31 | 87% | poliuria e polidipsia | Aborto spontaneo (interruzione precoce della gravidanza) - Cani (6.2%) | 1 | si | no | OK |
| CR03 | Pancreatite canina / torsione pancreatica | 212 | 25 | 88% | poliuria e polidipsia | Addome acuto (15.8%) | 1 | si | no | OK |
| CR04 | Ostruzione biliare extraepatica / massa duodenale | 269 | 21 | 92% | poliuria e polidipsia | Adenocarcinoma, Pancreas (9.2%) | 1 | si | no | OK |
| CR05 | Intussuscezione gastrica | 269 | 16 | 94% | poliuria e polidipsia | Ascite (20.7%) | 1 | si | no | OK |
| CR06 | Helicobacter spp. / gastrite | 199 | 23 | 88% | poliuria e polidipsia | Sarcoma dei tessuti molli (31.2%) | 1 | si | no | OK |
| CR07 | Intussuscezione gastrica | 255 | 95 | 63% | poliuria e polidipsia | Aspergillosi, invasiva disseminata (5.0%) | 1 | si | no | OK |
| CR08 | Gastroenterite eosinofila | 150 | 11 | 93% | Poliuria e polidipsia | Aspergillosi, invasiva disseminata (10.9%) | 1 | si | no | OK |
| CR09 | Neoplasia pancreatica / carcinoma pancreatico | 233 | 15 | 94% | poliuria e polidipsia | Amiloidosi (10.8%) | 1 | si | no | OK |
| CR10 | Malattia idiopatica delle basse vie urinarie feline | 64 | 15 | 77% | pollachiuria | Infezione del tratto urinario inferiore, batterica (89.0%) | 1 | si | no | OK |
| CR11 | Urolitiasi da struvite nel gatto | 61 | 4 | 93% | pollachiuria | Infezione del tratto urinario inferiore, batterica (39.9%) | 1 | si | no | OK |
| CR12 | Tossicosi del giglio / danno renale acuto | 195 | 3 | 98% | poliuria e polidipsia | Nefrotossicità indotta da farmaci (70.8%) | 1 | si | no | OK |
| CR13 | Tossicosi da FANS / ibuprofene | 195 | 27 | 86% | poliuria e polidipsia | Nefrotossicità indotta da farmaci (33.5%) | 1 | si | no | OK |
| CR14 | Tossicosi da minoxidil / edema polmonare non cardiogeno | 188 | 7 | 96% | poliuria e polidipsia | Tossicosi antidepressiva – Triciclici (41.7%) | 1 | si | no | OK |
| CR15 | Tossicosi da baclofen | 185 | 32 | 83% | poliuria e polidipsia | Anfetamine e tossicosi da farmaci ADD/ADHD (11.7%) | 1 | si | no | OK |
| CR16 | Tossicosi da tramadolo / sindrome serotoninergica | 59 | 5 | 92% | ptialismo | Anfetamine e tossicosi da farmaci ADD/ADHD (43.7%) | 1 | si | no | OK |
| CR17 | Tossicosi da organofosfati/piretroidi | 34 | 5 | 85% | ptialismo | Anfetamine e tossicosi da farmaci ADD/ADHD (23.7%) | 1 | si | no | OK |
| CR18 | Tossicosi da FANS / ibuprofene | 213 | 28 | 87% | poliuria e polidipsia | Infestazione da trematodi epatici (18.6%) | 2 | no | no | OK |
| CR19 | Tossicosi da pseudoefedrina/fenilefrina | 22 | 5 | 77% | sincope | Anfetamine e tossicosi da farmaci ADD/ADHD (40.4%) | 1 | si | no | OK |
| CR20 | Metaemoglobinemia | 213 | 14 | 93% | salivazione | Tossicosi antidepressiva – Triciclici (72.6%) | 1 | si | no | OK |
| CR21 | Tossicosi da cioccolato | 213 | 5 | 98% | poliuria e polidipsia | Tossicosi da cioccolato (77.2%) | 1 | si | no | OK |
| CR22 | Tossicosi da FANS / carprofene | 209 | 18 | 91% | poliuria e polidipsia | Infestazione da trematodi epatici (15.6%) | 1 | si | no | OK |
| CR23 | Ipertensione polmonare | 104 | 13 | 88% | tosse | Fibrillazione atriale e flutter atriale (17.3%) | 1 | si | no | OK |
| CR24 | Polmonite / consolidamento polmonare | 92 | 15 | 84% | dispnea | Linfoma: cani (20.2%) | 1 | si | no | OK |
| CR25 | Babesiosi con distress respiratorio acuto | 158 | 5 | 97% | anoressia | Leptospirosi (38.4%) | 1 | si | no | OK |
| CR26 | Piotorace | 105 | 5 | 95% | salivazione | Anfetamine e tossicosi da farmaci ADD/ADHD (30.0%) | 1 | si | no | OK |
| CR27 | Toxoplasmosi respiratoria | 105 | 16 | 85% | salivazione | Coccidioidomicosi (12.4%) | 1 | si | no | OK |
| CR28 | Collasso tracheale | 88 | 40 | 55% | dispnea | Polmonite, funghi (8.4%) | 1 | si | no | OK |
| CR29 | Linfoma felino con ostruzione delle alte vie aeree | 82 | 8 | 90% | tosse | Infezioni respiratorie feline (superiori). (59.7%) | 1 | si | no | OK |
| CR30 | Ipertensione polmonare / stenosi vena polmonare | 105 | 38 | 64% | salivazione | Ipertensione polmonare (44.3%) | 1 | si | no | OK |
| CR31 | Malformazione cardiovascolare / drenaggio venoso polmonare anomalo | 268 | 13 | 95% | tosse | Displasia della valvola atrioventricolare (21.9%) | 1 | si | no | OK |
| CR32 | Sincope | 47 | 17 | 64% | tosse | Ipertensione polmonare (24.3%) | 1 | si | no | OK |
| CR33 | Sincope da deglutizione | 72 | 5 | 93% | tosse | Malattie della laringe (82.7%) | 1 | si | no | OK |
| CR34 | Torsione del lobo polmonare / sincope tussiva | 92 | 13 | 86% | dispnea | Malattia di Chagas (tripanosomiasi americana) (26.3%) | 1 | si | no | OK |
| CR35 | Malattia mitralica degenerativa / rottura atriale | 102 | 7 | 93% | mucose | Chemodectoma (21.4%) | 1 | si | no | OK |
| CR36 | Ipotiroidismo / crisi mixedematosa | 215 | 29 | 87% | poliuria e polidipsia | Mixedema e coma mixedema (13.7%) | 1 | si | no | OK |
| CR37 | Diabete mellito con complicazioni / blocco atrioventricolare | 84 | 8 | 90% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (15.0%) | 1 | si | no | OK |
| CR38 | Iperadrenocorticismo canino | 84 | 2 | 98% | poliuria e polidipsia | Epatopatia vacuolare di tipo glicogeno (55.0%) | 1 | si | no | OK |
| CR39 | Diabete Mellito Con Stato Iperglicemico Iperosmolare | 84 | 17 | 80% | poliuria e polidipsia | Malattia renale cronica (8.4%) | 1 | si | no | OK |
| CR40 | Diabete insipido / polidipsia primaria | 78 | 3 | 96% | poliuria e polidipsia | Epatopatia associata al rame (72.5%) | 1 | si | no | OK |
| CR41 | Iperaldosteronismo primario | 113 | 3 | 97% | Poliuria e polidipsia | Ipertensione arteriosa sistemica (59.3%) | 1 | si | no | OK |
| CR42 | Linfoma renale felino | 98 | 13 | 87% | Poliuria e polidipsia | Amiloidosi (9.3%) | 1 | si | no | OK |
| CR43 | Diabete insipido centrale | 72 | 3 | 96% | poliuria e polidipsia | Iperosmolarità (69.0%) | 1 | si | no | OK |
| CR44 | Malformazione neurologica / meningoencefalocele | 116 | 4 | 97% | atassia | Peritonite Infettiva Felina (FIP) (57.7%) | 1 | si | no | OK |
| CR45 | Epilessia / malformazione tipo Dandy-Walker | 123 | 3 | 98% | atassia | Encefalite (37.9%) | 1 | si | no | OK |
| CR46 | Ipoadrenocorticismo / demielinizzazione osmotica | 269 | 29 | 89% | poliuria e polidipsia | Tossicosi da aspirina (27.4%) | 1 | si | no | OK |
| CR47 | Epilessia / stato epilettico | 87 | 15 | 83% | poliuria e polidipsia | Sindrome del seno malato (14.9%) | 1 | si | no | OK |
| CR48 | Reazione avversa a farmaco / dermatite immunomediata | 9 | 4 | 56% | ptialismo | Vasculite cutanea (38.6%) | 1 | si | no | OK |
| CR49 | Dermatite parassitaria da Leporacarus | 41 | 4 | 90% | alopecia | Dermatosi, esfoliativa (37.2%) | 1 | si | no | OK |
| CR50 | Demodicosi / dermatite da Malassezia | 35 | 3 | 91% | circolare | Reazioni alimentari, dermatologiche (48.9%) | 1 | si | no | OK |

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
