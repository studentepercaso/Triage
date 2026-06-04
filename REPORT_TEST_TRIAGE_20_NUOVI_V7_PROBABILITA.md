# REPORT TEST TRIAGE (20 CASI REALI ONLINE)

- Data: 2026-02-22T13:56:32.910Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json`
- Casi: `triage_cases_20_nuovi_online.json`
- Esito globale: **2/20 OK** | Parziali: 18 | KO: 0
- Flusso triage valido: **20/20**
- Match patologia attesa (top-10): **2/20**
- Normalizzazione probabilita (somma=100): **20/20**
- Riduzione media candidati: **89%**

| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso | Generic? | Stato |
|---|---|---:|---:|---:|---|---|---|---|---|
| N01 | Dilatazione gastrica e sindrome del volvolo | 33 | 1 | 97% | ascite | Dilatazione gastrica e sindrome del volvolo (100.0%) | si | no | OK |
| N02 | Intussuscezione | 86 | 5 | 94% | diarrea | Tossicosi da piombo (30.7%) | no | no | PARZIALE |
| N03 | Giardiasi | 51 | 17 | 67% | polidipsia | Tumori mastocitari (9.1%) | no | no | PARZIALE |
| N04 | Peritonite Infettiva Felina (FIP) | 59 | 1 | 98% | convulsioni | Epatite granulomatosa (100.0%) | no | no | PARZIALE |
| N05 | Infezione da virus della leucemia felina (FeLV). | 97 | 15 | 85% | febbre | Ehrlichiosi e anaplasmosi (9.9%) | no | no | PARZIALE |
| N06 | Infezione da virus dell'immunodeficienza felina (FIV). | 97 | 2 | 98% | febbre | Leucemia Linfocitica Cronica (65.5%) | no | no | PARZIALE |
| N07 | Infezione da Calicivirus felino (continua) | 21 | 6 | 71% | tosse | Ehrlichiosi e anaplasmosi (24.8%) | no | no | PARZIALE |
| N08 | Infezione da herpesvirus felino (continua) | 21 | 3 | 86% | tosse | Clamidiosi: gatti (53.4%) | no | no | PARZIALE |
| N09 | Epatite canina infettiva (virale). | 62 | 3 | 95% | convulsioni | Addome acuto (40.3%) | no | no | PARZIALE |
| N10 | Leishmaniosi | 82 | 5 | 94% | diarrea | Sindrome epatocutanea (23.0%) | no | no | PARZIALE |
| N11 | Demodicosi | 18 | 1 | 94% | prurito | Piodermite (100.0%) | no | no | PARZIALE |
| N12 | Dermatofitosi | 34 | 3 | 91% | prurito | Dermatosi, esfoliativa (34.4%) | no | no | PARZIALE |
| N13 | Paralisi da morso di zecca | 88 | 1 | 99% | letargia | Toxoplasmosi (100.0%) | no | no | PARZIALE |
| N14 | Urolitiasi, ossalato di calcio | 14 | 3 | 79% | pollachiuria | Infezione del tratto urinario inferiore, batterica (35.8%) | no | no | PARZIALE |
| N15 | Urolitiasi, Struvite – Gatti (continua) | 10 | 3 | 70% | pollachiuria | Infezione del tratto urinario inferiore, batterica (35.8%) | no | no | PARZIALE |
| N16 | Torsione splenica | 22 | 1 | 95% | melena | Ulcerazione/erosione gastroduodenale (100.0%) | no | no | PARZIALE |
| N17 | Bronchite cronica | 35 | 7 | 80% | tachipnea | Carcinoma a cellule squamose, polmone (19.9%) | no | no | PARZIALE |
| N18 | Polmonite batterica | 57 | 4 | 93% | tosse | Polmonite eosinofila (56.8%) | si | no | OK |
| N19 | Miastenia grave | 70 | 1 | 99% | letargia | Malattia del pericardio (100.0%) | no | no | PARZIALE |
| N20 | Epilessia genetica (idiopatica): cani | 53 | 2 | 96% | atassia | Anfetamine e tossicosi da farmaci ADD/ADHD (50.8%) | no | no | PARZIALE |

## Casi non OK

### N02 - Intussuscezione
- Fonte: https://www.merckvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/gastrointestinal-obstruction-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Tossicosi da piombo (30.7%) ; Epatite canina infettiva (virale). (27.0%) ; Panleucopenia felina (26.4%) ; Epatite, suppurativa e ascesso epatico (8.0%) ; Epatite granulomatosa (7.8%)
- Traccia domande: diarrea=>yes (86->42) | polidipsia=>skip (42->42) | febbre=>skip (42->42) | poliuria=>skip (42->42) | disidratazione=>skip (42->42) | melena=>skip (42->42) | letargia=>yes (42->25) | ittero=>skip (25->25)

### N03 - Giardiasi
- Fonte: https://www.merckvetmanual.com/digestive-system/giardiasis-giardia/giardiasis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Tumori mastocitari (9.1%) ; Malattia renale cronica (8.6%) ; Ileo (7.4%) ; Diarrea infettiva felina (7.4%) ; Carenza di cobalamina (7.1%)
- Traccia domande: polidipsia=>skip (51->51) | poliuria=>skip (51->51) | letargia=>skip (51->51) | febbre=>skip (51->51) | disidratazione=>skip (51->51) | anoressia=>skip (51->51) | melena=>skip (51->51) | ittero=>skip (51->51)

### N04 - Peritonite Infettiva Felina (FIP)
- Fonte: https://www.merckvetmanual.com/generalized-conditions/feline-infectious-peritonitis/overview-of-feline-infectious-peritonitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Epatite granulomatosa (100.0%)
- Traccia domande: convulsioni=>skip (59->59) | atassia=>skip (59->59) | letargia=>yes (59->29) | depressione=>skip (29->29) | diarrea=>skip (29->29) | dispnea=>skip (29->29) | vomito=>skip (29->29) | disidratazione=>skip (29->29)

### N05 - Infezione da virus della leucemia felina (FeLV).
- Fonte: https://www.merckvetmanual.com/infectious-diseases/feline-leukemia-virus/feline-leukemia-virus-disease
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ehrlichiosi e anaplasmosi (9.9%) ; Appestare (9.8%) ; Glomerulonefrite (9.8%) ; Sindrome ipereosinofila (HES) (9.6%) ; Leucemia Linfocitica Cronica (9.6%)
- Traccia domande: febbre=>yes (97->47) | atassia=>skip (47->47) | depressione=>skip (47->47) | convulsioni=>skip (47->47) | diarrea=>skip (47->47) | poliuria=>skip (47->47) | polidipsia=>skip (47->47) | dispnea=>skip (47->47)

### N06 - Infezione da virus dell'immunodeficienza felina (FIV).
- Fonte: https://www.merckvetmanual.com/cat-owners/disorders-affecting-multiple-body-systems-of-cats/feline-immunodeficiency-virus-fiv
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Leucemia Linfocitica Cronica (65.5%) ; Linfoma: gatti (34.5%)
- Traccia domande: febbre=>yes (97->47) | atassia=>skip (47->47) | depressione=>skip (47->47) | convulsioni=>skip (47->47) | diarrea=>skip (47->47) | poliuria=>skip (47->47) | polidipsia=>skip (47->47) | dispnea=>skip (47->47)

### N07 - Infezione da Calicivirus felino (continua)
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ehrlichiosi e anaplasmosi (24.8%) ; Clamidiosi: gatti (24.0%) ; Linfoma: gatti (17.5%) ; Febbre maculosa delle Montagne Rocciose (17.1%) ; Leptospirosi (12.2%)
- Traccia domande: tosse=>skip (21->21) | febbre=>yes (21->9) | linfoadenomegalia=>skip (9->9) | melena=>skip (9->9) | zoppia=>skip (9->9) | atassia=>skip (9->9) | dispnea=>skip (9->9) | ematochezia=>skip (9->9)

### N08 - Infezione da herpesvirus felino (continua)
- Fonte: https://www.merckvetmanual.com/respiratory-system/respiratory-diseases-of-small-animals/feline-respiratory-disease-complex
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Clamidiosi: gatti (53.4%) ; Febbre maculosa delle Montagne Rocciose (27.2%) ; Leptospirosi (19.4%)
- Traccia domande: tosse=>skip (21->21) | febbre=>yes (21->9) | linfoadenomegalia=>skip (9->9) | melena=>skip (9->9) | zoppia=>skip (9->9) | atassia=>skip (9->9) | dispnea=>skip (9->9) | ematochezia=>skip (9->9)

### N09 - Epatite canina infettiva (virale).
- Fonte: https://www.merckvetmanual.com/generalized-conditions/infectious-canine-hepatitis/infectious-canine-hepatitis
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Addome acuto (40.3%) ; Epatite, suppurativa e ascesso epatico (30.2%) ; Epatite granulomatosa (29.5%)
- Traccia domande: convulsioni=>skip (62->62) | atassia=>skip (62->62) | letargia=>skip (62->62) | anoressia=>skip (62->62) | depressione=>skip (62->62) | vomito=>yes (62->28) | poliuria=>skip (28->28) | polidipsia=>skip (28->28)

### N10 - Leishmaniosi
- Fonte: https://www.merckvetmanual.com/infectious-diseases/leishmaniosis/leishmaniosis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Sindrome epatocutanea (23.0%) ; Tumori mastocitari (23.0%) ; Glucagonoma (22.3%) ; Linfoma: cani (16.0%) ; Micosi cutanee profonde (15.7%)
- Traccia domande: diarrea=>skip (82->82) | letargia=>yes (82->41) | poliuria=>skip (41->41) | polidipsia=>skip (41->41) | ittero=>skip (41->41) | dispnea=>skip (41->41) | febbre=>skip (41->41) | edema=>skip (41->41)

### N11 - Demodicosi
- Fonte: https://www.merckvetmanual.com/integumentary-system/mange/mange-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Piodermite (100.0%)
- Traccia domande: prurito=>yes (18->9) | febbre=>skip (9->9)

### N12 - Dermatofitosi
- Fonte: https://www.merckvetmanual.com/integumentary-system/dermatophytosis/dermatophytosis-in-dogs-and-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Dermatosi, esfoliativa (34.4%) ; Dermatosi erosive o ulcerative (32.8%) ; Pododermite (32.8%)
- Traccia domande: prurito=>yes (34->18) | edema=>skip (18->18) | diarrea=>skip (18->18) | febbre=>skip (18->18) | vomito=>skip (18->18) | ascite=>skip (18->18) | convulsioni=>skip (18->18) | letargia=>skip (18->18)

### N13 - Paralisi da morso di zecca
- Fonte: https://www.merckvetmanual.com/nervous-system/tick-paralysis/tick-paralysis-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Toxoplasmosi (100.0%)
- Traccia domande: letargia=>skip (88->88) | anoressia=>skip (88->88) | vomito=>yes (88->46) | diarrea=>skip (46->46) | poliuria=>skip (46->46) | polidipsia=>skip (46->46) | convulsioni=>skip (46->46) | febbre=>skip (46->46)

### N14 - Urolitiasi, ossalato di calcio
- Fonte: https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Infezione del tratto urinario inferiore, batterica (35.8%) ; Parassiti delle vie urinarie (34.7%) ; Infezione del tratto urinario inferiore, fungina (29.5%)
- Traccia domande: pollachiuria=>yes (14->6) | stranguria=>yes (6->3)

### N15 - Urolitiasi, Struvite – Gatti (continua)
- Fonte: https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-cats
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Infezione del tratto urinario inferiore, batterica (35.8%) ; Parassiti delle vie urinarie (34.7%) ; Infezione del tratto urinario inferiore, fungina (29.5%)
- Traccia domande: pollachiuria=>yes (10->7) | febbre=>skip (7->7)

### N16 - Torsione splenica
- Fonte: https://www.acvs.org/small-animal/twisted-spleen/
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Ulcerazione/erosione gastroduodenale (100.0%)
- Traccia domande: melena=>skip (22->22) | ittero=>skip (22->22) | diarrea=>skip (22->22) | tachipnea=>skip (22->22) | distensione=>skip (22->22) | ematemesi=>skip (22->22) | letargia=>skip (22->22) | anoressia=>skip (22->22)

### N17 - Bronchite cronica
- Fonte: https://www.merckvetmanual.com/dog-owners/lung-and-airway-disorders-of-dogs/tracheobronchitis-bronchitis-in-dogs
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Carcinoma a cellule squamose, polmone (19.9%) ; Chemodectoma (19.6%) ; Versamento pleurico (16.3%) ; Tossicosi rodenticida: anticoagulanti (12.5%) ; Ipertensione polmonare (11.7%)
- Traccia domande: tachipnea=>skip (35->35) | edema=>skip (35->35) | distensione=>skip (35->35) | letargia=>yes (35->18) | anoressia=>skip (18->18) | sincope=>skip (18->18) | vomito=>skip (18->18) | diarrea=>skip (18->18)

### N19 - Miastenia grave
- Fonte: https://www.merckvetmanual.com/nervous-system/diseases-of-the-peripheral-nerves-and-neuromuscular-junction/inflammatory-disorders-of-the-peripheral-nerves-and-neuromuscular-junction-in-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Malattia del pericardio (100.0%)
- Traccia domande: letargia=>skip (70->70) | anoressia=>skip (70->70) | vomito=>skip (70->70) | convulsioni=>skip (70->70) | diarrea=>skip (70->70) | febbre=>skip (70->70) | tosse=>yes (70->14) | distensione=>skip (14->14)

### N20 - Epilessia genetica (idiopatica): cani
- Fonte: https://www.merckvetmanual.com/nervous-system/epilepsy-in-small-animals/epilepsy-in-small-animals
- Stato: PARZIALE
- Flusso: OK | Match: KO | ProbSum: 100
- Top candidati: Anfetamine e tossicosi da farmaci ADD/ADHD (50.8%) ; Tossicosi da antidepressivi: SSRI e SNRI (49.2%)
- Traccia domande: atassia=>yes (53->28) | depressione=>skip (28->28) | anoressia=>skip (28->28) | dispnea=>skip (28->28) | vomito=>skip (28->28) | letargia=>yes (28->19) | diarrea=>skip (19->19) | tosse=>skip (19->19)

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
