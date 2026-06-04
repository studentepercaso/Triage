# REPORT TEST TRIAGE (20 CASI REALI ONLINE)

- Data: 2026-02-22T14:57:58.607Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi: `triage_cases_20_nuovi_online.json`
- Esito globale: **9/20 OK** | Parziali: 11 | KO: 0
- Flusso triage valido: **20/20**
- Match patologia attesa (top-10): **9/20**
- Normalizzazione probabilita (somma=100): **20/20**
- Riduzione media candidati: **85%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|
| N01 | Dilatazione gastrica e sindrome del volvolo | 94 | 7 | 93% | versamento | Dilatazione gastrica e sindrome del volvolo (72.5%) | si | no | OK |
| N02 | Intussuscezione | 225 | 47 | 79% | diarrea | Panleucopenia felina (7.2%) | no | no | PARZIALE |
| N03 | Giardiasi | 149 | 6 | 96% | vomito | Carenza di cobalamina (21.2%) | no | no | PARZIALE |
| N04 | Peritonite Infettiva Felina (FIP) | 113 | 14 | 88% | inappetenza | Peritonite Infettiva Felina (FIP) (14.6%) | si | no | OK |
| N05 | Infezione da virus della leucemia felina (FeLV). | 125 | 16 | 87% | febbre | Ittero (37.6%) | si | no | OK |
| N06 | Infezione da virus dell'immunodeficienza felina (FIV). | 125 | 7 | 94% | febbre | Leucemia Linfocitica Cronica (25.8%) | si | no | OK |
| N07 | Infezione da Calicivirus felino (continua) | 22 | 10 | 55% | congiuntiva | Ehrlichiosi e anaplasmosi (63.6%) | no | no | PARZIALE |
| N08 | Infezione da herpesvirus felino (continua) | 22 | 7 | 68% | congiuntiva | Clamidiosi: gatti (38.4%) | no | no | PARZIALE |
| N09 | Epatite canina infettiva (virale). | 122 | 14 | 89% | inappetenza | Addome acuto (17.0%) | no | no | PARZIALE |
| N10 | Leishmaniosi | 131 | 16 | 88% | inappetenza | Sindrome epatocutanea (11.2%) | no | no | PARZIALE |
| N11 | Demodicosi | 35 | 4 | 89% | prurito | Demodicosi (53.3%) | si | no | OK |
| N12 | Dermatofitosi | 41 | 10 | 76% | prurito | Piodermite (37.7%) | no | no | PARZIALE |
| N13 | Paralisi da morso di zecca | 117 | 12 | 90% | letargia | Toxoplasmosi (54.5%) | no | no | PARZIALE |
| N14 | Urolitiasi, ossalato di calcio | 65 | 6 | 91% | disuria | Infezione del tratto urinario inferiore, batterica (23.2%) | no | no | PARZIALE |
| N15 | Urolitiasi, Struvite – Gatti (continua) | 62 | 13 | 79% | ematuria | Infezione del tratto urinario inferiore, batterica (17.8%) | si | no | OK |
| N16 | Torsione splenica | 163 | 5 | 97% | vomito | Ulcerazione/erosione gastroduodenale (29.6%) | si | no | OK |
| N17 | Bronchite cronica | 69 | 20 | 71% | dispnea | Carcinoma a cellule squamose, polmone (16.2%) | no | no | PARZIALE |
| N18 | Polmonite batterica | 77 | 16 | 79% | tosse | Polmonite eosinofila (20.2%) | si | no | OK |
| N19 | Miastenia grave | 117 | 7 | 94% | letargia | Chemodectoma (49.1%) | si | no | OK |
| N20 | Epilessia genetica (idiopatica): cani | 101 | 6 | 94% | atassia | Anfetamine e tossicosi da farmaci ADD/ADHD (46.3%) | no | no | PARZIALE |

## Casi non OK

### N02 - Intussuscezione
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/gastrointestinal-obstruction-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Panleucopenia felina (7.2%) ; Malattia renale cronica (7.1%) ; Ileo (6.1%) ; Tossicosi da piombo (6.0%) ; Epatite canina infettiva (virale). (5.3%)
- Traccia domande: diarrea=>yes (225->80) | febbre=>skip (80->80) | polidipsia=>skip (80->80) | poliuria=>skip (80->80) | letargia=>yes (80->47) | disidratazione=>skip (47->47) | ittero=>skip (47->47) | convulsioni=>skip (47->47)

### N03 - Giardiasi
- Fonte: https://www.merckvetmanual.com/digestive-system/giardiasis-giardia/giardiasis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carenza di cobalamina (21.2%) ; Flatulenza (21.2%) ; Diarrea, reattiva agli antibiotici (17.9%) ; Disbiosi dell'intestino tenue (17.9%) ; Reazioni alimentari (gastrointestinali), avverse (17.6%)
- Traccia domande: vomito=>yes (149->81) | febbre=>skip (81->81) | letargia=>skip (81->81) | polidipsia=>skip (81->81) | inappetenza=>skip (81->81) | poliuria=>skip (81->81) | melena=>skip (81->81) | disidratazione=>skip (81->81)

### N07 - Infezione da Calicivirus felino (continua)
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ehrlichiosi e anaplasmosi (63.6%) ; Clamidiosi: gatti (9.9%) ; Linfoma: gatti (7.3%) ; Febbre maculosa delle Montagne Rocciose (7.1%) ; Leptospirosi (5.1%)
- Traccia domande: congiuntiva=>skip (22->22) | tosse=>skip (22->22) | inappetenza=>yes (22->10) | melena=>skip (10->10) | mucose=>skip (10->10) | zoppia=>skip (10->10) | dispnea=>skip (10->10) | ematemesi=>skip (10->10)

### N08 - Infezione da herpesvirus felino (continua)
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Clamidiosi: gatti (38.4%) ; Infezione da virus della leucemia felina (FeLV). (20.0%) ; Febbre maculosa delle Montagne Rocciose (19.5%) ; Leptospirosi (13.9%) ; Micoplasmosi (6.0%)
- Traccia domande: congiuntiva=>yes (22->7) | tosse=>skip (7->7) | ematuria=>skip (7->7) | melena=>skip (7->7) | dispnea=>skip (7->7) | zoppia=>skip (7->7) | inappetenza=>skip (7->7) | edema=>skip (7->7)

### N09 - Epatite canina infettiva (virale).
- Fonte: https://www.merckvetmanual.com/generalized-conditions/infectious-canine-hepatitis/infectious-canine-hepatitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Addome acuto (17.0%) ; Toxoplasmosi (14.4%) ; Epatite granulomatosa (12.4%) ; Anemia immunomediata (10.7%) ; Ittero (10.3%)
- Traccia domande: inappetenza=>skip (122->122) | letargia=>skip (122->122) | vomito=>yes (122->52) | convulsioni=>skip (52->52) | poliuria=>skip (52->52) | polidipsia=>skip (52->52) | ittero=>yes (52->14) | epatomegalia=>skip (14->14)

### N10 - Leishmaniosi
- Fonte: https://www.merckvetmanual.com/infectious-diseases/leishmaniosis/leishmaniosis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Sindrome epatocutanea (11.2%) ; Tumori mastocitari (11.2%) ; Renomegalia (11.0%) ; Carcinoma a cellule squamose, polmone (10.9%) ; Glucagonoma (10.9%)
- Traccia domande: inappetenza=>skip (131->131) | diarrea=>skip (131->131) | vomito=>skip (131->131) | letargia=>yes (131->54) | poliuria=>skip (54->54) | polidipsia=>skip (54->54) | versamento=>skip (54->54) | febbre=>skip (54->54)

### N12 - Dermatofitosi
- Fonte: https://www.merckvetmanual.com/integumentary-system/dermatophytosis/dermatophytosis-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Piodermite (37.7%) ; Dermatosi, esfoliativa (8.4%) ; Dermatite da Malassezia (8.2%) ; Dermatosi erosive o ulcerative (8.1%) ; Pododermite (8.1%)
- Traccia domande: prurito=>yes (41->19) | squame=>yes (19->10) | foruncolosi=>skip (10->10) | stomatite=>skip (10->10) | congiuntiva=>skip (10->10) | edema=>skip (10->10) | febbre=>skip (10->10)

### N13 - Paralisi da morso di zecca
- Fonte: https://www.merckvetmanual.com/nervous-system/tick-paralysis/tick-paralysis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Toxoplasmosi (54.5%) ; Ipertensione arteriosa sistemica (9.0%) ; Ipoparatiroidismo (8.9%) ; Tossicosi da veleno di ragno: vedova nera (8.7%) ; Tossicosi da ivermectina e altri lattoni macrociclici (8.7%)
- Traccia domande: letargia=>skip (117->117) | vomito=>yes (117->51) | diarrea=>skip (51->51) | poliuria=>skip (51->51) | polidipsia=>skip (51->51) | inappetenza=>skip (51->51) | convulsioni=>skip (51->51) | disidratazione=>skip (51->51)

### N14 - Urolitiasi, ossalato di calcio
- Fonte: https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Infezione del tratto urinario inferiore, batterica (23.2%) ; Parassiti delle vie urinarie (22.5%) ; Infezione del tratto urinario inferiore, fungina (19.2%) ; Carcinoma a cellule di transizione (16.3%) ; Pielonefrite (16.1%)
- Traccia domande: disuria=>yes (65->17) | stranguria=>yes (17->6) | febbre=>skip (6->6) | inappetenza=>skip (6->6) | vomito=>skip (6->6)

### N17 - Bronchite cronica
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/tracheobronchitis-bronchitis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, polmone (16.2%) ; Chemodectoma (16.0%) ; Ipertensione polmonare (13.4%) ; Versamento pleurico (13.3%) ; Tossicosi rodenticida: anticoagulanti (10.2%)
- Traccia domande: dispnea=>yes (69->37) | sincope=>skip (37->37) | inappetenza=>skip (37->37) | febbre=>skip (37->37) | letargia=>yes (37->20) | edema=>skip (20->20) | atassia=>skip (20->20) | diarrea=>skip (20->20)

### N20 - Epilessia genetica (idiopatica): cani
- Fonte: https://www.merckvetmanual.com/nervous-system/epilepsy-in-small-animals/epilepsy-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Anfetamine e tossicosi da farmaci ADD/ADHD (46.3%) ; Tossicosi da antidepressivi: SSRI e SNRI (23.0%) ; Tossicosi da piretrina e piretroide (13.5%) ; Tossicosi da oppiacei/oppioidi (6.2%) ; Tossicosi da glicole etilenico (6.0%)
- Traccia domande: atassia=>yes (101->39) | inappetenza=>skip (39->39) | febbre=>skip (39->39) | vomito=>skip (39->39) | dispnea=>skip (39->39) | diarrea=>skip (39->39) | letargia=>yes (39->27) | poliuria=>skip (27->27)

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
