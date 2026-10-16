# Messa online: confine del server locale e percorso di produzione

L'applicazione corrente e' progettata per l'uso **locale**. `web/server.py` e' un
server di sviluppo e supporto alla UI: non e' un backend di produzione e non va
esposto direttamente su Internet o sulla rete locale.

## Stato di sicurezza del server locale

Il server applica ora un confine locale esplicito:

- accetta il bind solo su `localhost` o su un indirizzo IPv4 di loopback
  (`127.0.0.0/8`);
- rifiuta un bind non-loopback, incluso `0.0.0.0`;
- serve soltanto gli asset necessari sotto `/web/` e il dataset attivo;
- non espone la root del repository, directory, file nascosti, sorgenti,
  backup, archivi o file JSON di persistenza;
- valida `Host` come destinazione loopback e, quando `Origin` e' presente,
  richiede la stessa origine loopback;
- sulle API di scrittura accetta solo `application/json`, limita il corpo a
  1 MiB e richiede un oggetto JSON valido;
- limita `limit` e `offset` degli endpoint di lettura per evitare richieste
  senza un limite operativo;
- restituisce errori generici in caso di errore I/O, senza esporre dettagli del
  filesystem.

Avvio locale:

```powershell
.\start_web.ps1
```

URL previsto:

- `http://localhost:8000/web/`

Un esempio esplicito equivalente e':

```powershell
python .\web\server.py --host 127.0.0.1 --port 8000
```

Non usare `--host 0.0.0.0`: il server lo rifiuta intenzionalmente. Un reverse
proxy non rende questo handler un backend di produzione e non e' un motivo per
rimuovere il vincolo loopback.

## Cosa il server locale non fornisce

Il server non include i requisiti necessari per trattare un servizio remoto:

- autenticazione, autorizzazioni e gestione delle sessioni;
- TLS/HTTPS e gestione dei certificati;
- rate limiting, protezione anti-abuso e policy CORS di produzione;
- audit applicativo e monitoraggio operativo;
- database transazionale, cifratura, backup e procedure di ripristino;
- gestione multi-istanza e concorrenza adatta a carichi reali;
- governance dei dati clinici, consensi e controlli di accesso per ruolo.

Gli header difensivi e i controlli di origine del server locale riducono la
superficie durante lo sviluppo, ma non sostituiscono questi requisiti.

## Architettura necessaria per una versione online

Per una pubblicazione remota serve un componente distinto, progettato e
verificato per la produzione:

1. frontend statico pubblicato da un'origine controllata;
2. API applicativa autenticata, con autorizzazioni per ruolo e validazione
   server-side di tutti gli input;
3. database persistente con backup, cifratura e migrazioni versionate;
4. reverse proxy o piattaforma gestita per HTTPS, header di sicurezza, limiti e
   logging;
5. gestione separata di segreti e configurazione;
6. revisione di privacy, licenze del dataset e trattamento dei dati clinici;
7. test di sicurezza, carico, ripristino e deploy prima dell'apertura agli
   utenti.

La logica delle API locali puo' essere usata come riferimento funzionale, ma va
portata in un backend adatto: non va resa raggiungibile modificando il bind di
`web/server.py`.

## Dati e file statici

In locale il dataset attivo e' l'unico JSON clinico servito come asset. I file
`triage_*_server.json` restano file di persistenza del server e non sono
scaricabili come risorse statiche.

In una soluzione online occorre inoltre:

- verificare i diritti di distribuzione del dataset e delle fonti;
- separare asset pubblici, dati applicativi e dati clinici;
- definire retention, esportazione, cancellazione e backup;
- evitare dati personali o segreti nel bundle JavaScript.

## Criterio di completamento per il deploy

Il fatto che la UI funzioni su `localhost`, che i test automatici passino o che
il bundle mobile venga generato non dimostra che il sistema sia pronto per la
produzione. La pubblicazione puo' dirsi completata solo dopo verifica del nuovo
backend, dell'infrastruttura, dei controlli di accesso e del percorso reale in
ambiente di destinazione.
