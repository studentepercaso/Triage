# Verifica Fonti · Flussi · DB allineato — 2026-06-28

Verifica in 3 task richiesti, partendo dalla preoccupazione "~50% patologie irraggiungibili dal triage". Multi-agente (workflow grounded, 30 agenti, conferma avversariale) + misure dirette dell'orchestratore con l'estrattore reale dell'app. Sola lettura; working tree git ripristinato pulito.

## Riquadratura del "50% irraggiungibile"

Non è metà DB rotto. Profili triage con segnale sintomatico utile: **566/923 (61%)**. Irraggiungibili in assoluto: **0%** (tutto trovabile via ricerca). I **357 disease a 0 token sintomo** (misura reale via `ensurePathologyProfiles`, [web/app.js:3793](web/app.js#L3793)):

| Categoria | N | Natura | Recuperabile |
|---|---|---|---|
| **(a) Capitoli [EM] urgenza** | 241 | Solo `DEFINIZIONE` narrativa, nessun `SEGNI_CLINICI` strutturato | Scelta di design |
| **(b) Non-[EM] con SEGNI_CLINICI ma 0 token** | 112 | **Gap estrazione**: testo c'è, tokenizer non lo mappa | **Sì, ~79-102** |
| **(c) Non-[EM] senza SEGNI_CLINICI** | 4 | Gap dati puro (Sordità, Infertilità Femmine, Stomatite, Ureterolitiasi) | Sì, serve scrivere dati |

Scomposizione dei 112 (misurata): **~79 recuperabili** via espansione vocabolario/ontologia; **~10 legittimamente solo-lab** (anemia/uveite/tachicardia → giustamente filtrati da `isActionableQuestionToken`, non sono bug); **~23 borderline**. Recupero netto realistico: **~102 profili** (566 → ~668) senza toccare gli [EM] né scrivere contenuti clinici.

---

## TASK 1 — FONTI: sano nella sostanza, sporco in superficie

Integrità referenziale perfetta (0 fonte_id orfani), coerenza manifest/catalogo esatta, attribuzione per `origine` corretta su tutte le 1733 voci, **nessuna pagina indice/bibliografia/licenza ingerita come malattia**, nessuna corruzione U+FFFD reale (era artefatto del terminale). Problemi = qualità-dato visibile + 2 citazioni difettose.

**Azioni (valore/sforzo):**
1. **[ALTO/BASSO]** 42 etichette fonte grezze, di cui **9 mostrano letteralmente "Book 1.indb"** all'utente. Fix one-pass: rimpiazzare label con `fonti_catalogo[fonte_id].titolo` (fonte_id è corretto → sicuro) + assert di build.
2. **[MEDIO/BASSO]** `acvim_pulmonary_hypertension_2020`: URL PMC7517858 punta ad articolo errato (BVDV). Impostare DOI canonico `10.1111/jvim.15725`, **in lockstep** catalogo DB + manifest.
3. **[MEDIO/MEDIO]** 76 capitoli [EM] con prosa parzialmente non tradotta (inglese) → tradurre; badge UI intanto.
4. **[BASSO/BASSO]** 16 voci farmaco con mojibake (doppia codifica UTF-8/CP1252) → round-trip mirato.
5. **[BASSO/BASSO]** `aaha_canine_life_stage_2019`: 0 voci + link 404 → aggiornare URL o rimuovere.
6. **[BASSO]** Dedup OCR (~24 voci) con allowlist; troncature reali ~209 (scartare ~329 falsi positivi da merge di etichette layout) — causa-radice nel pre-processing che incolla intestazioni colonna.

Artefatto OCR grave isolato: sezione `CAUSA` di "Linfoma: gatti" ridotta a "FeLV" ripetuto 12 volte.

---

## TASK 2 — FLUSSI: pipeline corretta, scoring con difetti reali

Verificato OK: ordine filtri (segnalamento → esclusione → sintomo) corretto, **nessun farmaco/escluso entra nel triage**, dataset web/mobile **byte-identici** al canonico, load path end-to-end corretto, nessun blocco ricerca illegittimo. La regressione storica "10/20 query senza risultato" è un **falso positivo dello script di audit** (da ritirare).

**Bug confermati (verificati sul codice reale):**
1. **[ALTO/BASSO] "dolore" e "debolezza" perennemente scartati come sintomi.** Sono in `SYMPTOM_BIGRAM_ANCHORS` *e* `TRIAGE_STRONG_SINGLE_TOKENS`; `isGenericTriageToken` ritorna true ([app.js:1730](web/app.js#L1730)) → scartati in `buildPathologyProfile` ([app.js:3799](web/app.js#L3799)) prima del check actionable. Due sintomi cardine mai usati. **Fix:** controllare `TRIAGE_STRONG_SINGLE_TOKENS` prima dello short-circuit anchor.
2. **[MEDIO/BASSO] Zona morta a n=3 candidati**: `minSide = Math.max(2, round(n*0.02))` ([app.js:4101](web/app.js#L4101)) impedisce qualsiasi domanda con 3 candidati. **Fix:** `n <= 6 ? 1 : Math.max(2, ...)`.
3. **[MEDIO/BASSO] Token "differential" trattati come evidenza A FAVORE** ([app.js:3834](web/app.js#L3834), likelihood differenziale promossa a domanda). Una diagnosi differenziale non è un segno presente → usare likelihood ≤ background o escludere dal termine bayesiano dei presenti.
4. **[BASSO] Gate `pickNextQuestion` disallineato**: `yesCount` calcolato su `item.count` invece che sulla partizione `hasInteractiveQuestion` realmente usata ([app.js:4121-4189](web/app.js#L4121)).
5. **[BASSO]** Confidenza non calibrata: floor 34 + mapping lineare scollegato dalla probabilità reale (`computeConfidenceFromProbability`).

---

## TASK 3 — DB: forma giusta, due gap di shape + nucleo clinico limitato

Esclusione farmaci/vaccini **blindata** (rischio "Parvovirus #1" dei vecchi report risolto). Copertura "82%" è sottostima del matcher fuzzy: copertura clinica reale **~92-95%**. Rischio falsi-positivi specie **sovrastimato** (dei 717 unknown-species solo ~178 rilevanti, per lo più correttamente agnostici). I 752 type-mismatch sono artefatto di misura (689/739 sono farmaco→disease perché `infer_content_type` non ha ramo "farmaco").

**Azioni:**
1. **[ALTO/BASSO] Type-gate esplicito per procedure (94) e lab_test (27)**: oggi escluse dal triage solo per text-absence, non per flag. Estendere `isTriageExcludedEntry` a `tipo_contenuto ∈ {procedure, lab_test}`. Trasforma una garanzia emergente in invariante.
2. **[MEDIO] 7-8 gap clinici reali** (patologie comuni cane/gatto assenti): priorità Entropion/Ectropion, Uroaddome, poi Iperaldosteronismo felino, Seborrea, Plasmocitoma/Mieloma, Polineuropatia, Lussazione del cristallino. Mappare alias "Protrusione terza palpebra" ↔ cherry eye.
3. **[MEDIO] Riproducibilità/derivati (gap di shape)**: sorgente 22MB gitignored (giusto, copyright) ma 4 derivati tracciati, 3 orfani/stantii. (a) Aggiungere manifest tracciato (filename+sha256+conteggi+commit); (b) untrackare i derivati o generarli in CI; (c) **mettere in quarantena `triage_rules_v1.json` (auto-dichiarato non validato) e `symptom_taxonomy_v2.json`** — lineage inesistente, rischio uso accidentale di regole cliniche non validate.
4. **[DECISIONE+LAVORO] Ruolo dei 241 [EM]**: candidati validi ma a segnale discriminante nullo; oggi diluiscono ogni ranking. O estrarre `SEGNI_CLINICI` dalla prosa (triage-reachable) o flag `triage_excluded` (reference-only). **Leva principale sul pool candidati.**

---

## Raccomandazione finale — dove investire per primo

**Il gap estrazione dei 112 (espansione ontologia/vocabolario), non i dati né gli [EM].**

- Massimo ritorno/sforzo: ~79-102 profili recuperati lavorando su `normalizeEntries` ([app.js:4377](web/app.js#L4377))/vocabolario, **senza riscrivere contenuti clinici** (il testo c'è già). +18% profili discriminanti (566 → ~668).
- Stesso cantiere del bug Flussi #1 (dolore/debolezza): farli insieme a costo zero aggiuntivo.
- In parallelo: decisione [EM] con flag `triage_excluded` (basso sforzo) per smettere di diluire i ranking.

**Ordine operativo (prime 2 settimane):**
1. Flussi #1 (dolore/debolezza) + DB #1 (type-gate procedure/lab_test) — fix piccoli, sicuri, alto impatto.
2. Cantiere estrazione 112 → espansione ontologia, target +79-102 profili.
3. Flussi #2 (zona morta n=3) + #3 (differential come evidenza) — qualità domande.
4. Decisione [EM] + Fonti #1 ("Book 1.indb") in parallelo.
5. Solo dopo: 4 gap-dati puri + 7-8 gap clinici (richiedono redazione veterinaria).

Igiene repo (DB #3) importante ma non sposta la raggiungibilità: schedulare prima di qualsiasi nuova generazione del DB.

---

### Nota di metodo
1 agente su 30 (db-raggiungibilità) ha fallito l'output strutturato (cap retry); la sua analisi è coperta dalle misure dirette dell'orchestratore (scomposizione 357 sopra). Tutti gli altri finding high/medium sono passati per conferma avversariale. File toccati come side-effect dagli agenti (`REPORT_AUDIT_COMPLETEZZA_PATOLOGIE.md`) ripristinati.
