# Audit campionario 10% dataset attuale

- Dataset corrente: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Campione: **71** voci su **708**
- Seed: `20260313`
- Sample DB temporaneo: `tmp_sample10_current_db_20260313.json`
- Incomplete strutturali rilevate: **1**
# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-03-13T18:51:01Z
- Input: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Totale voci: **71**

## Sintesi

- Mismatch strong: **1**
- Mismatch medium: **0**
- Placeholder sezioni (&/N-D/N-A): **19**
- Testo IT 'english-heavy' (euristica): **0**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 5 | 1466 | strong | Urolitiasi, Urate | voce_strutturalmente_incompleta (solo sezione MISCELLANEA) | — |
| 2 | 50 | 88 | info | Aborto, interruzione della gravidanza | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTICHE, RISULTATI_PATOLOG… | — |
| 3 | 27 | 1198 | info | Acquisita la Manovra Portosistemica | titolo_it_poco_riflesso_nel_testo_it | — |
| 4 | 48 | 112 | info | Adenocarcinoma del sacco anale | titolo_it_poco_riflesso_nel_testo_it | — |
| 5 | 23 | 200 | info | Artrite, settico | placeholder_sezioni: GENETICA, DIETA | — |
| 6 | 14 | 872 | info | Atrofia dell'iride | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 7 | 15 | 446 | info | Carie dentale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 8 | 36 | 376 | info | Coccidiosi | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI | — |
| 9 | 24 | 520 | info | Displasia del gomito | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 10 | 39 | 366 | info | Enterotossicosi da clostridi | titolo_it_poco_riflesso_nel_testo_it | — |
| 11 | 69 | 1258 | info | Febbre Q | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 12 | 35 | 596 | info | Infezione da virus della leucemia felina (F… | placeholder_sezioni: GENETICA | — |
| 13 | 30 | 808 | info | Ipocloremia | placeholder_sezioni: GENETICA, INCIDENZA/PREVALENZA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTI… | — |
| 14 | 40 | 1140 | info | Malattia del pericardio | placeholder_sezioni: GENETICA | — |
| 15 | 37 | 986 | info | Metaemoglobinemia | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 16 | 9 | 1296 | info | Mucocele salivare | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 17 | 17 | 1166 | info | Pneumocistosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 18 | 58 | 622 | info | Reazioni alimentari, dermatologiche | placeholder_sezioni: GENETICA, ESAMI_EMATOCHIMICI_URINE | — |
| 19 | 25 | 1048 | info | Rianimazione neonatale e assistenza neonata… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 20 | 6 | 836 | info | Ritmo idioventricolare | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 21 | 66 | 742 | info | Sporcare la casa: gatti | titolo_it_poco_riflesso_nel_testo_it | — |
| 22 | 4 | 1340 | info | Tachicardia sinusale | placeholder_sezioni: GENETICA | — |
| 23 | 70 | 896 | info | Tossicosi da piombo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, ATTIVITA | — |
| 24 | 8 | 1356 | info | Tossicosi da veleno di ragno: vedova nera | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 25 | 57 | 1434 | info | Tumore venereo trasmissibile | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 26 | 5 | 1466 | info | Urolitiasi, Urate | titolo_it_poco_riflesso_nel_testo_it | — |

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
