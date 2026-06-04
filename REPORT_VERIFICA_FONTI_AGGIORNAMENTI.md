# Verifica aggiornamenti da nuove fonti JSON

- Data: 2026-02-06T08:13:28Z
- Baseline: `veterinary_database_tradotto.json` (voci: **939**)
- Updated: `veterinary_database_tradotto_aggiornato_pulito_rimappato.json` (voci: **708**)

## Integrità / differenze strutturali

- Voci updated non presenti in baseline (per pagina): **0**
- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **0**

## Copertura aggiornamenti

- Voci con `FONTI_ESTERNE`: **110**
- Voci con `AGGIORNAMENTI_UE`: **99**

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
| ENDOSCOPIA/BIOPSIA | 43 | 15 | 34.9% |
| ODONTOIATRIA | 32 | 10 | 31.2% |
| VACCINAZIONI | 27 | 8 | 29.6% |
| NUTRIZIONE | 21 | 3 | 14.3% |

*Coerenza titolo: match di parole chiave nel titolo IT/EN (euristica semplice).

## Possibili mismatch (categoria presente ma titolo non 'coerente')

- Totale: **69** (euristica, non è un giudizio clinico)

| Pag. | Voce (titolo clamp) | Categorie |
|---:|---|---|
| 134 | Aggressione, protezione del cibo e delle risorse: cani (continua) | VACCINAZIONI |
| 148 | Alopecia—Gatti (continua) | ODONTOIATRIA |
| 150 | Alopecia—Cani (continua) | ENDOSCOPIA/BIOPSIA, ODONTOIATRIA |
| 210 | Asma, bronchite – Gatti (continua) | VACCINAZIONI |
| 298 | Malattia respiratoria infettiva del cane (continua) | VACCINAZIONI, ENDOSCOPIA/BIOPSIA |
| 328 | Cataratta (continua) | ODONTOIATRIA |
| 336 | Malattia di Chagas (tripanosomiasi americana) | VACCINAZIONI, NUTRIZIONE |
| 390 | Malattie renali congenite e dello sviluppo | ENDOSCOPIA/BIOPSIA, VACCINAZIONI, NUTRIZIONE |
| 410 | Epatopatia associata al rame | ENDOSCOPIA/BIOPSIA, NUTRIZIONE |
| 412 | Epatopatia associata al rame (continua) | NUTRIZIONE, VACCINAZIONI, ENDOSCOPIA/BIOPSIA, ODONTOIATRIA |
| 422 | Tosse (continua) | ENDOSCOPIA/BIOPSIA |
| 468 | Dermatosi vescicolopustolose (continua) | ODONTOIATRIA |
| 532 | Eosinofilia | ENDOSCOPIA/BIOPSIA |
| 536 | Epilessia genetica (idiopatica): cani | VACCINAZIONI |
| 550 | Stenosi esofagea (continua) | ENDOSCOPIA/BIOPSIA |
| 572 | Paura e aggressività nelle visite veterinarie: gatti | NUTRIZIONE, VACCINAZIONI, ODONTOIATRIA |
| 574 | Paura e aggressività nelle visite veterinarie: cani | NUTRIZIONE, VACCINAZIONI, ODONTOIATRIA |
| 580 | Osteite alveolare felina | ODONTOIATRIA |
| 582 | Infezione da Calicivirus felino (continua) | ODONTOIATRIA |
| 588 | Infezione da virus dell’immunodeficienza felina (FIV). | VACCINAZIONI |
| 590 | Diarrea infettiva felina | VACCINAZIONI |
| 592 | Peritonite Infettiva Felina (FIP) | VACCINAZIONI |
| 596 | Infezione da virus della leucemia felina (FeLV). | VACCINAZIONI |
| 614 | Fibrosarcoma, osso | ODONTOIATRIA |
| 628 | Dilatazione gastrica e sindrome del volvolo | ENDOSCOPIA/BIOPSIA |
| 640 | Reflusso gastroesofageo | ENDOSCOPIA/BIOPSIA |
| 662 | Alitosi (continua) | ODONTOIATRIA |
| 676 | Emangiosarcoma, osso | ODONTOIATRIA |
| 710 | Epatite canina infettiva (virale). | VACCINAZIONI |
| 740 | Sporcare la casa: gatti (continua) | NUTRIZIONE |
| 742 | Housesoiling—Gatti (continua) | ODONTOIATRIA |
| 744 | Housesuiling—Cani (continua) | ODONTOIATRIA |
| 810 | Ipoglicemia (continua) | ENDOSCOPIA/BIOPSIA |
| 846 | Incontinenza, Fecale (continua) | ENDOSCOPIA/BIOPSIA |
| 852 | Infertilità maschile-cani (continua) | ENDOSCOPIA/BIOPSIA |
| 854 | Malattia infiammatoria intestinale (continua) | ENDOSCOPIA/BIOPSIA |
| 884 | Problemi comportamentali del gattino (continua) | NUTRIZIONE, VACCINAZIONI |
| 886 | Socializzazione dei gattini e corsi per gattini (continua) | VACCINAZIONI |
| 904 | Leiomioma, Stomaco, Intestino Tenue e Crasso | ENDOSCOPIA/BIOPSIA |
| 912 | Leucemia Linfocitica Cronica | ENDOSCOPIA/BIOPSIA |

## Campione (voci aggiornate)

| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |
|---:|---|---|---|
| 296 | Diarrea infettiva canina (continua) | VACCINAZIONI, ENDOSCOPIA/BIOPSIA | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 34, 3, 36, 7, 39 — termini: cani… |
| 298 | Malattia respiratoria infettiva del cane (continua) | VACCINAZIONI, ENDOSCOPIA/BIOPSIA | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 34, 3, 36, 7, 39 — termini: cani… |
| 322 | Cardiomiopatia, Nutrizionale (continua) | NUTRIZIONE | - Nutritional Assessment Guidelines — pag. 1, 2, 3, 5, 6 — termini: nutrizionale |
| 382 | Colite e proctite | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 468 | Dermatosi vescicolopustolose (continua) | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 2, 3, 4, 5, 6… |
| 636 | Gastroenterite, sindrome da diarrea emorragica acuta | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 676 | Emangiosarcoma, osso | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 11, 15, 16, 1… |
| 744 | Housesuiling—Cani (continua) | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 2, 3, 4, 5, 6… |
| 940 | Linfoma cutaneo epiteliotropico | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 968 | Tumori melanocitici orali | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 1, 2, 4, 5, 1… |
| 1068 | Obesità | NUTRIZIONE | - Nutritional Assessment Guidelines — pag. 8, 11, 6 — termini: obesità |
| 1238 | Problemi comportamentali del cucciolo (continua) | NUTRIZIONE, VACCINAZIONI | - Nutritional Assessment Guidelines — pag. 2, 6, 8, 9, 11 — termini: problemi |

---
Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni.
