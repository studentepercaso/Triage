# REPORT TEST TRIAGE (20 CASI REALI ONLINE)

- Data: 2026-02-22T14:19:30.151Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi: `triage_cases_20_nuovi_online.json`
- Esito globale: **10/20 OK** | Parziali: 10 | KO: 0
- Flusso triage valido: **20/20**
- Match patologia attesa (top-10): **10/20**
- Normalizzazione probabilita (somma=100): **20/20**
- Riduzione media candidati: **85%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|
| N01 | Dilatazione gastrica e sindrome del volvolo | 94 | 2 | 98% | versamento | Dilatazione gastrica e sindrome del volvolo (86.3%) | si | no | OK |
| N02 | Intussuscezione | 225 | 47 | 79% | diarrea | Panleucopenia felina (4.0%) | no | no | PARZIALE |
| N03 | Giardiasi | 150 | 82 | 45% | vomito | Epatite canina infettiva (virale). (1.9%) | no | no | PARZIALE |
| N04 | Peritonite Infettiva Felina (FIP) | 113 | 14 | 88% | depressione | Peritonite Infettiva Felina (FIP) (14.0%) | si | no | OK |
| N05 | Infezione da virus della leucemia felina (FeLV). | 125 | 16 | 87% | febbre | Infezione da virus dell’immunodeficienza felina (FIV). (16.1%) | si | no | OK |
| N06 | Infezione da virus dell'immunodeficienza felina (FIV). | 125 | 2 | 98% | febbre | Infezione da virus dell’immunodeficienza felina (FIV). (50.2%) | si | no | OK |
| N07 | Infezione da Calicivirus felino (continua) | 22 | 10 | 55% | congiuntiva | Ehrlichiosi e anaplasmosi (14.5%) | si | no | OK |
| N08 | Infezione da herpesvirus felino (continua) | 22 | 7 | 68% | congiuntiva | Clamidiosi: gatti (20.2%) | no | no | PARZIALE |
| N09 | Epatite canina infettiva (virale). | 122 | 14 | 89% | depressione | Mucocele della cistifellea (11.3%) | no | no | PARZIALE |
| N10 | Leishmaniosi | 131 | 1 | 99% | inappetenza | Carcinoma a cellule squamose, polmone (100.0%) | no | no | PARZIALE |
| N11 | Demodicosi | 35 | 4 | 89% | prurito | Demodicosi (31.5%) | si | no | OK |
| N12 | Dermatofitosi | 41 | 10 | 76% | prurito | Dermatosi, esfoliativa (12.4%) | no | no | PARZIALE |
| N13 | Paralisi da morso di zecca | 117 | 2 | 98% | depressione | Toxoplasmosi (57.8%) | no | no | PARZIALE |
| N14 | Urolitiasi, ossalato di calcio | 65 | 1 | 98% | disuria | Pielonefrite (100.0%) | no | no | PARZIALE |
| N15 | Urolitiasi, Struvite – Gatti (continua) | 62 | 13 | 79% | ematuria | Infezione del tratto urinario inferiore, batterica (17.8%) | si | no | OK |
| N16 | Torsione splenica | 163 | 5 | 97% | vomito | Ulcerazione/erosione gastroduodenale (27.0%) | si | no | OK |
| N17 | Bronchite cronica | 69 | 20 | 71% | dispnea | Tossicosi da oli essenziali (7.9%) | no | no | PARZIALE |
| N18 | Polmonite batterica | 77 | 5 | 94% | tosse | Polmonite eosinofila (27.3%) | si | no | OK |
| N19 | Miastenia grave | 117 | 7 | 94% | depressione | Miopatia, non infiammatoria-metabolica (16.7%) | si | no | OK |
| N20 | Epilessia genetica (idiopatica): cani | 101 | 6 | 94% | atassia | Anfetamine e tossicosi da farmaci ADD/ADHD (28.1%) | no | no | PARZIALE |

## Casi non OK

### N02 - Intussuscezione
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/gastrointestinal-obstruction-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Panleucopenia felina (4.0%) ; Anfetamine e tossicosi da farmaci ADD/ADHD (3.4%) ; Appestare (3.3%) ; Tossicosi da antidepressivi: SSRI e SNRI (3.3%) ; Acidosi Metabolica (3.2%)
- Traccia domande: diarrea=>yes (225->81) | febbre=>skip (81->81) | polidipsia=>skip (81->81) | depressione=>yes (81->47) | poliuria=>skip (47->47) | disidratazione=>skip (47->47) | ittero=>skip (47->47) | convulsioni=>skip (47->47)

### N03 - Giardiasi
- Fonte: https://www.merckvetmanual.com/digestive-system/giardiasis-giardia/giardiasis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatite canina infettiva (virale). (1.9%) ; Polmonite interstiziale (1.9%) ; Tumori mastocitari (1.9%) ; Panleucopenia felina (1.8%) ; Campilobatteriosi (1.8%)
- Traccia domande: vomito=>yes (150->82) | febbre=>skip (82->82) | depressione=>skip (82->82) | melena=>skip (82->82) | polidipsia=>skip (82->82) | poliuria=>skip (82->82) | disidratazione=>skip (82->82) | convulsioni=>skip (82->82)

### N08 - Infezione da herpesvirus felino (continua)
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Clamidiosi: gatti (20.2%) ; Micoplasmosi (19.7%) ; Epifora (14.9%) ; Febbre maculosa delle Montagne Rocciose (14.4%) ; Infezione da virus della leucemia felina (FeLV). (10.5%)
- Traccia domande: congiuntiva=>yes (22->7) | tosse=>skip (7->7) | ematuria=>skip (7->7) | melena=>skip (7->7) | dispnea=>skip (7->7) | zoppia=>skip (7->7) | edema=>skip (7->7) | inappetenza=>skip (7->7)

### N09 - Epatite canina infettiva (virale).
- Fonte: https://www.merckvetmanual.com/generalized-conditions/infectious-canine-hepatitis/infectious-canine-hepatitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Mucocele della cistifellea (11.3%) ; Adenocarcinoma, Pancreas (11.0%) ; Addome acuto (9.2%) ; Toxoplasmosi (7.8%) ; Epatite, suppurativa e ascesso epatico (6.9%)
- Traccia domande: depressione=>skip (122->122) | inappetenza=>skip (122->122) | vomito=>yes (122->52) | convulsioni=>skip (52->52) | poliuria=>skip (52->52) | polidipsia=>skip (52->52) | ittero=>yes (52->14) | epatomegalia=>skip (14->14)

### N10 - Leishmaniosi
- Fonte: https://www.merckvetmanual.com/infectious-diseases/leishmaniosis/leishmaniosis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, polmone (100.0%)
- Traccia domande: inappetenza=>skip (131->131) | diarrea=>skip (131->131) | vomito=>skip (131->131) | depressione=>yes (131->53) | poliuria=>skip (53->53) | polidipsia=>skip (53->53) | versamento=>skip (53->53) | febbre=>skip (53->53)

### N12 - Dermatofitosi
- Fonte: https://www.merckvetmanual.com/integumentary-system/dermatophytosis/dermatophytosis-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Dermatosi, esfoliativa (12.4%) ; Dermatite da Malassezia (12.0%) ; Dermatosi erosive o ulcerative (11.8%) ; Pododermite (11.8%) ; Dermatite atopica (8.9%)
- Traccia domande: prurito=>yes (41->19) | squame=>yes (19->10) | foruncolosi=>skip (10->10) | stomatite=>skip (10->10) | congiuntiva=>skip (10->10) | edema=>skip (10->10) | febbre=>skip (10->10)

### N13 - Paralisi da morso di zecca
- Fonte: https://www.merckvetmanual.com/nervous-system/tick-paralysis/tick-paralysis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Toxoplasmosi (57.8%) ; Ipertensione arteriosa sistemica (42.2%)
- Traccia domande: depressione=>skip (117->117) | vomito=>yes (117->51) | diarrea=>skip (51->51) | poliuria=>skip (51->51) | polidipsia=>skip (51->51) | convulsioni=>skip (51->51) | disidratazione=>skip (51->51) | mucose=>skip (51->51)

### N14 - Urolitiasi, ossalato di calcio
- Fonte: https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Pielonefrite (100.0%)
- Traccia domande: disuria=>yes (65->17) | stranguria=>yes (17->6) | febbre=>skip (6->6) | inappetenza=>skip (6->6) | vomito=>skip (6->6)

### N17 - Bronchite cronica
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/tracheobronchitis-bronchitis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Tossicosi da oli essenziali (7.9%) ; Carcinoma a cellule squamose, polmone (6.9%) ; Chemodectoma (6.8%) ; Adenocarcinoma della tiroide: cani (6.7%) ; Tossicosi rodenticida: anticoagulanti (6.1%)
- Traccia domande: dispnea=>yes (69->37) | sincope=>skip (37->37) | inappetenza=>skip (37->37) | febbre=>skip (37->37) | depressione=>yes (37->20) | edema=>skip (20->20) | atassia=>skip (20->20) | diarrea=>skip (20->20)

### N20 - Epilessia genetica (idiopatica): cani
- Fonte: https://www.merckvetmanual.com/nervous-system/epilepsy-in-small-animals/epilepsy-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Anfetamine e tossicosi da farmaci ADD/ADHD (28.1%) ; Tossicosi da oppiacei/oppioidi (16.6%) ; Tossicosi da glicole etilenico (16.2%) ; Tossicosi da antidepressivi: SSRI e SNRI (13.9%) ; Tossicosi antidepressiva – Triciclici (13.7%)
- Traccia domande: atassia=>yes (101->39) | febbre=>skip (39->39) | vomito=>skip (39->39) | dispnea=>skip (39->39) | inappetenza=>skip (39->39) | diarrea=>skip (39->39) | depressione=>yes (39->27) | poliuria=>skip (27->27)

## Fonti online usate
- N01 Dilatazione gastrica e sindrome del volvolo: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/gastric-dilation-and-volvulus-in-small-animals
- N02 Intussuscezione: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/gastrointestinal-obstruction-in-small-animals
- N03 Giardiasi: https://www.merckvetmanual.com/digestive-system/giardiasis-giardia/giardiasis-in-animals
- N04 Peritonite Infettiva Felina (FIP): https://www.merckvetmanual.com/generalized-conditions/feline-infectious-peritonitis/overview-of-feline-infectious-peritonitis
- N05 Infezione da virus della leucemia felina (FeLV).: https://www.merckvetmanual.com/infectious-diseases/feline-leukemia-virus/feline-leukemia-virus-disease
- N06 Infezione da virus dell'immunodeficienza felina (FIV).: https://www.merckvetmanual.com/cat-owners/disorders-affecting-multiple-body-systems-of-cats/feline-immunodeficiency-virus-fiv
- N07 Infezione da Calicivirus felino (continua): https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- N08 Infezione da herpesvirus felino (continua): https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- N09 Epatite canina infettiva (virale).: https://www.merckvetmanual.com/generalized-conditions/infectious-canine-hepatitis/infectious-canine-hepatitis
- N10 Leishmaniosi: https://www.merckvetmanual.com/infectious-diseases/leishmaniosis/leishmaniosis-in-dogs
- N11 Demodicosi: https://www.merckvetmanual.com/integumentary-system/mange/mange-in-dogs-and-cats
- N12 Dermatofitosi: https://www.merckvetmanual.com/integumentary-system/dermatophytosis/dermatophytosis-in-dogs-and-cats
- N13 Paralisi da morso di zecca: https://www.merckvetmanual.com/nervous-system/tick-paralysis/tick-paralysis-in-animals
- N14 Urolitiasi, ossalato di calcio: https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-dogs
- N15 Urolitiasi, Struvite – Gatti (continua): https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-cats
- N16 Torsione splenica: https://www.acvs.org/small-animal/twisted-spleen/
- N17 Bronchite cronica: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/tracheobronchitis-bronchitis-in-dogs
- N18 Polmonite batterica: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/pneumonia-in-dogs-and-cats
- N19 Miastenia grave: https://www.merckvetmanual.com/nervous-system/diseases-of-the-peripheral-nerves-and-neuromuscular-junction/inflammatory-disorders-of-the-peripheral-nerves-and-neuromuscular-junction-in-animals
- N20 Epilessia genetica (idiopatica): cani: https://www.merckvetmanual.com/nervous-system/epilepsy-in-small-animals/epilepsy-in-small-animals
