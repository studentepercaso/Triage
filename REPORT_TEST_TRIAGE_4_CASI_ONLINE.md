# REPORT TEST TRIAGE (4 CASISTICHE ONLINE)

- Data: 2026-02-06T17:50:43.339Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json`
- Fonti online: MSD Vet Manual / Merck Vet Manual

| Caso | Specie | Eta | Sesso | Primo sintomo | Candidati iniziali | Prima domanda | Candidati finali | Keyword attesa top10 | Esito |
|---|---|---|---|---|---:|---|---:|---|---|
| C1 | dog | young | all | vomito | 85 | diarrea | 6 | No | ATTENZIONE |
| C2 | dog | adult | all | vomito | 105 | diarrea | 12 | Si | OK |
| C3 | cat | senior | all | perdita peso | 49 | diarrea | 2 | No | ATTENZIONE |
| C4 | cat | adult | male | stranguria | 6 | pollachiuria | 1 | Si | OK |

## C1 - Sospetta parvovirosi canina

- Prima domanda: `diarrea` (generica: no)
- Passi domanda: diarrea=>yes (85->41) | letargia=>yes (41->24) | perdita di peso=>skip (24->24) | poliuria=>skip (24->24)
- Passi sintomi manuali: diarrea (24->24) | letargia (24->24) | febbre (24->7) | anoressia (7->6)
- Top candidati: Epatite canina infettiva (virale). (99/100) ; Appestare (54/100) ; Epatite granulomatosa (54/100) ; Epatite, suppurativa e ascesso epatico (54/100) ; Leptospirosi (54/100)
- Check: initialNonZero=OK, hasFirstQuestion=OK, firstQuestionNotGeneric=OK, narrowedOrEqual=OK, expectedKeywordHitTop10=KO

## C2 - Sospetta leptospirosi canina

- Prima domanda: `diarrea` (generica: no)
- Passi domanda: diarrea=>skip (105->105) | anoressia=>yes (105->57) | perdita di peso=>skip (57->57) | letargia=>yes (57->30)
- Passi sintomi manuali: letargia (30->30) | anoressia (30->30) | poliuria (30->12) | polidipsia (12->12)
- Top candidati: Aspergillosi, invasiva disseminata (99/100) ; Epatopatia associata al rame (99/100) ; Infestazione da trematodi epatici (99/100) ; Ittero (99/100) ; Linfoma: cani (99/100)
- Check: initialNonZero=OK, hasFirstQuestion=OK, firstQuestionNotGeneric=OK, narrowedOrEqual=OK, expectedKeywordHitTop10=OK

## C3 - Sospetto ipertiroidismo felino

- Prima domanda: `diarrea` (generica: no)
- Passi domanda: diarrea=>skip (49->49) | letargia=>skip (49->49) | vomito=>yes (49->27) | distensione=>skip (27->27)
- Passi sintomi manuali: polifagia (27->2)
- Top candidati: Sindrome da colangite/colangioepatite (99/100) ; Carenza di cobalamina (54/100)
- Check: initialNonZero=OK, hasFirstQuestion=OK, firstQuestionNotGeneric=OK, narrowedOrEqual=OK, expectedKeywordHitTop10=KO

## C4 - Sospetta ostruzione uretrale felina

- Prima domanda: `pollachiuria` (generica: no)
- Passi domanda: pollachiuria=>skip (6->6) | disuria=>yes (6->4) | palpazione=>skip (4->4) | secrezione=>skip (4->4)
- Passi sintomi manuali: ematuria (4->3) | disuria (3->3) | vomito (3->1)
- Top candidati: Parassiti delle vie urinarie (99/100)
- Check: initialNonZero=OK, hasFirstQuestion=OK, firstQuestionNotGeneric=OK, narrowedOrEqual=OK, expectedKeywordHitTop10=OK
