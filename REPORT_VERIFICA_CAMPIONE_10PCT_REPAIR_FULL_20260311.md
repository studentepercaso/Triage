# Verifica campionaria 10% dataset `repair_full`

- Data verifica: 2026-03-11
- Dataset: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Universo: 708 voci
- Campione casuale: 71 voci (10%)
- Seed campione: `20260311`

## Metodo

Sono stati eseguiti due controlli distinti:

1. Lettura locale del 10% del dataset per valutare leggibilita, qualita editoriale e completezza.
2. Spot-check clinico su un sottoinsieme rappresentativo del campione confrontando i punti principali con fonti veterinarie ufficiali.

Questa verifica NON equivale a revisione clinica completa riga per riga dell'intero dataset.

## Esito sintetico

Il dataset `repair_full` e nettamente migliore del `v5.1` ed e spesso clinicamente sensato, ma non e ancora "pulito" a livello editoriale.

Giudizio operativo:

- Mappatura/uso UI: buono come dataset unico di default.
- Leggibilita: generalmente buona, ma non uniforme.
- Pulizia editoriale: ancora insufficiente per considerarlo rifinito.
- Correttezza clinica: nello spot-check non ho trovato errori medici gravi evidenti; i problemi ricorrenti sono soprattutto di completezza, localizzazione residua e residui di marcatori inline.

## Difetti ricorrenti nel campione

Su 71 voci campionate:

- 23/71 hanno `CAUSE` o `CAUSA` vuota (`&`).
- 2/71 hanno `CAUSE` valorizzata con `See Pathophysiology.` invece di una causa scritta bene.
- 2/71 hanno ancora elenchi causa in inglese dentro la sezione cause.
- 17/71 hanno almeno una sezione `N/D`.
- 11/71 hanno ancora residui inglesi in `ABBREVIAZIONI` o `MISCELLANEA`.
- 1/71 ha un titolo chiaramente corrotto: pagina 1232.
- 70/71 contengono ancora marcatori inline tipo `[CAUSA]`, `[VARIE]`, `[TRATTAMENTO]`, `[SEGUI_UP]`.

## Esempi positivi

Le seguenti voci campionate risultano complessivamente leggibili e clinicamente coerenti a una prima lettura:

- 176 `Anoressia`
- 188 `Stenosi aortica`
- 248 `Tossicosi da batteria`
- 640 `Reflusso gastroesofageo`
- 644 `Giardiasi`
- 756 `Ipercapnia`
- 1140 `Malattia del pericardio`
- 1408 `Trombocitopatie`
- 1502 `Trauma della colonna vertebrale`

## Esempi problematici

- 194 `Fistola artero-venosa e malformazione artero-venosa`: `CAUSE: &`, `PROCEDURE_DIAGNOSTICHE: N/D`.
- 526 `Encefalite secondaria a migrazione parassitaria`: `CAUSE: &`, residui inglesi in sezioni di supporto.
- 1216 `Prostatomegalia`: lista cause ancora in inglese.
- 1232 titolo corrotto e tronco.
- 1298 `Malattia da avvelenamento da salmone`: contenuto clinico plausibile ma con residui editoriali.
- 1376 `Meningite-arterite sensibile agli steroidi: cani`: contenuto plausibile, ma `CAUSE: &`.
- 1454 `Urolitiasi, ossalato di calcio`: contenuto plausibile, ma `CAUSE: See Pathophysiology.`

## Nota renderer/UI

I marcatori inline non sono del tutto "riparati" nel dato. In UI vengono parzialmente localizzati, ma non sempre eliminati come rumore editoriale. Quindi il renderer aiuta, ma non sostituisce la pulizia del dataset.

## Spot-check clinico: esito

Ho controllato un sottoinsieme rappresentativo del campione contro fonti veterinarie ufficiali.

### Voci controllate

- 248 `Tossicosi da batteria`
- 510 `Distocia`
- 582 `Infezione da Calicivirus felino`
- 640 `Reflusso gastroesofageo`
- 644 `Giardiasi`
- 806 `Ipocalcemia`
- 1140 `Malattia del pericardio`
- 1144 `Ernia perineale`
- 1220 `Proteinuria`
- 1278 `Distacco di retina`
- 1298 `Malattia da avvelenamento da salmone`
- 1376 `Meningite-arterite sensibile agli steroidi: cani`
- 1454 `Urolitiasi, ossalato di calcio`

### Risultato per voce

- `Tossicosi da batteria`: coerente ad alto livello. Le fonti confermano danno caustico/elettrochimico rapido, emergenza clinica, lavaggio orale e controindicazione a indurre il vomito.
- `Distocia`: coerente. I criteri temporali e il ruolo dell'inerzia uterina/ostruzione sono in linea con Merck.
- `Infezione da Calicivirus felino`: coerente ad alto livello. Ulcere orali, coinvolgimento respiratorio, forme lievi/autolimitanti e forme sistemiche gravi risultano allineate.
- `Reflusso gastroesofageo`: coerente nei punti principali. Segni e trattamento sono compatibili con Merck, ma la sezione cause nel dataset e vuota.
- `Giardiasi`: coerente nei punti principali. Eziologia, frequenza maggiore nei giovani, frequente assenza di segni negli adulti e approccio diagnostico/terapeutico sono allineati; resta il problema editoriale di `CAUSE: &`.
- `Ipocalcemia`: coerente. Preferenza per calcio ionizzato, effetti di ipoalbuminemia/alcalosi e segni neuromuscolari sono confermati.
- `Malattia del pericardio`: coerente. Effusione, tamponamento, ascite, giugulari turgide, suoni cardiaci ovattati e cause frequenti sono allineati.
- `Ernia perineale`: coerente ad alto livello. ACVS conferma coinvolgimento di colon/vescica e importanza del trattamento chirurgico; il rischio di recidiva riportato nel dataset e plausibile.
- `Proteinuria`: coerente a livello concettuale. La classificazione in prerenale/renale/postrenale e il legame con malattia glomerulare sono allineati; non ho rivalidato in modo indipendente ogni soglia numerica.
- `Distacco di retina`: coerente. Perdita della vista, ruolo dell'ipertensione e prognosi riservata nei distacchi completi sono allineati.
- `Malattia da avvelenamento da salmone`: coerente. Neorickettsia helminthoeca, trematode `Nanophyetus salmincola`, pesce crudo/poco cotto del Pacific Northwest e terapia con doxiciclina + praziquantel risultano allineati.
- `Meningite-arterite sensibile agli steroidi`: coerente ad alto livello. Giovani cani, febbre, rigidita cervicale/dolore, risposta ai corticosteroidi e rischio di recidiva sono compatibili con le fonti.
- `Urolitiasi, ossalato di calcio`: coerente nei punti clinici generali. Segni urinari e quadro generale dell'urolitiasi sono allineati; resta un difetto editoriale/localizzativo nella sezione cause.

## Conclusione

Il dataset `repair_full` e utilizzabile come base UX molto migliore del `v5.1`, ma il campione mostra che non e ancora rifinito come contenuto finale "pulito".

Il problema principale non sembra essere la correttezza clinica di base, bensi:

- sezioni causa lasciate vuote o non sviluppate
- residui inglesi
- marcatori inline rimasti nel testo
- alcune sezioni `N/D`
- almeno un titolo corrotto

## Priorita di correzione consigliate

1. Correggere la voce con titolo corrotto (pag. 1232).
2. Ripulire tutte le `CAUSE` con `&` o `See Pathophysiology.`
3. Tradurre e normalizzare le `CAUSE` residue in inglese (almeno pag. 1216 e 1476).
4. Ripulire i marcatori inline rimasti nel testo (`[CAUSA]`, `[VARIE]`, `[SEGUI_UP]`, ecc.).
5. Fare un secondo passaggio su `ABBREVIAZIONI` e `MISCELLANEA`.

## Fonti usate per lo spot-check

- Pet Poison Helpline, battery ingestion:
  - https://www.petpoisonhelpline.com/pet-tips/what-happens-if-a-dog-swallows-a-battery/
- Merck Veterinary Manual, dystocia:
  - https://www.merckvetmanual.com/reproductive-system/reproductive-diseases-of-the-female-small-animal/dystocia-in-small-animals
- Merck Veterinary Manual, feline respiratory disease complex / calicivirus:
  - https://www.merckvetmanual.com/cat-owners/lung-and-airway-disorders-of-cats/feline-respiratory-disease-complex-feline-viral-rhinotracheitis-feline-calicivirus
- Merck Veterinary Manual, esophagitis in small animals:
  - https://www.merckvetmanual.com/digestive-system/diseases-of-the-esophagus-in-small-animals/esophagitis-in-small-animals
- Merck Veterinary Manual, giardiasis in animals:
  - https://www.merckvetmanual.com/digestive-system/giardiasis-giardia/giardiasis-in-animals
- Merck Veterinary Manual, hypocalcemia in small animals:
  - https://www.merckvetmanual.com/metabolic-disorders/disorders-of-calcium-metabolism/hypocalcemia-in-small-animals
- Merck Veterinary Manual, pericardial disease in dogs and cats:
  - https://www.merckvetmanual.com/circulatory-system/various-heart-diseases-in-dogs-and-cats/pericardial-disease-in-dogs-and-cats
- Merck Veterinary Manual, glomerular disease in dogs and cats:
  - https://www.merckvetmanual.com/urinary-system/noninfectious-diseases-of-the-urinary-system-in-small-animals/glomerular-disease-in-dogs-and-cats
- Merck Veterinary Manual, retinal detachment in small animals:
  - https://www.merckvetmanual.com/emergency-medicine-and-critical-care/ophthalmic-emergencies-in-small-animals/retinal-detachment-in-small-animals
- Merck Veterinary Manual, salmon poisoning disease in dogs:
  - https://www.merckvetmanual.com/infectious-diseases/rickettsial-diseases-in-dogs/salmon-poisoning-disease-in-dogs
- Merck Veterinary Manual, overview of urolithiasis in small animals:
  - https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/overview-of-urolithiasis-in-small-animals
- Merck Veterinary Manual, urolithiasis in dogs:
  - https://www.merckvetmanual.com/urinary-system/urolithiasis-in-small-animals/urolithiasis-in-dogs
- American College of Veterinary Surgeons, perineal hernias:
  - https://www.acvs.org/small-animal/caudal-hernia/
- VCA Animal Hospitals, meningitis in dogs:
  - https://vcahospitals.com/know-your-pet/meningitis-in-dogs
