# Verifica online (campione casuale di 10 voci)

- Data report: 2026-02-05
- Dataset: `veterinary_database_tradotto_aggiornato_pulito.json`
- Campionamento: 10 voci casuali (seed `20260205`), filtrate per titoli “usabili” (10–120 caratteri; esclusi `BASI`, `continua`, ecc.).
- Obiettivo: confronto *ad alto livello* tra ciò che c’è nel DB e fonti online affidabili (linee guida / review / manuali).  
  Nota: non riporto testo esteso del libro (copyright); riassumo solo punti verificabili e problemi strutturali.

## Sintesi esiti

| # | idx | Pag. | Voce | Esito | Nota |
|---:|---:|---:|---|---|---|
| 1 | 260 | 610 | Diarrea dell'intestino crasso sensibile alle fibre | OK/WARN | Contenuto coerente; `AGGIORNAMENTI_UE` poco pertinente (biopsie GI) |
| 2 | 537 | 1170 | Polmonite eosinofila | OK/WARN | Contenuto coerente; `AGGIORNAMENTI_UE` non pertinente (biopsie GI) |
| 3 | 380 | 852 | Enteropatia immunoproliferativa dei Basenji | FAIL | Titolo ≠ contenuto (testosterone/infertilità maschile/eiaculazione retrograda) |
| 4 | 0 | 84 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | OK/WARN | Coerente ma molte sezioni restano in inglese |
| 5 | 154 | 396 | Anomalie oculari congenite | FAIL | Titolo ≠ contenuto (malformazioni vertebrali/midollo: atlantoassiale, spina bifida, ecc.) |
| 6 | 103 | 294 | Infezioni da coronavirus canino | FAIL | Titolo ≠ contenuto (CDV/cimurro: convulsioni, mioclono, vaccino MLV-CDV) |
| 7 | 351 | 794 | Ipertensione arteriosa sistemica | FAIL | Titolo ≠ contenuto (osteodistrofia ipertrofica/metaphyseal osteopathy) |
| 8 | 611 | 1320 | Disturbi dello sviluppo sessuale | OK/WARN | Contenuto coerente; `AGGIORNAMENTI_UE` non pertinente (vaccinazioni/nutrizione) |
| 9 | 692 | 1488 | Aritmie ventricolari e morte improvvisa nei pastori tedeschi | WARN | Contenuto centrato su FV/RCP (RECOVER), non su screening/gestione breed‑specific |
| 10 | 546 | 1188 | Policitemia Vera | OK/WARN | Coerente; `FOLLOW_UP` parzialmente in inglese |

Legenda:
- **OK**: titolo/concetti coerenti con fonti online.
- **WARN**: coerente ma con problemi di qualità (sezioni in inglese, `AGGIORNAMENTI_UE` irrilevanti, contenuto incompleto/non localizzato).
- **FAIL**: forte disallineamento titolo ↔ contenuto (serve “rimappare” la voce o rigenerarla).

---

## 1) Diarrea dell'intestino crasso sensibile alle fibre (idx 260, pag. 610)

**DB (sintesi)**
- Diarrea cronica “large bowel” nel cane con segni tipici (muco/ematochezia/tenesmo/urgenza) e risposta a fibre solubili.
- Iter: esclusione parassiti (flottazioni), imaging spesso nella norma; trial dietetici/antiparassitari; poi integrazione di fibre.
- Nota qualità: alcune sezioni sono ancora in inglese; `CAUSE` è un placeholder (`&`).

**Fonti online (campione)**
- Studio clinico su dieta altamente digeribile + psyllium + probiotici in diarrea cronica del grosso intestino: `https://pmc.ncbi.nlm.nih.gov/articles/PMC10657968/`
- Trial su dieta terapeutica ad alto contenuto di fibre in diarrea cronica del grosso intestino: `https://avmajournals.avma.org/view/journals/javma/255/6/javma.255.6.684.xml`

**Confronto / differenze**
- Coerente: la letteratura supporta che una quota di diarree croniche del grosso intestino migliora con strategie dietetiche (fibre/psyllium ± probiotici).
- Da migliorare: `AGGIORNAMENTI_UE` oggi cita linee guida su biopsie GI (utili in generale, ma non “mirate” alla *fiber responsive*).

**Azione suggerita**
- Sostituire/affiancare `AGGIORNAMENTI_UE` con fonti specifiche su management dietetico (fibre/psyllium) e criteri pratici di selezione dei casi.

---

## 2) Polmonite eosinofila (idx 537, pag. 1170)

**DB (sintesi)**
- Definizione/fisiopatologia coerenti (risposta immunomediata con eosinofili; differenziali: parassiti/funghi/batteri; fattori di rischio legati a filaria/ambiente).
- Nota qualità: nel dataset mancano sezioni terapeutiche “forti” (es. TRATTAMENTO/FARMACI) oppure sono poco evidenti; `AGGIORNAMENTI_UE` è fuori tema (GI).

**Fonti online (campione)**
- Review/serie su eosinophilic bronchopneumopathy nel cane: `https://pmc.ncbi.nlm.nih.gov/articles/PMC9548439/`

**Confronto / differenze**
- Coerente: quadro clinico e approccio diagnostico (inclusa differenziazione da parassitosi/fungine) compatibili con la letteratura.
- Da migliorare: aggiornamenti dovrebbero puntare a fonti respiratorie (non GI) e rendere più esplicito il “percorso” terapeutico/monitoraggio.

**Azione suggerita**
- Rimappare `AGGIORNAMENTI_UE` su fonti respiratorie; verificare che il DB contenga davvero sezioni di terapia/monitoraggio per questa voce (o rigenerarle).

---

## 3) Enteropatia immunoproliferativa dei Basenji (idx 380, pag. 852)

**DB (problema)**
- Il testo parla di **testosterone/FSH/LH**, insufficienza testicolare e farmaci come **pseudoefedrina/fenilpropanolamina** per eiaculazione retrograda → non è un quadro GI/enteropatia.

**Fonti online (campione)**
- Descrizione classica/serie storiche della patologia: `https://pubmed.ncbi.nlm.nih.gov/6608887/` e `https://pubmed.ncbi.nlm.nih.gov/6711978/`

**Confronto / differenze**
- Disallineamento netto: le fonti descrivono una enteropatia/linfopatia intestinale tipica di razza; nel DB la voce è un disturbo endocrino‑riproduttivo.

**Azione suggerita**
- Marcare la voce come **corrotta** e rifare il mapping titolo↔testo (o rigenerare l’entry dalla sorgente).

---

## 4) Aborto spontaneo (interruzione precoce della gravidanza) - Gatti (idx 0, pag. 84)

**DB (sintesi)**
- Definizione chiara e lista di cause infettive/non infettive (batteri, protozoi, virus; patologie uterine/ovariche).
- Nota qualità: alcune sezioni sono rimaste in inglese (es. `CAUSE`).

**Fonti online (campione)**
- Review open‑access su pregnancy loss in cane/gatto (virale + non infettivo): `https://pmc.ncbi.nlm.nih.gov/articles/PMC10829419/`
- Manuale (panoramica riproduttiva/infertilità): `https://www.merckvetmanual.com/reproductive-system/infertility-in-dogs-and-cats/infertility-in-dogs-and-cats`
- Review (batteri/protozoi) – abstract: `https://pubmed.ncbi.nlm.nih.gov/27765223/`

**Confronto / differenze**
- Coerente: l’impostazione “cause infettive vs non infettive” e i patogeni principali sono in linea con review/manuali.
- Da verificare: priorità/forza dell’evidenza per alcuni agenti varia tra fonti (es. alcuni virus/batteri sono più rari o opportunisti).

**Azione suggerita**
- Tradurre le sezioni rimaste in inglese e, se vuoi “localizzare”, aggiungere note su quali cause sono più frequentemente riportate in EU/Italia (quando supportato da fonti).

---

## 5) Anomalie oculari congenite (idx 154, pag. 396)

**DB (problema)**
- Il testo parla di **malformazioni vertebrali/neurologiche** (atlantoassiale, spina bifida, compressione midollare), non di difetti oculari (cornea/iride/retina, ecc.).

**Fonti online (campione)**
- Studio su anomalie oculari congenite nel cane (epidemiologia/razze): `https://pubmed.ncbi.nlm.nih.gov/24568225/`

**Confronto / differenze**
- Disallineamento netto: “ocular anomalies” online ≠ contenuto “spinale” nel DB.

**Azione suggerita**
- Marcare la voce come **corrotta** e rifare mapping/rigenerazione. In alternativa, rinominare correttamente l’entry se vuoi salvare il testo (ma va capito qual è il titolo giusto).

---

## 6) Infezioni da coronavirus canino (idx 103, pag. 294)

**DB (problema)**
- La voce descrive chiaramente **CDV/cimurro** (convulsioni, mioclono, vaccino MLV‑CDV, immunosoppressione) e non un *enteric canine coronavirus*.

**Fonti online (campione)**
- Review su canine coronavirus (enterico/respiratorio): `https://pmc.ncbi.nlm.nih.gov/articles/PMC7148638/`
- Nota epidemiologica (Emerging Infectious Diseases): `https://pmc.ncbi.nlm.nih.gov/articles/PMC3294346/`
- Focus clinico (SAVSNET): `https://www.liverpool.ac.uk/savsnet/focus-on/canine-coronavirus/`
- WSAVA 2024 (vaccini; coronavirus tipicamente non‑core): `http://wsava.org/wp-content/uploads/2024/03/WSAVA-vaccination-guidelines-2024.pdf`

**Confronto / differenze**
- Disallineamento netto: le fonti online descrivono principalmente gastroenterite (CECoV), mentre il DB tratta cimurro.

**Azione suggerita**
- Correggere la voce (rimappare titolo↔testo).  
  Nota: l’attuale `AGGIORNAMENTI_UE` cita WSAVA vaccini: utile, ma va applicato alla voce corretta.

---

## 7) Ipertensione arteriosa sistemica (idx 351, pag. 794)

**DB (problema)**
- Il testo è su **osteodistrofia ipertrofica/metaphyseal osteopathy** (cuccioli, dolore metafisario, piressia, FANS, vitamina C), non su pressione arteriosa.

**Fonti online (campione)**
- Consenso ACVIM su diagnosi/gestione dell’ipertensione nel cane/gatto: `https://pmc.ncbi.nlm.nih.gov/articles/PMC6204311/`

**Confronto / differenze**
- Disallineamento totale: mancano concetti chiave dell’ipertensione (misurazione, TOD/retina/rene, target pressori, terapia tipo amlodipina, ecc.).

**Azione suggerita**
- Marcare la voce come **corrotta** e rifare mapping/rigenerazione.

---

## 8) Disturbi dello sviluppo sessuale (idx 611, pag. 1320)

**DB (sintesi)**
- Definizione/fisiopatologia coerenti (XX/XY, SRY/SOX9, WNT4/RSPO1, differenziazione gonadica/fenotipica).
- Nota qualità: `AGGIORNAMENTI_UE` è fuori tema (vaccini/nutrizione).

**Fonti online (campione)**
- Review open‑access su DSD in medicina veterinaria: `https://pmc.ncbi.nlm.nih.gov/articles/PMC10231620/`

**Confronto / differenze**
- Coerente: la descrizione dei meccanismi e del range fenotipico è allineata.
- Da migliorare: aggiornamenti/linee guida dovrebbero puntare a fonti specifiche DSD (diagnostica genetica, imaging, gestione clinica/sterilità).

**Azione suggerita**
- Rimappare `AGGIORNAMENTI_UE` su review/consensi DSD; aggiungere (se manca) una sezione operativa su diagnostica (cariotipo, AMH/testosterone, imaging, ecc.).

---

## 9) Aritmie ventricolari e morte improvvisa nei pastori tedeschi (idx 692, pag. 1488)

**DB (sintesi)**
- Contenuto molto centrato su **FV/RCP** (epinefrina, vasopressina, note su lidocaina/amiodarone, riferimenti RECOVER).
- Poco o nulla su *screening Holter*, criteri di rischio, gestione cronica breed‑specific.

**Fonti online (campione)**
- Cornell (overview su GSD e aritmie): `https://www.vet.cornell.edu/departments/riney-canine-health-center/canine-health-information/german-shepherd-dogs-and-arrhythmias`
- Paper (ereditarietà e morte improvvisa; abstract): `https://pubmed.ncbi.nlm.nih.gov/28992951/`

**Confronto / differenze**
- Parzialmente coerente (aritmie ventricolari/sudden death), ma il DB tratta soprattutto emergenza (FV) più che la sindrome di razza e la gestione.

**Azione suggerita**
- Aggiungere/agganciare fonti specifiche sulla condizione del Pastore Tedesco (Holter, pattern aritmico, prognosi e opzioni terapeutiche), separando “emergenza FV” da “sindrome breed‑specific”.

---

## 10) Policitemia Vera (idx 546, pag. 1188)

**DB (sintesi)**
- Quadro coerente: iperviscosità, PCV alto, esclusione cause secondarie, terapia con salasso e idrossiurea; follow‑up con emocromi seriati.
- Nota qualità: `FOLLOW_UP` è in inglese.

**Fonti online (campione)**
- Merck Vet Manual (panoramica policitemia): `https://www.merckvetmanual.com/circulatory-system/blood-disorders-of-dogs-and-cats/polycythemia-in-dogs-and-cats`
- Case report (JAK2 V617F in gatto): `https://pmc.ncbi.nlm.nih.gov/articles/PMC11020058/`

**Confronto / differenze**
- Coerente: approccio diagnostico e terapia (salasso ± idrossiurea) sono compatibili con le fonti.
- Da verificare: la parte “JAK2” è supportata almeno in alcuni casi (es. case report), ma serve cautela nel generalizzarla a tutte le specie/casi.

**Azione suggerita**
- Tradurre `FOLLOW_UP` e aggiungere una nota “evidenza JAK2: limitata/caso‑dipendente” se vuoi essere conservativo.

---

## Conclusione (importante)

Nel campione casuale di 10 voci, **5 risultano chiaramente disallineate** (titolo ↔ contenuto) e **molte `AGGIORNAMENTI_UE` sono agganciate a fonti non pertinenti** (es. linee guida biopsie GI applicate a polmonite; linee guida vaccinali applicate a DSD).

**Prima di “localizzare”/riscrivere contenuti**, conviene:
1) fare un audit sistematico di coerenza titolo‑testo su tutto il DB,
2) correggere il mapping/estrazione,
3) solo dopo fare l’allineamento EU/Italia (farmaci/linee guida) con fonti affidabili.

