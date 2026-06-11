# Verifica completa del progetto — 2026-06-11

Verifica multi-agente (40 agenti) su dataset, pipeline, web app, mobile e sicurezza.
Solo verifica: nessuna correzione applicata. I report di dettaglio sono nei file `*_20260611.md`.

## Esito complessivo

**Il prodotto in esecuzione è sano.** Sintassi, invarianti del dataset, casi triage reali ed E2E UI passano tutti. I due "FAIL" emersi riguardano **script di verifica offline disallineati**, non regressioni dell'app.

| Area | Esito |
|---|---|
| Sintassi (Python/JS/JSON) | ✅ 86/86 |
| Invarianti dataset (`validate.py`) | ✅ 10/10, exit 0 |
| Importazione DB + fonti | ⚠️ pass con anomalie note |
| Triage casi reali (30+30+50) | ✅ nessuna regressione |
| Benchmark 120 | ❌ script offline rotto (prodotto OK) |
| E2E UI (browser reale) | ✅ 13/13 |
| Smoke mobile/Capacitor | ✅ 11 ok, 2 warning attesi |
| Audit qualità dataset | ⚠️ pass con debito dati |
| Sync derivati triage | ❌ drift cosmetico (file non usati a runtime) |
| Code review (16 finding confermati) | vedi sotto |

## Dataset
- 1733 voci, 33 fonti a catalogo, `metadata.totale_voci` coerente.
- 0 id mancanti/duplicati, 0 `fonte_id` orfani, 0 sezioni non dichiarate, 0 nomi "Farmaco - Nd", 0 caratteri di controllo, 0 sezioni english-heavy.
- Distribuzione tipo: disease 923, farmaco 689, procedure 94, lab_test 27.

## I due FAIL spiegati (non sono regressioni del prodotto)

1. **Benchmark 120** — `benchmark_triage_stabile_120.js` esce con errore "Casi stabili insufficienti: 0". Causa: dal commit 404288e il calcolo di `pathologyProfile` in `web/app.js` è diventato **lazy** (`ensurePathologyProfiles`, riga 4488), invocato da `startInteractive` (5627) e dalla selezione dettaglio (5843). Il benchmark chiama solo `normalizeEntries` e non costruisce mai i profili → 0 candidati. Con la patch (copia non tracciata che chiama `ensurePathologyProfiles`): 120/120 valutati, Top-1 51.7% (vs 50.4% baseline). La UI reale costruisce i profili a runtime e la **E2E passa** (triage con 281 candidati). → **Bug nello script di test, non nell'app.**

2. **Drift derivati** — `triage_profili_patologie_v7.json` rigenerato diverge per 833/923 profili (campi clinici vuoti), stessa causa lazy. Ma `web/app.js` **non legge mai** `triage_profili_patologie_v7.json`, `triage_ontologia_sintomi_v1.json`, `symptom_taxonomy_v2.json` né `triage_rules_v1.json` (grep: zero match): sono artefatti git-tracked ma **orfani a runtime**, l'app ricostruisce tutto in memoria. → **Drift cosmetico.**

Azione consigliata (non urgente): aggiungere una chiamata a `ensurePathologyProfiles()` in `benchmark_triage_stabile_120.js` e `genera_ontologia_e_profili_triage.js`, oppure rimuovere i 4 derivati orfani dal repo.

## Code review — 16 finding confermati (adversarialmente)

### Logica triage (web/app.js)
- **`ageMatch()` è un no-op** (riga 3902): ogni ramo ritorna `true`, incluso il fallback finale → il filtro età UI non esclude mai candidati (specie e sesso sì). Mitigato dal bias bayesiano `ageMismatchPenalty`. Severità: media. Il repo stesso lo annota (`audit_utils.py:298`).
- **Statistiche accuratezza sempre 0% in modalità offline/mobile** (riga 7289): `renderTriageStats` legge `triage_hit_top1/5/10` e `confirmation_quality`, ma il record locale salva `confirmation_method` e nessun `triage_hit_*`. Lato server è corretto. Severità: media.
- **Coda offline mai svuotata** (righe 6531/6620): `pending_sync` viene scritto ma mai riletto, nessun handler `online`/retry → pazienti e casi creati offline non si sincronizzano mai. Severità: media.
- **Alias ciclico anoressia↔inappetenza** (righe 890-891): canonicalizzazione single-pass non convergente → mancati match incrociati in scoring/DF. Severità: bassa.

### Server / privacy (web/server.py)
- **`sanitize_closure` de-identifica per nome-campo ma non filtra il contenuto** (riga 431): PII digitate in `note`/`final_diagnosis`/`breed` vengono salvate in chiaro. Severità: media.
- **`confirmation_quality` non autoritativa** (riga 385): accetta gold/silver/bronze dal client senza verificarlo contro `confirmation_method` (a differenza di `triage_hit_*`). Severità: bassa.
- **Hardening server** (riga 755): `ThreadingHTTPServer` senza tetto thread + nessun rate limiting → DoS se esposto su 0.0.0.0; mancano CSP/HSTS. Body limitato (1 MB) e path traversal mitigati. Severità: bassa.
- **Guida deploy 0.0.0.0 con login "opzionale"** (DEPLOY_ONLINE.md): seguendo la guida si espongono API/PII non autenticate. Default codice = localhost (sicuro). Severità: bassa.

### Pipeline dati
- **`aggiorna_db_con_fonti.py` default `--baseline` punta a file inesistente** (riga 829) → crash su invocazione di default. Tutte le invocazioni documentate passano `--baseline` esplicito. Severità: bassa.
- **`aggiorna_db_con_fonti.py` `fonte_id` orfani → solo WARN + exit 0** (riga 1035): scrive comunque un dataset con integrità referenziale rotta; `validate.py` lo tratta come bloccante (incoerenza di policy). Severità: media.
- **`build.py` `subprocess.run(lista, shell=True)`** (riga 47): su POSIX esegue solo `npm`, ignorando `run mobile:sync`. Latente solo su Linux/macOS. Severità: media.
- **`validate.py` TypeError se `nome` è `null`** (riga 88): bug latente (0 voci con nome null oggi). Severità: bassa.
- **`aggiorna_db_con_fonti.py` ciclo morto `for r in []`** (riga 1016): codice residuo inerte. Severità: bassa.
- **`genera_ontologia_e_profili_triage.js` strip fragile del bootstrap di app.js** (riga 15): regex su `main().catch(` si rompe se il bootstrap cambia forma. Severità: bassa.

### Coerenza repo
- **`web/sw.js` dataset cache-first** (riga 64): dopo un republish con stesso nome, dato stantio per un ciclo di reload. Mitigato: service worker disattivo di default. Severità: bassa.
- **`capacitor.config.json` chiave obsoleta `bundledWebRuntime`** (riga 5): ignorata da Capacitor 8. Severità: bassa.

## Finding respinti (5)
`next_feedback_due_at` (replica voluta della semantica server), PII nei file locali (sono placeholder "test", non dati reali; nessuno tracciato da git ✅), race multi-processo gunicorn (il comando suggerito fallirebbe: nessun `app` WSGI esposto), ordinamento `top_candidates` (i client ordinano sempre per probabilità), `validate.py` UnicodeEncodeError (cp1252 codifica gli accenti; bug inesistente).

## Anomalie qualità dati (warning, da triagiare)
- 227 sezioni pre-esistenti modificate vs baseline (probabile effetto bonifica); 1 titolo corrotto pag. 104 ("RISULTATI PATOLOGICI Dipende dall'eziologia...").
- 1018 sezioni troncate, 596 sezioni <30 caratteri, 265 voci con artefatti OCR (frasi ripetute).
- 1002/1733 voci senza sintomi estraibili, 619 con specie sconosciuta, 752 mismatch tipo dichiarato/inferito.
- Copertura web vs master: 173/210 patologie attese (82%); minime Oftalmologia 50%, Oncologia 67%.
- Filtri ricerca: 10/20 query target senza risultato atteso (diabete, piometra, pancreatite, linfoma, cushing...).
- `audit_lingua_e_testi.py` richiede `PYTHONUTF8=1` (UnicodeEncodeError su '→' altrimenti).

## Lacune della verifica stessa (dal critico)
- I due rischi di sicurezza "high" (file server espone root con PII; GET API senza auth) sono confermati nel codice ma **non esercitati** con bind 0.0.0.0.
- Non eseguiti: `genera_statistiche_casi.py` (e i suoi 3 output non esistono su disco), `search_veterinary.py`, modalità `--strict` del test triage, test offline/PWA reale, build APK/iOS.
- Il dataset canonico (~23 MB) **non è git-tracked**: l'intero prodotto dipende da un file non versionato.

## Stato repo dopo la verifica
Working tree pulito sui file tracciati (i 4 toccati come effetto collaterale — `mobile-build.json` e 3 `REPORT_AUDIT_*` — sono stati ripristinati; i contenuti aggiornati restano nelle copie `_20260611`). Generati solo report nuovi non tracciati con suffisso `_20260611`.
