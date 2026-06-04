# Revisione UX/UI – Consulto Veterinario (Web)

Riveduta il **Febbraio 2026**. Si considerano i file in `web/`: `index.html`, `styles.css`, `app.js`.

---

## 1. Punti di forza

- **Design system coerente**: token CSS (`:root`), palette teal/arancione, font Inter/Outfit, bordi e ombre uniformi.
- **Dark mode**: `prefers-color-scheme: dark` gestito con variabili, ottimo per uso prolungato.
- **Accessibilità di base**: `role="tablist"`, `tabpanel`, `aria-selected`, `aria-controls`, `aria-label` su pannelli e modal, focus visible su bottoni e campi.
- **Scorciatoie tastiera**: `/` e `Ctrl+K` per il focus sulla ricerca; frecce su/giù per i risultati (da `app.js`).
- **Layout responsive**: breakpoint 1180px, 980px, 760px con grid che collassano, tab che mostrano solo icone su mobile, filtri a colonna singola.
- **Stati vuoti**: messaggi chiari (“Pronto”, “Seleziona un risultato”, “Nessun caso”).
- **Feedback di caricamento**: overlay con spinner e messaggio; stato “Caricamento...” in meta bar.

---

## 2. Interventi già applicati

| Intervento | File | Descrizione |
|------------|------|-------------|
| Commenti HTML | `index.html` | Sostituiti caratteri corrotti (box-drawing) nei commenti con commenti ASCII puliti. |
| Navigazione tab da tastiera | `index.html` | Frecce sinistra/destra (e su/giù), Home/End per spostarsi tra Ricerca e Triage; focus sul primo campo utile al cambio tab. |
| Focus sulle tab | `styles.css` | `.tab-nav__btn:focus-visible` con outline ben visibile. |
| Accessibilità modal/loading | `index.html` | Pulsante Chiudi con `aria-label`; overlay loading con `role="status"`, `aria-live="polite"`, `aria-busy="true"`. |
| Tooltip e hint | `index.html` | `title` sul pulsante Info e sull’hint `/ o Ctrl+K` per chiarire l’azione. |

---

## 3. Raccomandazioni UX/UI

### 3.1 Accessibilità (A11y)

- **Tab list**: Aggiungere `aria-label="Navigazione principale"` su `#tabNav` per screen reader.
- **Risultati**: Dare `aria-live="polite"` al contenitore dei risultati (o alla meta bar) quando cambiano i risultati, così gli screen reader annunciano “X risultati” dopo una ricerca.
- **Modal**: All’apertura, trappolare il focus dentro il modal (focus trap) e ripristinarlo al chiudere; già presente il click su backdrop per chiudere.
- **Riduzione movimento**: Valutare `@media (prefers-reduced-motion: reduce)` per disattivare o ridurre `cardIn`, `resultIn`, `spin` (spinner).

### 3.2 Ricerca

- **Invio**: Il pulsante “Cerca” e l’invio da tastiera sono già gestiti; verificare che con “Live” attivo l’invio non sia ridondante (comportamento attuale accettabile).
- **Suggerimenti**: La riga “Suggerimenti:” con chip è utile; su schermi piccoli verificare che non spezzi male o che si scrolli in orizzontale se necessario.
- **Risultati**: Evidenziare meglio l’elemento attivo (`.result--active`) rispetto all’hover; la differenza c’è ma si può aumentare leggermente il contrasto (bordo sinistro o background).

### 3.3 Triage

- **Ordine del flusso**: Il blocco “Paziente e dashboard” (details) è in alto; “Segnalamento paziente” e domanda sono sotto. Per utenti nuovi, un breve testo sotto il titolo “Diagnosi Differenziale Interattiva” che dica “1) Seleziona o crea un paziente 2) Inserisci sintomo 3) Rispondi alle domande” riduce l’incertezza.
- **Pulsanti Sì/No/Non so**: Già grandi e chiari; “Domanda triage sbagliata” è secondario (ghost/arancione), appropriato.
- **Metriche (Candidati, Passi, Prob. max)**: Leggibili; su mobile la griglia a 3 colonne è compatta. Valutare etichette più corte su schermi stretti (es. “Cand.”, “Passi”, “Prob.”) se lo spazio è critico.
- **Feedback veterinario**: Form lungo ma strutturato; la checklist di compilazione aiuta. Mantenere “Salva feedback” sempre visibile (già in evidenza).

### 3.4 UI generale

- **Filtri**: Il pannello “Opzioni e filtri” (details) è chiuso di default: va bene per non sovraccaricare; il meta nel summary (“-” fino al primo utilizzo) potrebbe essere “Apri per database e opzioni” quando vuoto.
- **Link meta bar**: “Log traduzione” e “README” sono utili per chi sviluppa; per utenti finali potrebbero essere in un menu “Altro” o in fondo alla modal Info.
- **Database (select)**: Molte voci; considerare raggruppamento con `<optgroup>` (es. “Dati ottimizzati”, “V7/V6/…”, “Raw”) per trovare più velocemente il dataset.
- **Loading**: Messaggio generico “Analisi JSON e preparazione ricerca”; se il caricamento è lungo (>2 s), mostrare un messaggio di attesa più rassicurante (“Potrebbe richiedere qualche secondo…”).

### 3.5 Performance e percezione

- **Font**: `preconnect` per Google Fonts già presente; considerare `font-display: swap` nella richiesta CSS (o variabile `display=swap` in URL) per evitare FOIT.
- **Primo frame**: Il background con gradienti e texture è piacevole; assicurarsi che non ritardi il First Contentful Paint (attualmente solo CSS).

### 3.6 Coerenza e microcopy

- **Etichette**: “Eta” → “Età” (con accento) dove presente in UI (es. triage e paziente).
- **Pulsanti**: “Copia MD” nel dettaglio è chiaro; “Ricarica” vs “Aggiorna” usati in contesti diversi (filtri vs paziente/dashboard): ok, ma si può documentare in un tooltip se serve.
- **Empty state Ricerca**: “Carica un database e fai una ricerca per vedere le voci” è chiaro; si potrebbe aggiungere “Il database si carica automaticamente all’avvio” se il caricamento è automatico.

---

## 4. Riepilogo priorità

| Priorità | Azione |
|----------|--------|
| Alta | Correzione “Eta” → “Età” in tutte le label (HTML). |
| Media | `aria-label` su tablist; `aria-live` su risultati/meta dopo ricerca. |
| Media | Breve “Come iniziare” sotto il titolo Triage (1–2 righe). |
| Bassa | Focus trap nel modal Info. |
| Bassa | `prefers-reduced-motion` per animazioni. |
| Bassa | `<optgroup>` nel select Database. |

---

## 5. File toccati in questa revisione

- **web/index.html**: commenti, navigazione tab da tastiera, focus al cambio tab, accessibilità modal/loading, title e aria-label su pulsanti/hint.
- **web/styles.css**: focus visible sulle tab.
- **web/REVISIONE_UX_UI.md**: questo documento.

---

*Revisione effettuata su codebase locale; per test reali eseguire `.\start_web.ps1` e aprire `http://localhost:8000/web/`.*
