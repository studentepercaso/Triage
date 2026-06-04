# Cosa serve per mettere l’app online

L’app oggi gira in **locale** (localhost). Per usarla da internet (“andare online”) servono questi elementi.

---

## Lato software (modifiche già presenti)

Modifiche applicate al codice per essere più pronti alla produzione:

| Modifica | Descrizione |
|----------|-------------|
| **Binding** | Il server accetta `--host` e `--port`. Per ascoltare da altri PC: `python web/server.py --host 0.0.0.0 --port 8000` (o variabili d’ambiente sotto). |
| **Variabili d’ambiente** | Valori letti da env se presenti: `VETWEB_HOST`, `VETWEB_PORT`, `VETWEB_ROOT`, `VETWEB_FEEDBACK_FILE`, `VETWEB_PATIENTS_FILE`, `VETWEB_CASES_FILE`, `VETWEB_MAX_FEEDBACK`, `VETWEB_MAX_PATIENTS`, `VETWEB_MAX_CASES`. Esempio: `set VETWEB_HOST=0.0.0.0` (Windows) o `export VETWEB_HOST=0.0.0.0` (Linux) poi avviare il server senza argomenti. |
| **Security headers** | Su ogni risposta (API e file statici): `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: strict-origin-when-cross-origin`. |

Cosa **non** è incluso (opzionale per produzione seria):

- **Autenticazione**: nessun login; va aggiunta se l’app è multi-utente.
- **CORS**: non configurato; ok se frontend e API sono sullo stesso dominio; se in futuro separi dominio frontend/backend andranno intestazioni CORS.
- **Logging / audit**: solo log standard del server; nessun file di log applicativo.
- **Rate limiting**: assente; da considerare se le API sono pubbliche.

---

## 1. **Hosting (dove gira il server)**

- **Ora**: il server Python (`web/server.py`) gira sul tuo PC; solo tu puoi aprire `http://localhost:8000/web/`.
- **Online**: serve un **server sempre acceso** su internet. Possibili scelte:
  - **VPS** (es. DigitalOcean, Hetzner, OVH): hai un server Linux dove installi Python e fai girare `server.py`.
  - **PaaS** (es. Railway, Render, Fly.io): carichi il codice e loro eseguono il server; spesso hanno tier gratuito.
  - **Server già tuo** (rete aziendale, NAS, ecc.): apri la porta e fai puntare un dominio (o IP) al server.

---

## 2. **Backend: adattare il server per la produzione**

- **Ora**: `ThreadingHTTPServer` + handler custom, adatto a sviluppo/test.
- **Online** conviene:
  - **WSGI** (es. Gunicorn) davanti all’app Python, oppure riscrivere le API con Flask/FastAPI e fare servire i file statici (cartella `web/`).
  - **Binding**: in produzione il server deve ascoltare su `0.0.0.0` (non solo `localhost`) e sulla porta scelta (es. 8000 o 80/443 dietro un reverse proxy).

Esempio avvio “produzione” con Gunicorn (se esponi il handler come app WSGI):

```bash
gunicorn -w 2 -b 0.0.0.0:8000 web.server:app
```

(Oppure mantenere `python web/server.py --host 0.0.0.0 --port 8000` se il codice supporta già `--host`.)

---

## 3. **HTTPS (obbligatorio in produzione)**

- **Ora**: tutto su `http://localhost` (nessun certificato).
- **Online**: i browser e le policy richiedono **HTTPS**.
  - **Let’s Encrypt** (gratuito) + **Nginx** o **Caddy** come reverse proxy: il proxy gestisce SSL e inoltra le richieste al server Python sulla porta interna (es. 8000).
  - Su PaaS (Railway, Render, ecc.) HTTPS è spesso già incluso.

---

## 4. **Dati e persistenza**

- **Ora**:  
  - Database clinici: file JSON nella root del progetto (es. `dati_ottimizzati_v5_1.json`) serviti dal server.  
  - Dati utente: `triage_patients_server.json`, `triage_cases_server.json`, `triage_feedback_server.json` scritti sul disco.
- **Online**:
  - **File JSON dei dataset**: vanno messi sul server (stessa directory o path configurato) così le richieste tipo `/dati_ottimizzati_v5_1.json` (o il path che usa oggi l’app) continuano a funzionare.
  - **Persistence pazienti/casi/feedback**:  
    - Va bene continuare con i file JSON **solo se** il server ha disco persistente e backup.  
    - Per qualcosa di più robusto: migrare a un **database** (es. SQLite, PostgreSQL) e adattare `server.py` (o una versione Flask/FastAPI) a leggere/scrivere lì invece che sui JSON.

---

## 5. **Sicurezza e accesso**

- **Ora**: nessun login; chiunque può usare le API e i dati se arriva al server.
- **Online**:
  - **Autenticazione**: se l’app è usata da più persone (es. veterinari), serve almeno un login (sessioni, JWT, o “magic link”) e proteggere le API.
  - **CORS**: le API usano path relativi (`/api/...`), quindi finché frontend e backend sono sullo **stesso dominio** non serve configurare CORS. Se in futuro separi frontend (es. su altro dominio) e backend, andranno impostate le intestazioni CORS lato server.
  - **Segreti**: niente API key o password nel frontend (JavaScript); eventuali chiavi solo lato server e in variabili d’ambiente.

---

## 6. **Configurazione e variabili d’ambiente**

- **Ora**: path dei file (feedback, pazienti, casi) e root sono passati da `start_web.ps1` / argomenti a `server.py`.
- **Online**:  
  - Stessi parametri (root, path dei JSON, porte) possono essere letti da **variabili d’ambiente** (es. `FEEDBACK_FILE`, `PATIENTS_FILE`, `ROOT`) per non hardcodare path e per differenziare sviluppo/produzione.

---

## 7. **Riepilogo: cosa manca per andare online**

| Cosa | Stato attuale | Da fare |
|------|----------------|--------|
| Hosting | Solo locale | Server/VPS o PaaS sempre raggiungibile da internet |
| Binding | `localhost` | Ascoltare su `0.0.0.0` e porta esposta (o dietro proxy) |
| HTTPS | Assente | Certificato (es. Let’s Encrypt) + reverse proxy o uso del HTTPS del PaaS |
| File statici + API | OK (path relativi) | Assicurarsi che root e path dei JSON siano corretti sul server |
| Persistenza | JSON su disco | Stesso schema OK; opzionale: migrare a DB |
| Autenticazione | Nessuna | Aggiungere login/controllo accesso se l’app è multi-utente |
| Configurazione | Script/argomenti | Usare variabili d’ambiente in produzione |

---

## 8. **Passi minimi per un “online” base**

1. **Server** con Python 3 (VPS o PaaS).
2. **Copiare** sul server: cartella `web/`, i file JSON dei dataset che usi, e `server.py` (e dipendenze, se le aggiungi).
3. **Avviare** il server in ascolto su `0.0.0.0` (es. `--host 0.0.0.0 --port 8000`).
4. **Mettere davanti** Nginx/Caddy con HTTPS (Let’s Encrypt) che inoltra a `localhost:8000`.
5. **Dominio o IP**: puntare un nome (es. `app.ildominio.it`) o l’IP del server alla macchina.
6. (Opzionale) Aggiungere **login** e **backup** dei file JSON (o migrazione a DB).

Se mi dici se preferisci **VPS** (massimo controllo) o **PaaS** (meno gestione), posso suggerire i comandi/configurazioni passo passo per uno dei due.
