# Verifica aggiornamenti da nuove fonti JSON

- Data: 2026-02-05T18:59:54Z
- Baseline: `veterinary_database_tradotto_pulito_rimappato.json` (voci: **708**)
- Updated: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5.json` (voci: **708**)

## Integrità / differenze strutturali

- Voci updated non presenti in baseline (per pagina): **0**
- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **0**

## Copertura aggiornamenti

- Voci con `FONTI_ESTERNE`: **41**
- Voci con `AGGIORNAMENTI_UE`: **41**

## Fonti caricate (sanity check)

| Fonte | Categoria | File | Pagine | Pagine con testo |
|---|---|---:|---:|---:|
| Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation… | endoscopia/biopsia | 1 | 17 | 17 |
| Blackwell's Five-Minute Veterinary Consult: Laboratory Tests and Diag… | laboratorio/diagnostica | 5 | 808 | 807 |
| Nutritional Assessment Guidelines | nutrizione | 1 | 12 | 12 |
| World Small Animal Veterinary Association Global Dental Guidelines | odontoiatria | 1 | 126 | 126 |
| GUIDELINES FOR THE VACCINATION OF DOGS AND CATS | vaccinazioni | 1 | 45 | 45 |

## Categorie in `AGGIORNAMENTI_UE` + pertinenza titoli (euristica)

| Categoria | Voci | Titolo coerente* | % |
|---|---:|---:|---:|
| ENDOSCOPIA/BIOPSIA | 17 | 10 | 58.8% |
| VACCINAZIONI | 11 | 9 | 81.8% |
| ODONTOIATRIA | 9 | 9 | 100.0% |
| NUTRIZIONE | 5 | 4 | 80.0% |

*Coerenza titolo: match di parole chiave nel titolo IT/EN (euristica semplice).

## Possibili mismatch (categoria presente ma titolo non 'coerente')

- Totale: **10** (euristica, non è un giudizio clinico)

| Pag. | Voce (titolo clamp) | Categorie |
|---:|---|---|
| 596 | Infezione da virus della leucemia felina (FeLV). | VACCINAZIONI |
| 622 | Reazioni alimentari, dermatologiche | NUTRIZIONE |
| 628 | Dilatazione gastrica e sindrome del volvolo | ENDOSCOPIA/BIOPSIA |
| 630 | Disturbi della motilità gastrica | ENDOSCOPIA/BIOPSIA |
| 632 | Gastrite cronica | ENDOSCOPIA/BIOPSIA |
| 640 | Reflusso gastroesofageo | ENDOSCOPIA/BIOPSIA |
| 854 | Malattia infiammatoria intestinale (continua) | ENDOSCOPIA/BIOPSIA |
| 856 | Influenza (continua) | VACCINAZIONI |
| 904 | Leiomioma, Stomaco, Intestino Tenue e Crasso | ENDOSCOPIA/BIOPSIA |
| 1344 | Disbiosi dell'intestino tenue | ENDOSCOPIA/BIOPSIA |

## Campione (voci aggiornate)

| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |
|---:|---|---|---|
| 294 | Cimurro canino (continua) | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 3, 36, 7, 17, 23 — termini: cani… |
| 300 | Parvovirus canino (continua) | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 34, 3, 7, 43, 44 — termini: parv… |
| 322 | Cardiomiopatia, Nutrizionale (continua) | NUTRIZIONE | - Nutritional Assessment Guidelines — pag. 1, 2, 3, 5, 6 — termini: nutrizionale |
| 382 | Colite e proctite | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 446 | Carie dentale | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 1, 2, 3, 4, 5… |
| 582 | Infezione da Calicivirus felino (continua) | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 32, 3, 4, 39, 20 — termini: cali… |
| 604 | Riassorbimento dei denti felini (riassorbimento odontoclastico) | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 4, 30, 31, 32… |
| 636 | Gastroenterite, sindrome da diarrea emorragica acuta | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 642 | Ostruzione gastrointestinale (continua) | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 844 | Enteropatia immunoproliferativa dei Basenji | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 1068 | Obesità | NUTRIZIONE | - Nutritional Assessment Guidelines — pag. 8, 11, 6 — termini: obesità |
| 1260 | Rabbia | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 3, 6, 7, 8, 9 — termini: rabbia |

---
Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni.
