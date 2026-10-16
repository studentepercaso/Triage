# Verifica completa sistema — 18 luglio 2026

## Esito esecutivo

Il sistema **funziona come applicazione locale di consultazione e come prototipo tecnico**: database, ricerca, API locali, salvataggi, chiusura casi, bundle mobile e flussi principali superano i controlli automatici.

Il sistema **non è ancora validabile come supporto clinico affidabile né distribuibile con dati reali**. I bloccanti sono:

1. parser clinico e matching non affidabili per negazioni, sintomi composti, durata e severità;
2. filtri sì/no ed esami che possono eliminare diagnosi sulla base di informazione assente o semanticamente diversa;
3. test di accuratezza permissivi/circolari, non adatti come gate clinico;
4. copertura e associazione bibliografica insufficienti, con almeno un URL scientifico certamente errato e numerosi mapping fuori tema;
5. assenza di autenticazione/autorizzazione e persistenza JSON non adeguata a un uso con dati clinici reali.

Decisione di rilascio:

- consultazione locale del database, senza affidamento diagnostico: **utilizzabile con avvertenze**;
- motore di differenziale/triage per decisioni cliniche: **NO-GO**;
- esposizione LAN, Internet o uso multiutente con dati reali: **NO-GO**;
- bundle mobile offline: **smoke test superato**, ma build native Android/iOS non verificata in questo ambiente.

## Perimetro verificato

- dataset canonico da 22,99 MB;
- applicazione web (`web/index.html`, `web/styles.css`, `web/app.js`);
- server/API locale (`web/server.py`);
- motore di ricerca, estrazione dei profili, ranking e domande interattive;
- fonti strutturate nel dataset, catalogo e manifest;
- flussi paziente, caso, feedback e chiusura;
- bundle Capacitor Android/iOS;
- accessibilità statica, responsive design e coerenza del bundle mobile;
- file sorgente Python, JavaScript, JSON e webmanifest attivi.

La revisione visuale interattiva finale non è stata possibile perché il browser integrato della sessione non era disponibile. La suite E2E del progetto è stata eseguita all'inizio del lavoro; dopo le modifiche sono stati rieseguiti controlli sintattici, statici, API e mobile.

## Test e risultati

| Controllo | Esito | Evidenza |
|---|---:|---|
| Validatore dataset `validate.py` | PASS | 1.733 voci, 33 fonti, 0 ID duplicati, 0 fonti orfane |
| Verifica bonifica finale | PASS | tutte le invarianti strutturali verdi |
| Invarianti triage | PASS | tutti i test verdi; 923 voci disease, 634 con segnale, 44 gap estrazione |
| Sintassi JavaScript | PASS | 15 file attivi |
| AST Python | PASS | 67 file attivi |
| JSON/webmanifest | PASS | 47 file attivi |
| API su store isolato | PASS | web 200; paziente/caso/feedback/chiusura 201; letture 200; payload paziente invalido 400 |
| E2E progetto, eseguito prima degli interventi finali | PASS | 13/13 happy path, nessun errore JS |
| Smoke mobile Capacitor | PASS | bundle e sync Android/iOS; 0 failure, 2 warning toolchain |
| Invarianti UX nuove | PASS | ID, ARIA, tastiera, red flag, cache, fonti, contrasto, bundle mobile |
| Contrasto chiave light/dark | PASS | rapporti da 5,61:1 a 14,25:1 |
| Build Android nativa | NON ESEGUITA | Java/JAVA_HOME non configurati |
| Build iOS nativa | NON ESEGUITA | richiede macOS/Xcode |
| Revisione visuale browser finale | NON ESEGUITA | browser integrato non disponibile |

La scansione volutamente estesa agli archivi storici ha trovato 13 JSON non validi: un dataset denominato `repair_bad` e dodici report temporanei vuoti sotto cartelle `archive_*`. Non entrano nel runtime corrente, ma vanno classificati o rimossi in una pulizia separata.

## Audit del motore

### P0 — negazioni e composizione dei sintomi

`parseClinicalSymptomInput()` calcola `presentMatchTokens`, ma i flussi di produzione privilegiano `matchTokens`, che contiene anche token negati (`web/app.js`, parser intorno alla riga 1457 e avvio triage intorno alla riga 5743 nella versione auditata).

Esempi riprodotti:

- `vomito senza diarrea`: diarrea viene trattata sia come presente sia come assente;
- `non dispnea`: il motore parte dal gruppo positivo di dispnea e poi lo esclude;
- `vomito assente`: vomito resta presente;
- `diarrea assente, vomito presente`: lo scope della negazione viene invertito;
- notazioni `V- D+` e `no v/d`: non gestite.

Gli input con più segni si comportano come OR invece che AND:

- `vomito diarrea`: 235 candidati, ma solo 102 contengono entrambi; `vomito` da solo ne produce 226;
- `tosse dispnea`: 115 candidati, solo 46 contengono entrambi;
- `dolore addominale`: il qualificatore può collassare nel solo `dolore`.

Questo viola la proprietà attesa “aggiungere un dettaglio restringe o mantiene il set”.

### P0 — matching per sottostringa

`hasSymptom()` usa `.includes()` senza confini di parola e può cercare nell'intero articolo (`web/app.js` intorno alle righe 4069–4150).

- `coma`: 275/677 candidati iniziali, ma solo 42 lo riportano nei segni;
- falsi match derivano da `raccomandato`, `osteosarcoma`, `carcinoma`;
- `dolore`: 214 candidati iniziali contro 166 nei segni;
- `paralisi`: 64 contro 41.

Serve matching token/frase boundary-aware, con test avversariali espliciti.

### P0 — durata e severità

Le regex di durata/severità (`web/app.js` intorno alle righe 1012–1018) non raggruppano tutte le alternative sotto i confini di parola.

- `dolore`, `tremore`, `anoressia`, `colorazione gialla` e `vomito sporadico` diventano falsamente “acuti” per sottostringhe come `ore`/`ora`;
- `rimedio inefficace` diventa “moderato” perché contiene `medio`;
- espressioni miste come `vomito cronico peggiorato oggi` dipendono dall'ordine delle regole, non da una semantica esplicita.

### P0 — ontologia lossful

Alcuni alias sostituiscono un concetto specifico con uno più ampio o diverso:

- tachipnea → respirazione;
- pallore → mucose;
- ipertermia → febbre;
- ascite → versamento;
- ulcere → stomatite;
- pustole → foruncolosi.

Effetto misurato: ipertermia diventa identica a febbre su 139 candidati; ascite diventa qualsiasi versamento su 113. La tassonomia deve conservare il concetto specifico e, separatamente, il suo parent.

### P0 — esami “positivo/negativo”

`hasExamPhrase()` verifica se la scheda di una patologia **menziona** un esame, non se contiene lo specifico reperto osservato. Anche una frase come “ecografia addominale senza alterazioni” può essere interpretata come esame positivo. I pulsanti positivo/negativo applicano poi eliminazioni dure.

Questa funzione non dovrebbe essere usata clinicamente finché reperti e likelihood non sono strutturati e validati.

### P1 — corpus, copertura e calibrazione

- candidati effettivi dopo esclusioni/dedup: 677;
- profili con zero sintomi: 48;
- profili senza testo esami: 183;
- età sconosciuta: 450;
- sesso sconosciuto: 545;
- classificati contemporaneamente cane e gatto: 494.

Tra i profili sintomi vuoti ci sono Ipotiroidismo, LES, Miocardite, Cataratta, Anoressia e Narcolessia/cataplessia: non è semplice assenza di fonte, ma fallimento di estrazione/tassonomia.

Le document frequency del modello sono calcolate su tutte le 1.733 voci, incluse farmaci/procedure/laboratorio che non possono essere candidati. Esempi:

- background vomito: 0,130 su 1.733 invece di 0,303 sui 677 candidati;
- background dispnea: 0,054 invece di 0,133.

Le percentuali mostrate sono softmax relative al set corrente, non probabilità cliniche calibrate. L'etichetta UI è stata corretta da “Confidenza” a “Peso relativo”, ma il modello richiede calibrazione su casi indipendenti.

### P1 — domande spurie e filtri deboli

Il generatore accetta bigrammi se un solo componente è un anchor. Sono risultate proponibili domande su `digossina debolezza`, `vero dolore`, `dolore mediante`, `massa dolore`.

I filtri di segnalamento sono spesso non informativi a causa dei dati mancanti; “adulto” accetta praticamente tutti i candidati. Peso digitato non entra nel ranking; taglia e razza danno solo piccoli boost testuali. Il peso è ora etichettato in UI come dato per il report del caso.

### P1 — qualità dei test clinici

Le suite nominali producono numeri apparentemente elevati:

- benchmark generato 120 casi: top-1 68,3%, top-3 95,0%;
- 30 casi reali: top-1 25/30, top-5 e top-10 30/30;
- 30 casi aggiuntivi: top-1 27/30, top-5 e top-10 30/30;
- 50 case report: top-1 49/50, top-5 e top-10 50/50.

Non sono sufficienti come validazione:

- il benchmark 120 deriva dagli stessi profili usati per rispondere, quindi presenta leakage/circolarità;
- il test 30 casi non percorre mai il ramo “No”;
- può rispondere “Sì” a un sintomo dichiarato assente;
- usa uno stato diverso dalla UI e termina con exit code 0 anche con accuratezza bassa.

Audit strict sui 30 casi:

- top-1 6/30, top-5 16/30, top-10 21/30;
- con profili caricati come in produzione: top-1 4/30, top-5 15/30, top-10 22/30.

Serve un harness condiviso con la produzione, casi held-out, risposte sì/no/negazioni, metriche per specie/sistema/urgenza e intervalli di confidenza.

## Audit bibliografico

### Integrità strutturale

- 1.733 voci;
- 33 fonti a catalogo;
- 27 fonti nel manifest;
- 231 riferimenti strutturati su 199 voci;
- 0 `fonte_id` orfani;
- 0 ID duplicati.

Il pass strutturale non equivale a una verifica scientifica.

Copertura:

- 199/1.044 voci non-farmaco con almeno una fonte strutturata: 19,1%;
- 845/1.044 senza fonte strutturata;
- 97/98 voci con origine “Integrazione fonti esterne” non dichiarano quale fonte sia stata usata;
- 273 voci `[EM]` hanno origine generica/pagina 0; solo 14 hanno riferimenti esterni.

### Errore certo: consenso ACVIM ipertensione polmonare

`acvim_pulmonary_hypertension_2020` punta a `PMC7517858` nel manifest (`fonti_web_curate_manifest.json`, riga 1226) e nelle referenze. Quel PMCID è un consenso sulla diarrea virale bovina.

Identificatori corretti del consenso sull'ipertensione polmonare nel cane:

- PMCID: https://pmc.ncbi.nlm.nih.gov/articles/PMC7097566/
- PMID: https://pubmed.ncbi.nlm.nih.gov/32065428/
- DOI: https://doi.org/10.1111/jvim.15725

Il `canonical_url` del catalogo è già corretto; la UI ora lo preferisce, ma il dato sottostante resta da bonificare in manifest, catalogo e referenze.

### Mapping fuori tema

Il mapper Wave 1 (`bonifica_08b_integra_fonti.py`, circa righe 52–81) usa prefissi e keyword nell'intero testo, con scoring lessicale. Non applica in modo completo vincoli clinici su titolo, esclusioni e sezione.

Falsi positivi ad alta confidenza individuati:

- consenso ipertensione polmonare → ARDS, dispnea generica, ipertensione portale/sistemica e voce `[EM]` distress;
- AAHA Diabetes → diabete insipido e insulinoma;
- WSAVA Dental → malformazione della placca duttale per la parola “placca”;
- WSAVA Vaccination → epilessia genetica;
- RECOVER CPR → shock generici e rianimazione neonatale;
- Cat Friendly → patologie respiratorie/cardiache e aggressività non limitata al contesto della visita.

Questi mapping richiedono allowlist per patologia/sezione e approvazione manuale veterinaria.

### Fonti obsolete o mancanti

- per il diabete felino la guida 2018/2022 è superata dalla guida AAHA 2026: https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/
- URL corretto AAHA Canine Life Stage 2019: https://www.aaha.org/resources/life-stage-canine-2019/
- manca FelineVMA Oral Health and Dental Care 2025: https://pubmed.ncbi.nlm.nih.gov/41319038/
- per IMHA è presente il consenso diagnostico, ma manca il consenso terapeutico: https://pubmed.ncbi.nlm.nih.gov/30847984/
- IRIS pubblica revisioni 2026 e va versionata esplicitamente: https://www.iris-kidney.com/iris-guidelines-1
- per alcune fonti WSAVA `year=2026` è l'anno del sito, non l'anno di pubblicazione.

Inoltre, il manifest dichiara 57 fonti Wave 2 ma ne elenca 44 righe; Wave 1 risulta `to-integrate` nel manifest e `integrated` nel catalogo.

### UX delle fonti migliorata

La UI ora:

- usa i riferimenti strutturati, non la stringa concatenata;
- mostra una fonte per elemento;
- preferisce titolo e `canonical_url` del catalogo;
- rende i link HTTP/HTTPS cliccabili e sicuri (`noopener noreferrer`);
- mostra anno, categoria e pagine quando disponibili;
- esplicita che l'associazione alla voce non è una citazione puntuale di ogni affermazione.

## Audit server, dati e sicurezza

### P0 se il server viene esposto

- nessuna autenticazione o autorizzazione;
- nessun controllo `Origin`/CSRF;
- `_read_json_body()` accetta JSON senza richiedere `application/json`;
- pazienti, proprietari, note, casi, feedback e chiusure sono leggibili/modificabili tramite API;
- il server statico espone la root indicata, che nella configurazione corrente è il repository;
- nessun rate limit e paging senza tetto massimo;
- le statistiche di chiusura dipendono in parte da candidati inviati dal client.

Il binding predefinito localhost riduce il rischio, ma non rende il sistema adatto a LAN/produzione.

### Persistenza

Lo store JSON:

- in caso di file corrotto restituisce un array vuoto;
- al POST successivo può sovrascrivere il contenuto precedente;
- non ha backup transazionale, fsync, lock multi-processo o migrazioni;
- la chiusura non marca il caso come chiuso, quindi i reminder possono continuare;
- la coda locale delle chiusure non ha un replay/flush implementato.

Prima di dati reali servono almeno database transazionale, backup, autenticazione, autorizzazione per record, audit, cifratura, minimizzazione dei dati e policy di conservazione.

## Migliorie UX implementate

### Navigazione e accessibilità

- titolo e regione di ricerca semanticamente etichettati;
- ricerca come combobox con lista controllata;
- risultati con ruoli, stato selezionato, focus visibile e attivazione Invio/Spazio;
- relay corretto dei pannelli anche quando il tab cambia da tastiera;
- tab order e frecce/Home/End coerenti;
- stato caricamento, risultati, triage, paziente, chiusura e feedback in regioni live;
- modale con descrizione, focus iniziale, focus trap, Escape e ripristino del focus;
- scorciatoia Ctrl/Cmd+K riporta prima al tab Ricerca;
- supporto `prefers-reduced-motion`.

### Mobile e leggibilità

- su schermi stretti, apertura di un risultato porta al dettaglio;
- header e brand più compatti sotto 520 px;
- chip tipo con scorrimento orizzontale;
- layout triage/emergenza più leggibile;
- contrasto light/dark portato sopra 4,5:1 per le combinazioni chiave.

### Sicurezza d'uso e stato

- “Confidenza” rinominata “Peso relativo”;
- disclaimer clinico e bibliografico più visibile;
- tutte le 8 scorciatoie d'emergenza hanno un red flag esplicito;
- l'alert red flag resta visibile quando i chip vengono nascosti;
- il flag lessicale non si attiva sul token negato `non dispnea`;
- i salvataggi offline segnalano il fallimento reale di localStorage;
- pulsanti paziente, feedback e chiusura protetti da doppio invio durante la richiesta;
- stato chiusura coerente con gli stili `data-tone`.

### Paziente e coerenza del caso

- rimosso l'aggancio automatico al primo paziente della lista;
- specie, età, sesso, razza, peso e taglia derivata vengono sincronizzati dal paziente selezionato;
- cambio paziente durante un triage interrompe il flusso e chiede di ricontrollare il segnalamento;
- protezione dalla risposta asincrona di un vecchio paziente che aggiorna quello nuovo;
- scheda “salva paziente” mostrata solo quando manca un paziente attivo;
- casi in attesa di sync non vengono immediatamente sovrascritti da un refresh server.

### Affidabilità tecnica

- cache profili clinici e cross-link invalidate al reload del dataset;
- chip tipo sincronizzati anche dopo reset;
- fonti strutturate renderizzate separatamente;
- bundle mobile rigenerato e sincronizzato;
- aggiunta suite `npm run test:ux:invarianti`.

## Piano raccomandato

### Fase 1 — blocco clinico e sicurezza

1. disabilitare o rendere non distruttivi i filtri positivo/negativo degli esami;
2. correggere parser di negazione, durata/severità e composizione AND;
3. sostituire `.includes()` con matching di concetti/token/frasi;
4. calcolare corpus e profili solo sulla popolazione candidata;
5. proteggere API e limitare la root statica a file pubblici;
6. passare da JSON flat-file a storage transazionale.

### Fase 2 — bibliografia

1. correggere subito ACVIM PH e rimuovere i mapping falsi;
2. sincronizzare manifest/catalogo;
3. introdurre DOI/PMID/ISBN, stato `current/superseded/living`, data versione e data verifica;
4. associare la fonte a sezione/claim/pagina, non all'intera voce;
5. clinician review con allowlist e test negativi.

### Fase 3 — validazione

1. dataset di casi held-out, versionato e non derivato dal database;
2. harness che usa esattamente le funzioni di produzione;
3. scenari sì/no, negazioni e notazione clinica;
4. metriche top-k, recall differenziali critici, calibration/Brier/ECE e safety per emergenze;
5. revisione prospettica veterinaria prima di riattivare eliminazioni dure;
6. E2E visuale desktop/mobile e build native CI.

## Conclusione

L'infrastruttura applicativa è recuperabile e ora ha una UX più chiara e coerente. Il rischio principale non è un crash: è la possibilità che un flusso apparentemente plausibile produca eliminazioni o ranking semanticamente errati. La prossima iterazione deve quindi essere trattata come un intervento di validazione clinica e sicurezza, non come semplice tuning dell'interfaccia.
