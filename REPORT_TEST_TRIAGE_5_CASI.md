# REPORT TEST TRIAGE (5 CASI)

- Data: 2026-02-06T17:02:19.360Z
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json`
- Esito complessivo: **OK**

| Caso | Specie | Eta | Sesso | Sintomo | Candidati | Domanda successiva | Split Si/No | Esami suggeriti (top) | Top score | Esito |
|---:|---|---|---|---|---:|---|---|---|---:|---|
| 1 | dog | young | male | vomito | 79 | diarrea | 39/40 | Radiografia addominale .; Radiografia toracica | 99 | OK |
| 2 | cat | young | female | vomito | 71 | diarrea | 35/36 | - | 99 | OK |
| 3 | dog | senior | female | tosse | 30 | intolleranza | 16/14 | Radiografia toracica | 99 | OK |
| 4 | cat | adult | male | poliuria | 28 | letargia | 15/13 | - | 99 | OK |
| 5 | dog | adult | female | zoppia | 16 | gonfiore | 8/8 | - | 99 | OK |

## Note
- Verificato che con sintomi generici ma frequenti (es. `vomito`) viene proposta una domanda realmente discriminante (es. `diarrea`) con split bilanciato.
- Verificato che le domande non includono frasi generiche di sezione e che gli esami sono filtrati da rumore editoriale.
