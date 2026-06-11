# Audit campionario 10% dataset attuale

- Dataset corrente: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Campione: **173** voci su **1733**
- Seed: `20260313`
- Sample DB temporaneo: `tmp_sample10_current_db_20260611.json`
- Incomplete strutturali rilevate: **0**
# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-06-11T13:30:02Z
- Input: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- Totale voci: **173**

## Sintesi

- Mismatch strong: **2**
- Mismatch medium: **1**
- Placeholder sezioni (&/N-D/N-A): **0**
- Testo IT 'english-heavy' (euristica): **11**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 34 | 0 | strong | Ostruzione uretrale | mismatch_titolo_testo_en (key anchor mancante: obstruction); mismatch_titolo_testo_en (0 … | — |
| 2 | 169 | 0 | strong | Radiografia addominale (interpretazione) | mismatch_titolo_testo_en (key anchor mancante: interpretazione) | — |
| 3 | 93 | 0 | medium | [EM] Ossigenoterapia | mismatch_probabile_titolo_testo_en (key anchor mancante: critical); testo_it_con_molta_li… | idx 63 pag 0: [EM] Ostruzione acuta delle vie aeree |
| 4 | 132 | 0 | info | [EM] Cardiomiopatia felina | testo_it_con_molta_lingua_en | — |
| 5 | 141 | 0 | info | [EM] Tossicità dell'ossigeno | testo_it_con_molta_lingua_en | — |
| 6 | 99 | 0 | info | [EM] Le cardiomiopatie sono tra le malattie… | titolo_it_poco_riflesso_nel_testo_it; testo_it_con_molta_lingua_en | — |
| 7 | 128 | 0 | info | [EM] Metadone | testo_it_con_molta_lingua_en | — |
| 8 | 26 | 332 | info | Accidenti cerebrovascolari | titolo_it_poco_riflesso_nel_testo_it | — |
| 9 | 126 | 1198 | info | Acquisita la Manovra Portosistemica | titolo_it_poco_riflesso_nel_testo_it | — |
| 10 | 43 | 772 | info | Ipermetria e dismetria | titolo_it_poco_riflesso_nel_testo_it | — |
| 11 | 142 | 530 | info | Malattie endomiocardiche: gatti | titolo_it_poco_riflesso_nel_testo_it | — |
| 12 | 119 | 690 | info | Micoplasmosi emotropica | titolo_it_poco_riflesso_nel_testo_it | — |
| 13 | 133 | 1300 | info | Salmonellosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 14 | 90 | 984 | info | Tossicosi da metaldeide | titolo_it_poco_riflesso_nel_testo_it | — |
| 15 | 111 | 0 | info | [EM] Broncopolmonite | testo_it_con_molta_lingua_en | — |
| 16 | 150 | 0 | info | [EM] Emergenze riproduttive | testo_it_con_molta_lingua_en | — |
| 17 | 83 | 0 | info | [EM] Ernia diaframmatica | testo_it_con_molta_lingua_en | — |
| 18 | 11 | 0 | info | [EM] Introduzione | testo_it_con_molta_lingua_en | — |
| 19 | 51 | 0 | info | [EM] Ostruzione ureterale felina | testo_it_con_molta_lingua_en | — |
| 20 | 118 | 0 | info | [EM] Piotorace d'emergenza | testo_it_con_molta_lingua_en | — |

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
