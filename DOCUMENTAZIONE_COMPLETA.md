# Documentazione Completa del Progetto

## Scopo

Questo repository contiene:

- un dataset veterinario strutturato e localizzato in italiano;
- una web app locale per ricerca, consultazione e triage guidato;
- una pipeline di script per estrazione, traduzione, pulizia, rimappatura e arricchimento con fonti esterne;
- report di verifica, benchmark e audit qualita.

Questo documento e il riferimento canonico aggiornato. I README storici restano utili, ma alcune sezioni riflettono passaggi intermedi della pipeline.

## Stato corrente

Stato operativo al momento:

- dataset attivo in UI: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`
- schema dataset attivo: `metadata` + `sezioni_disponibili` + `voci` + `fonti_catalogo`
- voci nel dataset attivo: `1733` (post-bonifica 2026-06-01; include 273 emergenze `[EM]` e 689 farmaci)
- fonti curate a catalogo nel dataset attivo: `33` (post-bonifica; 0 fonte_id orfani)
- web app locale servita da `web/server.py`
- launcher principali: `start_web.ps1` e `start_web_background.cmd`
- base mobile/Capacitor disponibile con bundle in `mobile-shell/www`
- progetti nativi gia generati: `android/` e `ios/`
- archivio file temporanei/storici recenti: `archive_cleanup_20260313/`

### Bonifica dataset 2026-06-01

Bonifica editoriale/clinica del dataset attivo (script `bonifica_0X_*.py`, backup `*.backup_prebonifica.json`):

- **Fase 0** pulizia encoding: rimossi caratteri di controllo, soft hyphen, spazi speciali (NB: gli accenti/em-dash erano corretti, era solo resa console).
- **Fase 1** fonti orfane: risolti 5 `fonte_id` non a catalogo; file `WSAVA-Vaccination-guidelines-2024.json` (in realtà GI biopsy 2010) rinominato `ACVIM-GI-Endoscopic-Biopsy-Guidelines-2010.json`; invariante "ogni `fonte_id` ∈ `fonti_catalogo`" garantita.
- **Fase 2** sezioni: normalizzate 17 sezioni non canoniche, `VARIE` eliminata (split granulare cliniche + farmaco→MISCELLANEA); `sezioni_disponibili` = 59.
- **Fase 3** duplicati: 1870→1824 voci (merge gruppi normalizzati) + dedup testo intra-sezione.
- **Fase 4** `[EM]`: titoli capitolo/frase normalizzati, tipo riclassificato (emergenze→disease, procedure reali→procedure); re-merge 1824→1802.
- **Fase 5** farmaci: 758 voci `tipo=farmaco` + `escludi_da_triage` (il triage filtra `kind==='disease'`), rimosso suffisso `- Nd`, campo `origine`. La rimozione di `- Nd` ha generato duplicati farmaco poi rifusi (1802→1733, 689 farmaci finali).
- **Fase 6** lingua: 92 sezioni english-heavy ritradotte (0 residui).
- **Fase 7** tracciabilità: campo `origine` su tutte le voci; rimosse code bibliografiche/autori dalle sezioni cliniche.
- **Fase 8** fonti: +10 fonti Wave 1 (manifest + catalogo) via `bonifica_08b_integra_fonti.py` (indicizzazione per posizione voce, non `numero_pagina`).

Nota: `aggiorna_db_con_fonti.py` ora indicizza per `id`/indice voce (non più `numero_pagina`), così l'aggiunta fonti funziona anche con molte voci a pagina 0.

### Raccolta casi chiusi e statistiche (2026-06)

Sistema di raccolta **casi clinici chiusi** per costruire statistiche reali, integrato nel flusso triage (UI "Chiudi caso / Conferma diagnosi").

- **UI** ([web/index.html](web/index.html), [web/app.js](web/app.js)): a fine triage il veterinario seleziona la diagnosi finale (collegata a una voce DB tramite i candidati), il metodo di conferma (clinica/laboratorio/imaging/chirurgia/istologia/follow-up), l'esito triage e l'urgenza reale, con **consenso opt-in**. Il record è costruito **de-identificato** (nessun nome proprietario/paziente).
- **API** [web/server.py](web/server.py): nuovo endpoint append-only `POST/GET /api/case-closures` → file `triage_case_closures_server.json`. `sanitize_closure` applica **privacy by design lato server** (allowlist: scarta sempre PII) e calcola in modo autoritativo `triage_hit_top1/5/10` e `confirmation_quality` (gold/silver/bronze). Offline (mobile) il record va in coda `localStorage`.
- **Statistiche** [genera_statistiche_casi.py](genera_statistiche_casi.py): genera `triage_diagnosis_performance.json` (accuracy top1/5/10 per specie/qualità + confusioni), `triage_statistical_priors.json` (P(diagnosi|segnalamento) pesata per qualità) e `triage_symptom_likelihoods.json` (P(sintomo|diagnosi)). Marca le stime con `affidabile` solo sopra `--min-sample`.
- Soglie indicative: ~500 casi prime stime, 2.000-5.000 ranking utile, 10.000+ calibrazione per sottogruppi. L'uso dei prior nel ranking (Sprint 6) va attivato **solo** con dati sufficienti.

### Miglioramenti motore triage 2026-06-28

Interventi su `web/app.js` (+ mirror `mobile-shell/www/app.js`), ognuno misurato e tenuto solo se neutro-o-migliore (branch `migliora-triage-estrazione`):

- **Sintomi forti riabilitati**: `isGenericTriageToken` non scarta più `dolore`, `debolezza` (+31 `TRIAGE_STRONG_SINGLE_TOKENS`) come generici prima del check actionable.
- **Type-gate triage esplicito**: `isTriageExcludedEntry` esclude `kind ∈ {farmaco, procedure, lab_test}` (invariante, non più per sola assenza di sintomi) e i **capitoli `[EM]`** (reference d'urgenza, non candidati di diagnosi differenziale; l'emergenza resta gestita dai red-flag UI).
- **Fix selezione domande**: risolta la zona morta a 3 candidati (`minSide = n<=6 ? 1 : …`); il conteggio del ramo "sì" usa la partizione reale `hasInteractiveQuestion`, non il limite lasco `item.count`.
- **Espansione ontologia sintomi** (`SYMPTOM_TOKEN_ALIASES`): aggiunti sintomi osservabili dal proprietario mancanti — fisici (`cecità`, `nodulo`, `emorragia`, `scolo`), comportamentali (`ansia`, `aggressività`, `marcatura`), neuro/urinari (`incontinenza`, `collasso`, `tremori`).

Risultati cumulativi (nessuna regressione sui casi reali): profili patologia con segnale **566 → 634**; gap estrazione (malattie con `SEGNI_CLINICI` ma 0 token) **112 → 44**; benchmark 120 **top-1 55.0% → 68.3%, top-3 77.5% → 95.0%**; suite reali 30/30/50 = **25/27/49** top-1 (match top-10 100%); E2E UI 13/13. Dettaglio in `REPORT_MIGLIORAMENTI_TRIAGE_20260628.md`.

Esperimenti scartati (misurati e reverted): tuning likelihood differenziale (famiglia pesi `BAYES_PROFILE_PRIOR`, già nota neutra/peggiore) e collasso dei bigrammi "due sintomi forti adiacenti" (uccide coppie cliniche reali come `poliuria_polidipsia`).

## File canonici da usare

Usa questi file come riferimento operativo:

| Area | File canonico | Note |
|---|---|---|
| Dataset UI attuale | `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json` | File letto dalla UI |
| Baseline pre-linee-guida-web | `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json` | Base pulita prima del merge web |
| Manifest linee guida web | `fonti_web_curate_manifest.json` | Mapping fonti curate -> voci |
| Bibliografia ragionata | `BIBLIOGRAFIA_LINEE_GUIDA.md` | Priorita e mappatura clinica |
| Guida mobile | `MOBILE_APP_SETUP.md` | Stato iOS/Android e workflow Capacitor |
| Web app | `web/app.js` | Ricerca, triage, rendering UI |
| Server locale | `web/server.py` | Static files + API JSON |
| Launcher interattivo | `start_web.ps1` | Avvio foreground |
| Launcher background | `start_web_background.cmd` | Avvio in background con log |
| Config mobile | `capacitor.config.json` | Config Capacitor |
| Script npm mobile | `package.json` | Script bundle/sync/test mobile |
| Script bundle mobile | `scripts/build_mobile_bundle.mjs` | Crea `mobile-shell/www` |
| Test smoke mobile | `scripts/test_mobile_smoke.mjs` | Verifica bundle, sync e asset nativi |
| Report mapping corrente | `REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md` | Copertura fonti web |
| Report triage 30 casi | `REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB_20260313.md` | Test casi reali |
| Report triage 30 casi addizionali | `REPORT_TEST_TRIAGE_30_CASI_AGGIUNTIVI_STABILI_20260313.md` | Secondo batch |
| Benchmark stabile | `REPORT_BENCHMARK_TRIAGE_120_STABILE_PROB_PRIOR_20260313.md` | Misura piu ampia |
| Audit campionario | `REPORT_AUDIT_SAMPLE10_CURRENT_20260313.md` | Verifica 10% dataset |

## Struttura del repository

### Root

La root contiene soprattutto:

- dataset JSON in varie versioni storiche;
- script Python della pipeline dati;
- script Node per benchmark/test triage;
- report Markdown e JSON;
- file di supporto per triage, farmaci e fonti;
- launcher della UI locale.

### Cartella `web/`

Contiene:

- `app.js`: logica client-side, ricerca, triage, rendering risultati;
- `server.py`: server locale HTTP + API per feedback/pazienti/casi;
- `README.md`: guida rapida della sola UI;
- `DEPLOY_ONLINE.md`: note per esposizione online;
- `REVISIONE_UX_UI.md`: materiale di revisione UI.

### Cartella `archive_cleanup_20260313/`

Contiene file temporanei, debug script, report provvisori e backup rimossi dalla root in una pulizia conservativa. Non e parte del flusso attivo, ma resta utile per tracciabilita.

## Modello dati attuale

Il dataset attivo ha questo schema di alto livello:

```json
{
  "metadata": { "...": "..." },
  "sezioni_disponibili": {
    "italiano": ["..."],
    "inglese": ["..."]
  },
  "voci": [
    {
      "numero_pagina": 123,
      "nome": "Titolo italiano",
      "nome_originale": "Original title",
      "tipo_contenuto": "disease",
      "sezioni": {
        "SEGNI_CLINICI": "...",
        "DIAGNOSI_DIFFERENZIALE": "...",
        "FONTI_ESTERNE": "..."
      },
      "testo_completo": "...",
      "testo_completo_originale": "..."
    }
  ],
  "fonti_catalogo": [
    {
      "id": "source-id",
      "titolo": "Titolo fonte",
      "categoria": "categoria"
    }
  ]
}
```

Note pratiche:

- la UI legge `db.voci`, non `entries`;
- le fonti esterne esistono sia in forma strutturata (`fonti_esterne`) sia in forma testuale nella sezione `FONTI_ESTERNE`;
- il dataset attivo e gia localizzato in italiano e include riferimenti web curati.

## Pipeline dati

### 1. Estrazione e unificazione iniziale

Script principali:

- `extract_structured_data.py`
- `unisci_tutti_json.py`
- `split_json_by_tokens.py`

Scopo:

- estrarre il contenuto strutturato dalle fonti di partenza;
- produrre JSON navigabili;
- dividere grandi file in chunk gestibili per workflow LLM o revisione.

### 2. Localizzazione e traduzione

Script principali:

- `localizza_italiano.py`
- `traduzione_contenuto.py`
- `traduci_tutti_json.py`
- `traduci_titoli.py`

Scopo:

- convertire etichette e sezioni in italiano;
- tradurre contenuti clinici;
- mantenere il titolo originale accanto al titolo italiano.

Documento di supporto:

- `GUIDA_TRADUZIONE.md`

### 3. Pulizia, rimappatura e repair

Script principali:

- `pulisci_db.py`
- `normalizza_sezioni.py`
- `rimappa_titoli_da_pdf.py`
- `correggi_titoli_minori.py`
- `correggi_titoli_audit.py`
- `ripara_repair_full_final.py`
- `ripara_repair_full_residui_clinici.py`
- `ripara_repair_full_residui_finali.py`

Scopo:

- rimuovere front matter, appendici e residui non clinici;
- riallineare i titoli alle pagine corrette del PDF;
- correggere residui linguistici e problemi strutturali;
- produrre una versione stabile per la UI.

### 4. Integrazione fonti esterne e linee guida

Script principale:

- `aggiorna_db_con_fonti.py`

Input tipici:

- baseline clinica gia pulita;
- fonti locali `*_tradotto_it.json`;
- manifest di fonti web curate `fonti_web_curate_manifest.json`.

Output:

- nuovo dataset con `fonti_esterne`;
- sezione `FONTI_ESTERNE` per ogni voce collegata;
- aggiornamento di `fonti_catalogo`;
- report di mapping.

Comando raccomandato per rigenerare il dataset attivo:

```powershell
python .\aggiorna_db_con_fonti.py `
  --baseline .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json `
  --output .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --web-sources-manifest .\fonti_web_curate_manifest.json `
  --report .\REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md
```

Opzioni importanti:

- `--web-sources-manifest`: abilita le fonti web curate;
- `--no-local-sources`: usa solo il manifest web;
- `--replace-existing-refs`: rimpiazza i riferimenti esistenti invece di fonderli.

### 5. Riscrittura sintetica degli aggiornamenti

Script principale:

- `riscrivi_db_con_aggiornamenti.py`

Scopo:

- generare sintesi testuali in `AGGIORNAMENTI_UE`, oppure inserirle inline nelle sezioni target.

Comando tipico:

```powershell
python .\riscrivi_db_con_aggiornamenti.py `
  --input .\veterinary_database_tradotto_con_fonti.json `
  --output .\veterinary_database_tradotto_aggiornato.json
```

Modalita inline:

```powershell
python .\riscrivi_db_con_aggiornamenti.py `
  --input .\veterinary_database_tradotto_con_fonti.json `
  --output .\veterinary_database_tradotto_aggiornato_inline.json `
  --inline-only
```

Limite corrente importante:

- le fonti web curate entrano correttamente in `FONTI_ESTERNE`;
- il flusso di `riscrivi_db_con_aggiornamenti.py` oggi costruisce gli indici ancora dalle `files` locali del catalogo;
- quindi le nuove linee guida web non alimentano ancora automaticamente `AGGIORNAMENTI_UE` o `AGGIORNAMENTI_UE_INLINE`.

## Web app locale

### Avvio

Foreground:

```powershell
.\start_web.ps1
```

Background:

```powershell
.\start_web_background.cmd
```

URL locale:

- `http://localhost:8000/web/`

### Dataset letto dalla UI

In `web/app.js` il dataset e fissato su:

- `../veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`

Non c'e un selettore dataset in interfaccia. Se pubblichi una nuova versione, va aggiornato anche `DEFAULT_DATASET_URL` in `web/app.js`.

### API del server

Endpoint principali:

- `GET /api/triage-feedback`
- `POST /api/triage-feedback`
- `GET /api/patients`
- `POST /api/patients`
- `GET /api/patient-cases`
- `POST /api/patient-cases`
- `GET /api/patient-cases/due`

File di persistenza usati dal server:

- `triage_feedback_server.json`
- `triage_patients_server.json`
- `triage_cases_server.json`

### Responsabilita dei componenti

`web/server.py`:

- serve file statici;
- espone API JSON locali;
- salva feedback, pazienti e casi su file JSON;
- mantiene date reminder e conteggi feedback.

`web/app.js`:

- carica dataset e metadata;
- normalizza le voci per ricerca;
- gestisce la modalita triage;
- renderizza risultati, dettagli ed esami discriminanti;
- gestisce feedback veterinario, pazienti e casi.

## Triage: funzionamento attuale

Il triage e una modalita guidata, non un motore diagnostico definitivo.

### Input usati

- specie: `dog`, `cat`, `all`
- eta: `young`, `adult`, `senior`, `all`
- sesso: `male`, `female`, `all`
- sintomo iniziale libero
- sintomi aggiunti manualmente
- risposte `Si/No/Skip` alle domande successive
- esiti applicati dagli esami discriminanti suggeriti

### Logica di alto livello

1. normalizza testi e sinonimi dei sintomi;
2. filtra i candidati per segnalamento e sintomo iniziale, escludendo le voci non-diagnostiche (`isTriageExcludedEntry`: farmaci, procedure, lab_test e capitoli `[EM]`);
3. assegna un punteggio basato su presenza/assenza dei sintomi, distintivita e prior clinico euristico;
4. converte i punteggi in probabilita relative;
5. seleziona la domanda successiva con miglior capacita di separare i candidati;
6. propone esami discriminanti, spiegando cosa cercare, cosa favorisce un esito positivo e cosa favorisce un esito negativo.

### Dati di supporto al triage

File principali:

- `triage_ontologia_sintomi_v1.json`
- `triage_profili_patologie_v7.json`
- `triage_rules_v1.json`
- `symptom_taxonomy_v2.json`

Script di rigenerazione:

```powershell
node .\genera_ontologia_e_profili_triage.js
```

### Funzioni lato UI rilevanti

In `web/app.js` le aree chiave sono:

- normalizzazione sintomi;
- scoring interattivo con probabilita relative;
- scelta della prossima domanda;
- rendering candidati top;
- rendering esami discriminanti;
- raccolta feedback e sincronizzazione casi/pazienti.

### Limiti noti del triage

- il `top-1` non va interpretato come diagnosi confermata;
- il ranking finale e meno affidabile su quadri molto aspecifici (es. "debolezza + vomito"): patologie esotiche con lunghi elenchi di sintomi possono scavalcare quelle comuni; serve un prior di prevalenza/normalizzazione per copertura, non ancora implementato (richiede dati epidemiologici);
- il layer di normalizzazione sintomi e stato esteso (2026-06-28) ma **restano ~44 profili "gap estrazione"** con `SEGNI_CLINICI` non mappati al vocabolario (casi difficili: anatomia dentale, blocchi ECG, reperti di laboratorio); recuperabili con espansione mirata del vocabolario;
- i **241 capitoli `[EM]`** non hanno sintomi strutturati: sono reference d'urgenza, raggiungibili via ricerca ma esclusi dai candidati triage;
- la qualita del ranking dipende molto dalla copertura della voce clinica e dei profili estratti.

## Esami discriminanti

Gli esami discriminanti sono generati dal top corrente dei candidati e non sono semplici etichette grezze.

La UI oggi mostra:

- nome dell'esame;
- quanto separa i rami;
- `Cosa cercare`;
- `Se POSITIVO`;
- `Se NEGATIVO`;
- azioni per applicare l'esito al triage corrente.

Obiettivo:

- rendere leggibile il significato dell'esame e non solo il suo nome.

## Test e verifiche raccomandate

### Controlli sintattici

Python:

```powershell
Get-ChildItem -Filter *.py | ForEach-Object { python -m py_compile $_.FullName }
```

Web app:

```powershell
node --check .\web\app.js
```

### Sanity check web locale

Avvia il server e verifica:

```powershell
Invoke-WebRequest http://localhost:8000/web/ | Select-Object StatusCode
Invoke-WebRequest http://localhost:8000/api/triage-feedback | Select-Object StatusCode
Invoke-WebRequest http://localhost:8000/veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json | Select-Object StatusCode
```

### Test triage su 30 casi reali

Importante: gli script di test hanno default storici. Per il dataset corrente conviene sempre passare `--db`.

```powershell
node .\test_triage_30_casi_reali.js `
  --db .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --cases .\triage_cases_30_reali_online.json `
  --report .\REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB_20260313.md
```

### Test triage su 30 casi addizionali

```powershell
node .\test_triage_30_casi_reali.js `
  --db .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --cases .\triage_cases_30_addizionali_stabili_20260313.json `
  --report .\REPORT_TEST_TRIAGE_30_CASI_AGGIUNTIVI_STABILI_20260313.md
```

### Benchmark stabile >= 100 casi

```powershell
node .\benchmark_triage_stabile_120.js `
  --db .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --report .\REPORT_BENCHMARK_TRIAGE_120_STABILE_PROB_PRIOR_20260313.md `
  --cases-out .\benchmark_triage_cases_stabile_120_prob_prior_20260313.json `
  --target 120
```

### Invarianti motore triage (regressione)

Test rapido che codifica i fix 2026-06-28 (esclusione farmaci/procedure/lab_test/`[EM]`, sintomi forti e ontologia estesa, copertura profili) cosi' non regrediscono silenziosamente:

```powershell
npm run test:triage:invarianti
# oppure: node .\test_triage_invarianti.js
```

Exit 0 se tutti gli invarianti passano. Soglie di guardia: profili disease con segnale >= 620 (attuale 634), gap-estrazione non-`[EM]` <= 60 (attuale 44).

### Audit campionario del 10%

```powershell
python .\audit_sample_10pct_current.py
```

Output principali:

- `REPORT_AUDIT_SAMPLE10_CURRENT_20260313.md`
- `tmp_audit_sample10_current_20260313.json`

### Smoke test mobile

Test standard per la base Capacitor:

```powershell
npm run test:mobile:smoke
```

Cosa controlla:

- sintassi di `web/app.js`
- validita di `capacitor.config.json`
- generazione del bundle in `mobile-shell/www`
- presenza di `app-config.js` e dataset incorporato
- `npx cap sync`
- copia del dataset dentro i progetti `android/` e `ios/`
- stato toolchain Java/Xcode come warning, non come errore bloccante

Nota:

- il test smoke non compila l'APK o l'app iOS;
- la build Android richiede `java`/`JAVA_HOME` e Android SDK;
- la build iOS richiede macOS con Xcode.

## Bibliografia e linee guida

Documenti centrali:

- `BIBLIOGRAFIA_LINEE_GUIDA.md`
- `fonti_web_curate_manifest.json`
- `REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md`

Uso consigliato:

1. definire le fonti prioritarie in `BIBLIOGRAFIA_LINEE_GUIDA.md`;
2. codificare il mapping nel manifest;
3. rigenerare il dataset con `aggiorna_db_con_fonti.py`;
4. verificare rumore e copertura nel report di mapping;
5. testare la UI e il triage sul dataset aggiornato.

## Report e audit gia presenti

I report in root sono numerosi e appartengono a fasi diverse. I piu utili oggi sono:

- mapping fonti web: `REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md`
- test 30 casi reali: `REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB_20260313.md`
- test 30 casi addizionali: `REPORT_TEST_TRIAGE_30_CASI_AGGIUNTIVI_STABILI_20260313.md`
- benchmark 120: `REPORT_BENCHMARK_TRIAGE_120_STABILE_PROB_PRIOR_20260313.md`
- audit campionario: `REPORT_AUDIT_SAMPLE10_CURRENT_20260313.md`
- cleanup file: `REPORT_CLEANUP_FILES_20260313.md`

## Limiti e debito tecnico noti

### 1. Riscrittura da fonti web non completa

Le linee guida web curate sono integrate in `FONTI_ESTERNE`, ma non alimentano ancora il flusso automatico `AGGIORNAMENTI_UE`/`AGGIORNAMENTI_UE_INLINE`.

### 2. Root ancora ricca di file storici

Molti dataset e report storici restano nel repository. Non sono necessariamente da cancellare, ma vanno distinti chiaramente dai file canonici attivi.

### 3. Alcuni default script sono storici

Alcuni test Node puntano di default a dataset precedenti. Per evitare risultati confusi, nei comandi operativi passa sempre `--db` esplicito.

### 4. Qualita dati non ancora perfetta

L'audit campionario del 10% ha confermato:

- coerenza generale buona;
- almeno una voce strutturalmente incompleta nel campione;
- alcune sezioni ancora placeholder o poco valorizzate.

### 5. Normalizzazione sintomi da rifinire

Nel layer di triage esistono ancora alias e sostituzioni che meritano revisione, soprattutto dove un sintomo molto specifico rischia di essere ridotto a una forma troppo generica.

## Altri documenti utili

- `README_IT.md`: panoramica storica del progetto
- `web/README.md`: quick start della UI locale
- `web/DEPLOY_ONLINE.md`: appunti per esposizione online
- `MOBILE_APP_SETUP.md`: setup iOS/Android e stato delle piattaforme native
- `GUIDA_TRADUZIONE.md`: guida traduzione
- `legenda_sezioni.md`: legenda delle sezioni del dataset

## Procedura consigliata quando pubblichi una nuova versione

1. generare o aggiornare il dataset di baseline;
2. integrare le fonti esterne e il manifest web;
3. aggiornare `web/app.js` se cambia il nome del dataset attivo;
4. rigenerare report di mapping e test triage;
5. rieseguire audit campionario;
6. aggiornare questo documento, `README_IT.md` e `web/README.md`;
7. archiviare eventuali file temporanei o report intermedi.

## Nota finale

Se devi orientarti rapidamente nel repo:

- parti da questo documento;
- usa `README_IT.md` come vista storica;
- usa `web/README.md` per avvio locale rapido;
- considera `archive_cleanup_20260313/` come archivio, non come sorgente attiva.
