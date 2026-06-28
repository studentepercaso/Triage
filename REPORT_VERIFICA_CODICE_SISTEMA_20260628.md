# Verifica codice e sistema — 2026-06-28

Verifica eseguita su codice (review multi-agente: 16 finding pregressi ri-controllati + caccia nuovi, conferma avversariale, 60 agenti) e sistema (suite di test reale). Solo verifica: nessuna correzione applicata. Working tree git ripristinato pulito dopo ogni run.

## Esito complessivo

**Prodotto sano e in netto miglioramento rispetto al report 2026-06-11.** Tutti i gate di sistema passano. Dei 16 finding del report precedente, **12 risultano corretti**, 3 parzialmente, 1 ancora presente (innocuo). I rischi residui di rilievo erano già noti (server senza auth/PII in chiaro) e restano **mitigati dal default localhost**. Nuovi finding emersi soprattutto su script di pipeline che riscrivono il dataset canonico in place senza backup.

## Sistema — suite di test (tutto verde)

| Check | Esito |
|---|---|
| `validate.py` invarianti dataset | ✅ 10/10, exit 0 (1733 voci, 33 fonti) |
| Sintassi JS + Python (file core) | ✅ OK |
| Triage 30 reali | ✅ top-1 24/30, top-5/10 30/30 |
| Triage 30 addizionali | ✅ top-1 27/30, top-5/10 30/30 |
| Triage 50 case reports | ✅ top-1 49/50, top-5/10 50/50 |
| Benchmark 120 | ✅ top-1 55.0%, top-3 77.5% (120/120) |
| E2E UI (Chrome reale) | ✅ 13/13 PASS |
| Smoke mobile/Capacitor | ✅ 0 fail, 2 warn attesi (Java/Xcode) |

Metriche coincidono con i riferimenti post-fix 2026-06-11. **Cambio positivo:** il benchmark 120 (prima "rotto", 0 candidati per profili lazy) ora chiama `ensurePathologyProfiles()` ([benchmark_triage_stabile_120.js:415](benchmark_triage_stabile_120.js#L415)) ed esegue pulito.

## Regressione 16 finding pregressi

| # | Area | Stato | Posizione attuale |
|---|---|---|---|
| P1 ageMatch no-op | triage | ✅ FIXED | [web/app.js:3922-3941](web/app.js#L3922) — fallback ora `return false`; filtro età esclude davvero |
| P2 stats 0% offline | triage | ✅ FIXED | [web/app.js:7268-7271](web/app.js#L7268) — `triage_hit_*`+`confirmation_quality` calcolati client-side |
| P3 coda offline mai svuotata | triage | ✅ FIXED | [web/app.js:6954](web/app.js#L6954) `flushPendingSyncRecords` + handler `online` (8668) |
| P4 alias ciclico anoressia | triage | ✅ FIXED | [web/app.js:1344-1366](web/app.js#L1344) — loop a punto fisso con guardia anti-ciclo |
| P5 PII testo libero in chiaro | server | 🟡 PARZIALE | [web/server.py:384](web/server.py#L384) — email/numeri scrubati; nomi propri testuali no (documentato) |
| P6 confirmation_quality non autoritativa | server | ✅ FIXED | [web/server.py:408](web/server.py#L408) — ricalcolata server-side |
| P7 hardening server | server | 🟡 PARZIALE | [web/server.py:759](web/server.py#L759) — `BoundedThreadingHTTPServer` (cap 64); manca timeout socket/CSP |
| P8 DEPLOY 0.0.0.0 login opzionale | repo | ✅ FIXED | DEPLOY_ONLINE.md aggiornato |
| P9 baseline default inesistente | pipeline | ✅ FIXED | aggiorna_db_con_fonti.py:82x |
| P10 fonte_id orfani WARN+exit0 | pipeline | 🟡 PARZIALE | [aggiorna_db_con_fonti.py:1042-1058](aggiorna_db_con_fonti.py#L1042) — orfani NUOVI bloccano, pre-esistenti no |
| P11 build.py shell=True | pipeline | ✅ FIXED | build.py:47 |
| P12 validate.py TypeError nome null | pipeline | ✅ FIXED | validate.py:88 guard `or ""` |
| P13 ciclo morto `for r in []` | pipeline | ✅ FIXED | rimosso |
| P14 strip fragile bootstrap app.js | pipeline | ❌ PRESENTE | [genera_ontologia_e_profili_triage.js:15](genera_ontologia_e_profili_triage.js#L15) — regex greedy strappa anche IIFE dopo `main().catch(` (oggi innocuo) |
| P15 sw.js cache-first | repo | ✅ FIXED | [web/sw.js:61-66](web/sw.js#L61) — no-store su dataset |
| P16 capacitor key obsoleta | repo | ✅ FIXED | rimossa |

## Nuovi finding confermati (avversarialmente)

### HIGH
- **Server senza autenticazione su alcun endpoint** — [web/server.py:554-578](web/server.py#L554). GET/POST dispatchano per path, zero gate auth. *Gated:* default host=localhost ([server.py:830](web/server.py#L830)); rischio solo con `--host 0.0.0.0`. (era già "high" non risolto nel report precedente)
- **GET restituiscono PII non redatta** (owner_name, patient_name, veterinarian) — [web/server.py:645-698](web/server.py#L645). Stesso gating localhost.
- **`fix_web_json.py` riscrive il DB canonico in place senza backup** e appende voci senza `id` — [fix_web_json.py:214-215](fix_web_json.py#L214) (`OUTPUT==WEB_JSON==canonico`). *Gated oggi:* crash su default perché `MASTER_DB="dati_ottimizzati_pubmed.json"` non esiste ([fix_web_json.py:12](fix_web_json.py#L12)) → non raggiunge mai la write con args di default. Resta rischio latente se si passa il master.

### MEDIUM
- **`fix_emergenze.py` appende voci senza `id`/`escludi_da_triage` e riscrive il canonico in place senza backup** — [fix_emergenze.py:312](fix_emergenze.py#L312). Romperebbe `validate.py`.
- **Slowloris DoS**: nessun timeout socket/read; il semaforo bloccante ferma l'accept loop — [web/server.py:759-783](web/server.py#L759).
- **Trust model `triage_hit_*` bypassabile** via `final_diagnosis_db_id` fornito dal client — [web/server.py:404-448](web/server.py#L404). Statistiche inquinabili da client non autenticato.
- **PII scrub non applicato** a feedback/patient/case store (solo closure) — [web/server.py:278-381](web/server.py#L278).
- **`audit_utils.age_match` dead/no-op** (sempre True) — [audit_utils.py:287-298](audit_utils.py#L287). Audit età Python inaffidabili (mirror Python del vecchio bug JS, ora divergente).
- **Dataset canonico ~23 MB gitignored** ed è l'unico input del bundle mobile: un clone fresco non builda né passa lo smoke. Build non riproducibile dal solo repo.
- **Derivati orfani a runtime**: `triage_profili_patologie_v7.json`, `triage_ontologia_sintomi_v1.json`, `symptom_taxonomy_v2.json` (+`triage_rules_v1.json`, "bozza da validare") tracciati ma mai letti dall'app; rischio drift.
- **Artefatti `mobile-shell/www` tracciati** mentre il dataset sibling è ignorato → churn (timestamp+CRLF) ad ogni build, rischio commit accidentale.

### LOW (selezione)
- `fix_web_json.py` crash su default (MASTER_DB mancante).
- `pickNextQuestion` conta yes/no su criteri disallineati ([web/app.js:4176](web/app.js#L4176)).
- `detectAgeProfile` regex adult non scatta per età ≥10 (coperto da senior) ([web/app.js:3898](web/app.js#L3898)).
- Service worker mai registrato (`enableServiceWorker:false`) → tutto sw.js è dead code, promessa PWA offline non mantenuta.
- Messaggi di eccezione server trapelati nei 500; mancano CSP/HSTS/Cache-Control; path traversal affidato solo a `translate_path`; `mark_feedback` senza ownership check.
- `bonifica_08b_integra_fonti.py:120` `s.get('title')[:60]` → TypeError se title None.
- Policy integrità referenziale: aggiorna_db warn su orfani pre-esistenti, validate.py blocca tutto.

## Lacune della verifica stessa (critico di completezza)

1. **[CRITICO accuratezza] Debito dati di raggiungibilità**: ~50% dello spazio patologie ha 0 sintomi estraibili / non raggiungibile dal triage → diagnosi mai rankate a prescindere dai sintomi. Misurato solo come conteggio, mai analizzato. È il vero tetto all'accuratezza reale.
2. **[CRITICO integrità test]** `test_diagnosi.py` e `test_50_casi.py` reimplementano il matching in Python e **non caricano app.js** → non validano `computeInteractiveBayesLogScore`, softmax, bias segnalamento. Solo `test_triage_30_casi_reali.js` esercita il motore reale. I numeri dei benchmark non garantiscono il comportamento di produzione.
3. **[HIGH] Semantica ranking non validata**: softmax a temperatura fissa su log-score illimitati → "probabilità" non calibrate; `computeConfidenceFromProbability` mappa su banda hardcoded (34+p*0.65) senza base empirica; termine Bayes sintomo-assente riusa la likelihood del presente con `1-p` (statisticamente scorretto). Utente può vedere "92% confidenza" su ranking quasi casuale.
4. **[HIGH] XSS non revisionato**: 40 sink `innerHTML` in app.js; `linkifyCrossReferences` ([web/app.js:3342](web/app.js#L3342)) imposta `innerHTML` su contenuto sezione derivato dal DB, costruito da script di ingest/traduzione non sanitizzati. Con store non scrubati e feedback echeggiati → injection possibile.
5. **[MEDIUM] Script non testati che mutano il canonico**: `genera_statistiche_casi.py` (load() torna `[]` su eccezione → perdita dati silente), `search_veterinary.py` punta al legacy `veterinary_database.json` (stale, diverso da quello dell'app).
6. **[MEDIUM] Provenienza dataset / version skew**: ≥3 varianti DB grandi in root + canonico gitignored; nessun check che i profili (708) restino in sync col DB web tra rigenerazioni.

### Top 3 da affrontare per primi
1. Misurare e correggere la **raggiungibilità triage** (tetto ~50% delle malattie).
2. Far esercitare il **motore Bayes reale di app.js** ad almeno un test end-to-end → benchmark significativi.
3. Revisionare i sink **`innerHTML` da testo DB** per XSS, dato che gli store non sono sanitizzati.

## Finding respinti (5) / incerti (4)
Respinti dalla verifica avversariale: clamp likelihood che invertirebbe present/absent, over-redaction PII_DIGITS, output default aggiorna_db, reconfigure stdout non guardato, ordinamento candidati. Incerti (da ispezione manuale mirata): floor likelihood 0.46, formati telefono non coperti da PII_DIGITS_RE, default `--baseline`, fragilità `sys.stdout.reconfigure`.

## Stato repo dopo la verifica
Working tree pulito sui file tracciati. File toccati come side-effect (report benchmark, `triage_ontologia_sintomi_v1.json`, `benchmark_triage_cases_stabile_120.json`, `mobile-build.json`, 3 `triage_*_server.json`) tutti ripristinati con `git checkout` / backup esterno. Unico untracked preesistente: `REPORT_VERIFICA_BIBLIOGRAFIA_20260611.md`.
