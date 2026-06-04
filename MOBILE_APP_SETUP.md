# Setup App iOS e Android

## Stato attuale

Il repository era nato come app web locale e non era ancora pronto per iOS/Android per questi motivi:

- dipendenza da `web/server.py` per pazienti, casi e feedback;
- dataset attivo fuori dalla cartella `web/`;
- assenza di manifest/configurazione app installabile;
- assenza di uno scaffold nativo (`Capacitor`, `Android`, `iOS`).

La base mobile ora e stata avviata.

Stato dopo questo passaggio:

- dipendenze npm installate;
- bundle mobile generabile in `mobile-shell/www`;
- progetto Android generato in `android/`;
- progetto iOS generato in `ios/`;
- sincronizzazione Capacitor eseguita almeno una volta.

## Cosa e stato aggiunto

- `package.json` con script mobile basati su Capacitor;
- `capacitor.config.json` con `webDir` puntato a `mobile-shell/www`;
- `scripts/build_mobile_bundle.mjs` per creare un bundle mobile con dataset incorporato;
- `web/app-config.js` per rendere la UI configurabile senza modificare `app.js`;
- fallback locale in `web/app.js` per:
  - feedback
  - pazienti
  - casi
  - dashboard follow-up
- `web/manifest.webmanifest` e `web/icons/app-icon.svg`;
- `web/sw.js` pronto per uso PWA se abilitato.

## Nuovo flusso mobile

Il bundle mobile viene generato in:

- `mobile-shell/www`

Contenuto:

- copia della UI web;
- `app-config.js` specifico per mobile;
- dataset attivo copiato in `mobile-shell/www/data/current-dataset.json`;
- persistenza locale via `localStorage` al posto delle API del server Python.

## Comandi

Installazione dipendenze:

```powershell
npm install
```

Genera il bundle mobile:

```powershell
npm run mobile:bundle
```

Sincronizza il bundle con Capacitor:

```powershell
npm run mobile:sync
```

Smoke test del percorso mobile:

```powershell
npm run test:mobile:smoke
```

Aggiungi piattaforme native:

```powershell
npm run mobile:add:android
npm run mobile:add:ios
```

Apri i progetti nativi:

```powershell
npm run mobile:open:android
npm run mobile:open:ios
```

## Test allineati

Il test standard del layer mobile e `npm run test:mobile:smoke`.

Verifica:

- sintassi `web/app.js`;
- build bundle locale;
- config runtime mobile;
- sync Capacitor;
- presenza del dataset incorporato nel bundle;
- copia del dataset nei progetti nativi gia generati.

Comportamento atteso:

- fallisce se il bundle o gli asset nativi non sono coerenti;
- segnala come `warning` la mancanza di `java` o `xcodebuild`, perche sono blocker di toolchain e non del codice web/mobile.

## Cosa manca ancora

Questa base non conclude da sola il rilascio store. Restano da fare:

### 1. Build nativa vera e propria

I progetti `android/` e `ios/` esistono gia, ma per compilare servono ancora gli ambienti nativi corretti:

- Android Studio per Android
- Xcode su macOS per iOS

### 2. Asset store-grade

Serve ancora una passata finale su:

- icone PNG ufficiali per App Store / Play Store;
- splash screen dedicate;
- branding finale.

### 3. Sync remoto opzionale

La base mobile ora funziona in modalita locale/offline. Se vuoi sincronizzare tra dispositivi o operatori, servira un backend remoto vero per:

- pazienti;
- casi;
- feedback;
- eventuale autenticazione.

### 4. Funzioni native opzionali

Non sono ancora integrate:

- notifiche locali per follow-up;
- backup file nativo;
- condivisione/export verso file system nativo;
- analytics/crash reporting.

## Raccomandazione

Per questa codebase il percorso corretto e:

1. mantenere la UI HTML/CSS/JS esistente;
2. usare Capacitor come wrapper iOS/Android;
3. usare il bundle locale per il dataset;
4. tenere la persistenza locale come baseline;
5. aggiungere backend remoto solo se serve sincronizzazione multi-dispositivo.
