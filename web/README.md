# Sito locale (web)

Documento canonico del progetto: `..\DOCUMENTAZIONE_COMPLETA.md`

Questa guida resta focalizzata sulla UI locale. Per pipeline dati, file canonici, test completi e limiti noti usa il documento principale.

Per la base iOS/Android vedi anche `..\MOBILE_APP_SETUP.md`.

## Avvio rapido

Da `la cartella del progetto`:

```powershell
.\start_web.ps1
```

Poi apri:

- `http://localhost:8000/web/`

Nota server:

- `start_web.ps1` avvia `web/server.py` (non piu `python -m http.server`).
- Il server e' **solo locale**: accetta esclusivamente `localhost`/loopback e
  rifiuta bind non-loopback come `0.0.0.0`. Non e' un backend di produzione.
- Gli asset statici sono in allowlist (`/web/` + dataset attivo); root del repo,
  directory, backup e file di persistenza non vengono serviti.
- Le API verificano `Host` e, se presente, `Origin` sulla stessa origine
  loopback. I `POST` richiedono un oggetto `application/json` valido con corpo
  massimo di 1 MiB.
- Feedback e chiusure caso salvati su server locale (`triage_feedback_server.json`, `triage_case_closures_server.json`).
- API: `/api/triage-feedback`, `/api/patients`, `/api/patient-cases`, `/api/case-closures`.

Per il confine di sicurezza e l'architettura necessaria a una versione remota,
vedi `DEPLOY_ONLINE.md`.

## Cosa c'e di nuovo

- UI piu pulita e veloce: scala tipografica/spaziatura a token, target tappabili 44px e input 16px su mobile (no zoom iOS), tab con etichette, testata triage che si compatta dopo l'avvio.
- **Chiudi caso / Conferma diagnosi**: a fine triage si registra la diagnosi finale (collegata a una voce DB), il metodo di conferma (clinica/lab/imaging/chirurgia/istologia/follow-up) e l'esito; record de-identificato inviato a `/api/case-closures`.
- **Statistiche casi**: card in sidebar con casi chiusi/in attesa e accuratezza top-1/top-5/top-10.
- Red flag d'urgenza sull'output e differenziali sempre come top-5/top-10 (punteggio relativo, non probabilita clinica).
- Riepilogo risultati (`resultsSummary`) e reset rapido filtri.
- Scorciatoie tastiera: `/` oppure `Ctrl+K` per focus ricerca.
- Modalita `Solo aggiornamenti` compatibile con:
  - sezione classica `AGGIORNAMENTI_UE`
  - integrazione inline (`[AGGIORNAMENTI_UE_INLINE]`)
- Triage guidato (beta) aggiornato:
  - ontologia sintomi (sinonimi, abbreviazioni, typo, negazioni, severita, durata)
  - i sintomi iniziali positivi devono coesistere (semantica AND); le negazioni
    contribuiscono al ranking, senza eliminare in modo irreversibile i candidati
  - profili patologia strutturati (sintomi cardinali/secondari + esami discriminanti)
  - scoring probabilistico Bayes (log-likelihood, probabilita calibrate, prior clinico euristico da incidenza/prevalenza)
  - domanda successiva con information gain, usata come supporto documentale:
    le risposte non eliminano diagnosi dal set corrente
  - output differenziali (top-5/top-10) + esami documentali utili a confrontare
    i candidati; anche l'esito annotato di un esame modifica il ranking senza
    operare un hard-prune
  - chiusura caso strutturata e statistiche di accuratezza (vedi sopra)
  - segnalazione libera opzionale per ogni sezione (in coda al pannello "Chiudi caso")
- **Motore triage 2026-06-28** (vedi `..\DOCUMENTAZIONE_COMPLETA.md` e `..\REPORT_MIGLIORAMENTI_TRIAGE_20260628.md`):
  - candidati limitati alle sole malattie: esclusi esplicitamente farmaci, procedure, lab_test e capitoli d'urgenza `[EM]`;
  - sintomi forti (`dolore`, `debolezza`) e nuovi termini osservabili dal proprietario (cecità, nodulo, emorragia, scolo, ansia, aggressività, marcatura, incontinenza, collasso, tremori) ora riconosciuti;
  - fix selezione domande (niente più stallo a 3 candidati);
  - risultato: benchmark top-1 55.0% → 68.3%, top-3 77.5% → 95.0%; suite reali 25/27/49 (top-10 100%).

## Dataset fisso

La UI usa sempre:

- `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`

Note:

- non c'e piu un selettore dataset nella UX;
- `repair_full_linee_guida_web` estende il dataset piu pulito lato titoli/sezioni con riferimenti web curati in `FONTI_ESTERNE`;
- la bibliografia esterna resta separata dal testo clinico usato per ricerca e
  ranking, cosi' titoli e abstract delle fonti non diventano sintomi;
- per le fonti Wave 1 il manifest puo' scrivere collegamenti solo tramite
  allowlist esplicite approvate; una fonte senza mapping approvato resta
  `available-unmapped` e gli eventuali candidati sono solo informativi;
- i dataset storici restano su disco, ma non sono selezionabili dall'interfaccia.

## Test di regressione correnti

Da root del progetto:

```powershell
npm run test:triage:regressioni-cliniche
npm run test:triage:invarianti
npm run test:ux:invarianti
npm run test:e2e
python -m unittest -v test_server_security.py
python .\test_bibliografia_invarianti.py
```

Questi controlli verificano contratti tecnici e regressioni note. Non
costituiscono validazione clinica, prova su dispositivo nativo o verifica di un
deploy di produzione.

## Verifica triage (30 casi online)

Da `la cartella del progetto` puoi rieseguire il test automatico:

```powershell
node .\test_triage_30_casi_reali.js `
  --db .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --cases .\triage_cases_30_reali_online.json `
  --report .\REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB_20260313.md
```

Output:

- report in `REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB_20260313.md`

Nota:

- il test script ha default storici; per il dataset attuale passa sempre `--db`.

## Benchmark stabile (>=100 casi)

```powershell
node .\benchmark_triage_stabile_120.js `
  --db .\veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json `
  --report .\REPORT_BENCHMARK_TRIAGE_120_STABILE_PROB_PRIOR_20260313.md `
  --cases-out .\benchmark_triage_cases_stabile_120_prob_prior_20260313.json `
  --target 120
```

Output:

- report in `REPORT_BENCHMARK_TRIAGE_120_STABILE_PROB_PRIOR_20260313.md`
- casi benchmark in `benchmark_triage_cases_stabile_120_prob_prior_20260313.json`

## Export ontologia + profili

```powershell
node .\genera_ontologia_e_profili_triage.js
```

Output:

- ontologia in `triage_ontologia_sintomi_v1.json`
- profili patologie in `triage_profili_patologie_v7.json`

## Note

- Serve un server HTTP (non aprire `index.html` con `file://`, altrimenti il browser blocca `fetch()` del JSON).
- Il sito legge i JSON presenti in `la cartella del progetto`.

## Base mobile

Per il bundle Capacitor e il test smoke mobile:

```powershell
npm run test:mobile:smoke
```

Dettagli e workflow nativo in `..\MOBILE_APP_SETUP.md`.
