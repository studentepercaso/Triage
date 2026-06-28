# Miglioramenti triage implementati — 2026-06-28

Implementazione dei fix dal piano `REPORT_VERIFICA_FONTI_FLUSSI_DB_20260628.md`. Ogni modifica misurata contro benchmark 120 + 3 suite triage stabili (30 reali / 30 addizionali / 50 case reports) + E2E, tenuta solo se neutra-o-migliore. Working tree git ripristinato pulito (solo source + mirror mobile modificati).

## Modifiche (in `web/app.js` e mirror `mobile-shell/www/app.js`)

1. **Sintomi forti recuperati** — `isGenericTriageToken` ([app.js:1729](web/app.js#L1729)) ritorna `false` per `TRIAGE_STRONG_SINGLE_TOKENS` prima dello short-circuit `SYMPTOM_BIGRAM_ANCHORS`. `dolore`, `debolezza` (+ 31 sintomi forti) non più scartati prima del check actionable; riabilitati anche i bigrammi `dolore_X`.

2. **Type-gate triage invariante** — `isTriageExcludedEntry` ([app.js:1815](web/app.js#L1815)) esclude `kind ∈ {farmaco, procedure, lab_test}`. procedure (94) + lab_test (27) tolti dai candidati per regola esplicita, non più per sola assenza di sintomi. [EM] = `disease`, non toccati.

3. **Zona morta domande a n=3 + gate corretto** — `pickNextQuestion` ([app.js:4108](web/app.js#L4108)): `minSide = n<=6 ? 1 : Math.max(2, round(n*0.02))` (prima `Math.max(2,...)` rendeva impossibile qualsiasi domanda con 3 candidati). Inoltre il conteggio del ramo "sì" ora usa la partizione reale `hasInteractiveQuestion` invece di `item.count` (limite superiore lasco) → gate e conteggi mostrati coerenti.

4. **Espansione ontologia sintomi** — aggiunti a `SYMPTOM_TOKEN_ALIASES` ([app.js:841](web/app.js#L841)) sintomi osservabili dal proprietario mancanti dal vocabolario, mappando le forme di superficie al canonico:
   - **Fisici**: `cecità` (cieco/cieca/ciechi/cieche), `nodulo` (noduli/nodulare/nodulari), `emorragia` (emorragie/emorragico/-a, sanguinamento), `scolo` (secrezione/secrezioni/scoli).
   - **Comportamentali**: `ansia` (ansioso/-a/-i/-e), `aggressività` (aggressivo/-a/-i/-e, aggressione), `marcatura` (marcature).
   - **Neuro/urinari** (batch 3): `incontinenza` (incontinente/-i), `collasso` (collassato/-a/-i), `tremori` (tremore/tremante/tremolante) — recuperano mielopatia degenerativa, uretere ectopico, idrocefalo, Sindrome di Shaker.
   - Esclusi di proposito i segni solo-clinici non osservabili dal proprietario (anemia, uveite, tachicardia, ipertensione, ipotensione) → restano correttamente fuori dal triage interattivo.

5. **Esclusione capitoli [EM] dal triage** — `isTriageExcludedEntry` esclude le entry il cui nome inizia con `[EM]` (medicina d'urgenza). Sono contenuto reference narrativo, non candidati di diagnosi differenziale; l'emergenza è gestita dai red-flag UI dedicati. Risolve casi reali in cui un capitolo [EM] scavalcava la diagnosi vera (es. C23 Borreliosi: "[EM] Malattie fungine" era #1 → ora Borreliosi #1). Fix collegato al benchmark: `benchmark_triage_stabile_120.js` ora filtra `isTriageExcludedEntry` anche nella selezione dei casi target (un'entry esclusa non può essere la risposta attesa → testarla era un caso impossibile).

**NON modificato di proposito**: likelihood dei token "differential" (app.js:3794/3834). È famiglia "pesi `BAYES_PROFILE_PRIOR`", per cui il tuning è già risultato neutro/peggiore (6 ipotesi, verifica precedente). Lasciato invariato — basso valore atteso, rischio regressione.

## Risultati misurati (cumulativi)

| Stadio | Profili con segnale | Gap estrazione | Benchmark top-1 | Benchmark top-3 |
|---|---|---|---|---|
| Baseline (pre-fix) | 566/923 | 112 | 55.0% | 77.5% |
| + dolore/debolezza + type-gate | 589 | 89 | 61.7% | 86.7% |
| + fix zona morta n=3 | 589 | 89 | 61.7% | 86.7% |
| + ontologia fisica | 609 | 69 | 65.0% | 90.0% |
| + ontologia comportamentale | 625 | 53 | 66.7% | 92.5% |
| + ontologia neuro/urinaria (batch 3) | 634 | 44 | 66.7% | 93.3% |
| + esclusione [EM] dal triage | 634 | 44 | **68.3%** | **95.0%** |

**Suite triage:** 30 reali top-1 **25/30** (era 24, +1 da esclusione [EM]: C23 Borreliosi), 30 addizionali 27/30, 50 case reports 49/50, match top-10 100% su tutte. **E2E UI 13/13 PASS.**

Guadagno netto: **+68 profili** discriminanti, **gap estrazione da 112 a 44** (-61%), **benchmark top-1 55.0%→68.3% (+13.3pp), top-3 77.5%→95.0% (+17.5pp)**, 30-reali 24→25, senza alcuna regressione.

## Stato e prossimi passi

- **Restano 44 profili gap-estrazione** + 4 gap-dati + 241 [EM] a 0 token. Rendimenti decrescenti: i 44 residui sono casi difficili (anatomia dentale, blocchi di conduzione ECG, reperti di laboratorio, sindromi molto specifiche) → l'espansione vocabolario da qui dà guadagni marginali sul benchmark, da valutare caso per caso con redazione clinica. I 241 [EM] richiedono la decisione di prodotto (flag `triage_excluded` vs estrazione SEGNI_CLINICI).
- **Lezione chiave**: l'espansione del vocabolario sintomi migliora l'accuratezza in modo netto; il tuning dei pesi bayesiani no. Investire sul primo.

Modifiche solo in source + mirror mobile (rigenerato con `npm run mobile:bundle`; asset android/ios gitignored, rigenerati a build). Artefatti di test ripristinati.
