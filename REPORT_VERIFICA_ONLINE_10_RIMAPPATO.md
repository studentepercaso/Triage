# Verifica online (campione casuale di 10 voci) — DB rimappato

- Data report: 2026-02-05
- Dataset: `veterinary_database_tradotto_aggiornato_pulito_rimappato.json`
- Campionamento: 10 voci casuali (seed `20260205-rimappato-1`), filtrate su `tipo_contenuto=disease` e titoli “usabili” (10–120 caratteri).
- Obiettivo: confronto *ad alto livello* tra ciò che c’è nel DB e fonti online affidabili (manuali veterinari / review / case-series).
  - Nota copyright: non riporto testo esteso del libro; riassumo soltanto aspetti verificabili.
  - Nota clinica: non è un consiglio medico; serve a validare coerenza e direzione del contenuto.

## Check rapidi (DB)

- Coerenza titolo ↔ testo (anchor check su testo EN originale): **10/10 OK** (tutti i titoli campionati compaiono nel contenuto della voce).
- Molte voci sono pagine “continua”: nel DB questo è indicato con `(continua)` e può implicare che alcune sezioni siano parziali.

## Sintesi esiti

| # | idx | Pag. | Voce | Esito | Nota |
|---:|---:|---:|---|---|---|
| 1 | 205 | 498 | Malformazione della placca duttale (fibrosi epatica congenita) | OK/WARN | Patologia rara: ok a livello concettuale; utile curare fonti/aggiornamenti |
| 2 | 21 | 126 | Aggressione verso persone/cani sconosciuti — cani | OK/WARN | Coerente; tema “comportamento” richiede fonti specifiche e prudenza |
| 3 | 9 | 102 | Addome acuto (continua) | WARN | Sindrome d’emergenza; pagina “continua” → contenuto per definizione incompleto |
| 4 | 192 | 472 | Comportamento distruttivo — cani (continua) | WARN | Spesso multifattoriale (noia/ansia/separazione); “continua” |
| 5 | 548 | 1194 | Cistite polipoide (continua) | OK/WARN | Allineata alle descrizioni cliniche; importante distinzione vs neoplasia |
| 6 | 699 | 1502 | Trauma della colonna vertebrale (continua) | OK/WARN | Coerente; gestione dipende da gravità/neurologia (fonti generali) |
| 7 | 194 | 476 | Diabete con stato iperglicemico iperosmolare (continua) | OK/WARN | Coerente; nel DB restano placeholder in alcune sezioni |
| 8 | 388 | 868 | Malattia del disco intervertebrale, toracolombare (continua) | OK/WARN | Coerente; tema molto trattato in manuali/review |
| 9 | 318 | 726 | Epatotossine (continua) | WARN | Macro-argomento; utile strutturare per sostanza/approccio diagnostico |
| 10 | 408 | 910 | Leptospirosi | OK/WARN | Coerente; zoonosi → bene agganciare linee guida/localizzazione |

Legenda:
- **OK**: concetti/titolo coerenti con fonti online.
- **WARN**: coerente ma con limiti (voce “continua”, placeholder, o tema troppo ampio/da localizzare).
- **FAIL**: disallineamento netto titolo ↔ contenuto (non emerso in questo campione).

---

## 1) Malformazione della placca duttale (fibrosi epatica congenita) (idx 205, pag. 498)

**DB (check)**
- Titolo EN: `Ductal Plate Malformation (Congenital Hepatic Fibrosis)`
- Voce “continua”: **no**
- `AGGIORNAMENTI_UE`: **sì** (presente)

**Fonti online (campione)**
- PubMed: `https://pubmed.ncbi.nlm.nih.gov/26797094/`
- PubMed: `https://pubmed.ncbi.nlm.nih.gov/20080489/`

**Confronto / differenze**
- Coerente: le fonti descrivono un disordine dello sviluppo biliare con fibrosi portale/bridging e segni clinici legati a malattia epatica (enzimi aumentati, segni GI, versamento, encefalopatia in casi gravi).
- Da migliorare: essendo patologia rara, conviene curare bene *diagnosi differenziale / imaging / istologia* e collegare aggiornamenti specifici (se disponibili).

---

## 2) Aggressione verso persone/cani sconosciuti — cani (idx 21, pag. 126)

**DB (check)**
- Titolo EN: `Aggression to Unfamiliar People and Unfamiliar Dogs—Dogs`
- Voce “continua”: **no**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- Merck Vet Manual (behavior problems / aggression): `https://www.merckvetmanual.com/behavior/behavior-of-dogs/behavior-problems-of-dogs`
- PubMed (fattori associati ad aggressività verso persone): `https://pubmed.ncbi.nlm.nih.gov/33941802/`

**Confronto / differenze**
- Coerente: le fonti inquadrano l’aggressività come problema comportamentale multifattoriale (motivazioni, trigger ambientali, fattori individuali) e richiedono approccio prudente.
- Nota: questo tipo di voce beneficia di fonti “veterinary behavior” (DACVB/ECAWBM) e di una separazione più netta tra *gestione del rischio* e *intervento comportamentale*.

---

## 3) Addome acuto (continua) (idx 9, pag. 102)

**DB (check)**
- Titolo EN: `Acute Abdomen (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- PubMed (approccio/gestione): `https://pubmed.ncbi.nlm.nih.gov/15698916/`
- PubMed (approccio chirurgico, diagnostica e triage): `https://pubmed.ncbi.nlm.nih.gov/12772870/`

**Confronto / differenze**
- Coerente: le fonti trattano l’“acute abdomen” come emergenza che richiede stabilizzazione rapida, imaging e decisione medico/chirurgica.
- Limitazione attesa: essendo “continua”, la pagina potrebbe essere sbilanciata su parti operative (farmaci/monitoraggio) senza ripetere definizioni/differenziali.

---

## 4) Comportamento distruttivo — cani (continua) (idx 192, pag. 472)

**DB (check)**
- Titolo EN: `Destructive Behavior—Dogs (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- Merck Vet Manual (destructive behaviors / differenziali): `https://www.merckvetmanual.com/behavior/behavior-of-dogs/behavior-problems-of-dogs`
- Merck (versione owners, panoramica): `https://www.merckvetmanual.com/dog-owners/behavior-of-dogs/behavior-problems-in-dogs`

**Confronto / differenze**
- Coerente: le fonti distinguono comportamenti esplorativi “normali ma indesiderati” da quelli legati ad ansia/paura (es. separazione, fobie, confinamento).
- Da migliorare: nel DB può valere la pena strutturare chiaramente *differenziali* (noia vs ansia vs trigger esterni) e includere segnali/criteri pratici (video-monitoraggio, contesto).

---

## 5) Cistite polipoide (continua) (idx 548, pag. 1194)

**DB (check)**
- Titolo EN: `Polypoid Cystitis (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- PubMed (serie di casi/feature cliniche): `https://pubmed.ncbi.nlm.nih.gov/12892301/`
- PubMed (case-series ampia): `https://pubmed.ncbi.nlm.nih.gov/40375558/`

**Confronto / differenze**
- Coerente: le fonti descrivono condizione infiammatoria cronica con lesioni polipoidi, segni urinari (es. ematuria/UTI ricorrenti) e necessità di distinguere da neoplasie (anche per sede/diagnostica).
- Nota: la “continua” può lasciare fuori parte del ragionamento differenziale; utile garantire che nel DB resti chiaro *perché* serve istologia/citologia e come gestire i follow-up.

---

## 6) Trauma della colonna vertebrale (continua) (idx 699, pag. 1502)

**DB (check)**
- Titolo EN: `Vertebral Column Trauma (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- Merck Vet Manual: `https://www.merckvetmanual.com/nervous-system/diseases-of-the-spinal-column-and-cord/trauma-of-the-spinal-column-and-cord-in-animals`

**Confronto / differenze**
- Coerente: descrizione generale (cause traumatiche, imaging avanzato quando serve, riposo/analgesia vs stabilizzazione chirurgica, prognosi legata al deficit neurologico) è allineata ai manuali.
- Da migliorare: per “localizzazione EU/IT” qui conta meno (non è un tema farmacologico specifico), ma è utile uniformare *terminologia* e *criteri prognostici*.

---

## 7) Diabete con stato iperglicemico iperosmolare (continua) (idx 194, pag. 476)

**DB (check)**
- Titolo EN: `Diabetes Mellitus With Hyperosmolar Hyperglycemic State (continued)`
- Voce “continua”: **sì**
- Placeholder in sezioni: **sì** (alcune voci hanno `&/N/D`)

**Fonti online (campione)**
- PubMed (casistica HHS in cani): `https://pubmed.ncbi.nlm.nih.gov/24102960/`

**Confronto / differenze**
- Coerente: la letteratura descrive HHS come complicanza rara e grave del diabete con iperosmolalità, spesso con comorbidità e necessità di gestione intensiva.
- Da migliorare: riempire/normalizzare le sezioni placeholder (soprattutto diagnosi/monitoraggio) per rendere la voce “operativa” e coerente.

---

## 8) Malattia del disco intervertebrale, toracolombare (continua) (idx 388, pag. 868)

**DB (check)**
- Titolo EN: `Intervertebral Disc Disease, Thoracolumbar (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- PubMed (review clinica, diagnosi e trattamento): `https://pubmed.ncbi.nlm.nih.gov/10680210/`
- Merck Vet Manual (sezione su disk disease dentro degenerative spinal diseases): `https://www.merckvetmanual.com/nervous-system/diseases-of-the-spinal-column-and-cord/degenerative-diseases-of-the-spinal-column-and-cord-in-animals`

**Confronto / differenze**
- Coerente: approccio diagnostico (neuro-localizzazione + imaging) e gestione (conservativa vs chirurgica in base a gravità) è in linea con manuali/review.
- Nota: essendo “continua”, la voce potrebbe contenere soprattutto parte terapeutica/follow-up; conviene rendere accessibile anche la parte di definizione/classificazione.

---

## 9) Epatotossine (continua) (idx 318, pag. 726)

**DB (check)**
- Titolo EN: `Hepatotoxins (continued)`
- Voce “continua”: **sì**
- `AGGIORNAMENTI_UE`: **no**

**Fonti online (campione)**
- Merck Vet Manual: `https://www.merckvetmanual.com/digestive-system/hepatic-diseases-of-small-animals/hepatotoxins-in-small-animals`

**Confronto / differenze**
- Coerente: le fonti trattano “epatotossine” come categoria ampia (farmaci, alimenti/piante, tossici ambientali) con approccio per sostanza + supporto clinico.
- Da migliorare: nel DB conviene strutturare per *sostanza* (o classe) e mettere in evidenza “red flags” e iter diagnostico comune, per evitare che la voce risulti troppo generica.

---

## 10) Leptospirosi (idx 408, pag. 910)

**DB (check)**
- Titolo EN: `Leptospirosis`
- Voce “continua”: **no**
- `AGGIORNAMENTI_UE`: **sì** (presente)

**Fonti online (campione)**
- Merck Vet Manual (overview): `https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-animals-overview`
- Merck Vet Manual (dogs): `https://www.merckvetmanual.com/infectious-diseases/leptospirosis/leptospirosis-in-dogs`

**Confronto / differenze**
- Coerente: zoonosi con presentazioni variabili (renale/epatica/respiratoria), diagnosi combinata (sierologia + PCR), e focus su prevenzione/controllo.
- Localizzazione: su leptospirosi ha senso collegare linee guida e “best practice” europee (vaccinazione e gestione del rischio) perché i protocolli possono variare per area/serovar.

---

## Conclusione rapida

In questo campione **non emergono FAIL** del tipo “titolo totalmente diverso dal contenuto”, che era il problema principale prima della rimappatura titoli. I limiti principali che restano sono:
- voci “continua” (informazione fisiologicamente spezzata);
- placeholder in alcune sezioni;
- necessità di curare/localizzare meglio gli aggiornamenti (quando presenti) e la struttura delle voci troppo “macro” (es. epatotossine).

