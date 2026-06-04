# REPORT TEST TRIAGE (10 CASISTICHE REALI)

- Data: 2026-02-06T18:02:38.507Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json`
- Esito complessivo (flusso): 10/10 casi OK

| Caso | Patologia riferimento | Primo sintomo | Candidati iniziali | Prima domanda | Candidati finali | Riduzione | Esito |
|---|---|---|---:|---|---:|---:|---|
| R1 | Parvovirosi canina | vomitazioni | 79 | diarrea | 2 | 97% | OK |
| R2 | Leptospirosi canina | emesi | 107 | diarrea | 9 | 92% | OK |
| R3 | Ipertiroidismo felino | dimagrimento | 41 | diarrea | 7 | 83% | OK |
| R4 | Ostruzione uretrale felina | difficolta a urinare | 4 | palpazione | 1 | 75% | OK |
| R5 | Panleucopenia felina | vomito | 81 | diarrea | 8 | 90% | OK |
| R6 | Diabete mellito cane | pupd | 27 | febbre | 1 | 96% | OK |
| R7 | Diabete mellito gatto | beve molto | 29 | anoressia | 8 | 72% | OK |
| R8 | Cushing cane | poliuria | 31 | diarrea | 2 | 94% | OK |
| R9 | Piometra cane | letarggia | 75 | febbre | 9 | 88% | OK |
| R10 | Pancreatite cane | feci molli | 68 | perdita di peso | 3 | 96% | OK |

## R1 - Parvovirosi canina

- Fonte: https://www.msdvetmanual.com/digestive-system/diseases-of-the-stomach-and-intestines-in-small-animals/canine-parvovirus
- Flusso auto: diarrea=>yes (79->39) | febbre=>yes (39->17) | morte=>skip (17->17) | tachicardia=>skip (17->17) | poliuria=>skip (17->17) | polidipsia=>skip (17->17)
- Sintomi aggiunti: diarrea emorragica (17->2)
- Top candidati: Infezioni da coronavirus canino (99/100) ; Enterotossicosi da clostridi (53/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R2 - Leptospirosi canina

- Fonte: https://www.msdvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs
- Flusso auto: diarrea=>skip (107->107) | anoressia=>yes (107->60) | perdita di peso=>skip (60->60) | letargia=>yes (60->31) | poliuria=>yes (31->12) | tachipnea=>skip (12->12)
- Sintomi aggiunti: letargia (12->12) | anoressia (12->12) | poliuria (12->12) | polidipsia (12->12) | ittero (12->9)
- Top candidati: Epatopatia associata al rame (99/100) ; Infestazione da trematodi epatici (99/100) ; Ittero (99/100) ; Linfoma: cani (99/100) ; Mucocele della cistifellea (99/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R3 - Ipertiroidismo felino

- Fonte: https://www.msdvetmanual.com/endocrine-system/the-thyroid-gland/hyperthyroidism-in-animals
- Flusso auto: diarrea=>skip (41->41) | letargia=>skip (41->41) | vomito=>yes (41->22) | distensione=>skip (22->22) | poliuria=>yes (22->8) | ascite=>skip (8->8)
- Sintomi aggiunti: polifagia (8->8) | iperattivita (8->8) | vomito (8->7) | poliuria (7->7) | polidipsia (7->7)
- Top candidati: Amiloidosi (99/100) ; Feocromocitoma (99/100) ; Ipertensione arteriosa sistemica (99/100) ; Epatopatia associata al rame (81/100) ; Epatite granulomatosa (52/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R4 - Ostruzione uretrale felina

- Fonte: https://www.msdvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/obstructive-uropathy-in-dogs-and-cats
- Flusso auto: palpazione=>skip (4->4) | secrezione=>skip (4->4)
- Sintomi aggiunti: pollachiuria (4->4) | ematuria (4->3) | vomito (3->1)
- Top candidati: Parassiti delle vie urinarie (99/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R5 - Panleucopenia felina

- Fonte: https://www.msdvetmanual.com/generalized-conditions/feline-panleukopenia/feline-panleukopenia
- Flusso auto: diarrea=>yes (81->40) | letargia=>yes (40->23) | perdita di peso=>skip (23->23) | febbre=>yes (23->11) | morte=>skip (11->11) | poliuria=>skip (11->11)
- Sintomi aggiunti: febbre (11->11) | letargia (11->11) | anoressia (11->8) | diarrea (8->8)
- Top candidati: Infezioni da coronavirus canino (99/100) ; Appestare (77/100) ; Epatite granulomatosa (77/100) ; Epatite, suppurativa e ascesso epatico (77/100) ; Leptospirosi (77/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R6 - Diabete mellito cane

- Fonte: https://www.msdvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Flusso auto: febbre=>skip (27->27) | epatomegalia=>skip (27->27) | diarrea=>skip (27->27) | letargia=>yes (27->16) | ittero=>skip (16->16) | sanguinamento=>skip (16->16)
- Sintomi aggiunti: polifagia (16->1)
- Top candidati: Epatopatia vacuolare di tipo glicogeno (99/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R7 - Diabete mellito gatto

- Fonte: https://www.msdvetmanual.com/endocrine-system/the-pancreas/diabetes-mellitus-in-dogs-and-cats
- Flusso auto: anoressia=>skip (29->29) | letargia=>yes (29->16) | ittero=>skip (16->16) | epatomegalia=>skip (16->16) | perdita di peso=>yes (16->8) | distensione=>skip (8->8)
- Sintomi aggiunti: poliuria (8->8) | polifagia (8->8) | perdita peso (8->8) | letargia (8->8)
- Top candidati: Aspergillosi, invasiva disseminata (99/100) ; Glomerulonefrite (99/100) ; Epatite, suppurativa e ascesso epatico (90/100) ; Infestazione da trematodi epatici (90/100) ; Epatopatia associata al rame (76/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R8 - Cushing cane

- Fonte: https://www.msdvetmanual.com/endocrine-system/the-pituitary-gland/cushing-disease-pituitary-dependent-hyperadrenocorticism-in-animals
- Flusso auto: diarrea=>skip (31->31) | renale=>skip (31->31) | letargia=>yes (31->19) | perdita di peso=>skip (19->19) | convulsioni=>skip (19->19) | febbre=>skip (19->19)
- Sintomi aggiunti: polidipsia (19->19) | polifagia (19->2)
- Top candidati: Adenocarcinoma della tiroide: cani (99/100) ; Insulinoma (99/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R9 - Piometra cane

- Fonte: https://www.msdvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/cystic-endometrial-hyperplasia-pyometra-complex-in-small-animals
- Flusso auto: febbre=>yes (75->37) | convulsioni=>skip (37->37) | depressione=>skip (37->37) | diarrea=>skip (37->37) | atassia=>skip (37->37) | vomito=>yes (37->21)
- Sintomi aggiunti: vomito (21->21) | poliuria (21->10) | polidipsia (10->10) | anoressia (10->9) | febbre (9->9)
- Top candidati: Aspergillosi, invasiva disseminata (99/100) ; Ittero (99/100) ; Infestazione da trematodi epatici (79/100) ; Iperosmolarità (79/100) ; Linfoma: cani (79/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK

## R10 - Pancreatite cane

- Fonte: https://www.msdvetmanual.com/digestive-system/the-exocrine-pancreas/pancreatic-abscesses-in-dogs-and-cats
- Flusso auto: perdita di peso=>skip (68->68) | febbre=>skip (68->68) | letargia=>yes (68->30) | poliuria=>skip (30->30) | polidipsia=>skip (30->30) | convulsioni=>skip (30->30)
- Sintomi aggiunti: vomito (30->28) | dolore addominale (28->6) | anoressia (6->5) | letargia (5->5) | disidratazione (5->3)
- Top candidati: Epatite, suppurativa e ascesso epatico (99/100) ; Gastroenterite, sindrome da diarrea emorragica acuta (99/100) ; Panleucopenia felina (99/100)
- Check: initialCandidates=OK, firstQuestionWhenNeeded=OK, noGenericQuestions=OK, monotonicFlow=OK, finalNonZero=OK, narrowed=OK, meaningfulReduction=OK
