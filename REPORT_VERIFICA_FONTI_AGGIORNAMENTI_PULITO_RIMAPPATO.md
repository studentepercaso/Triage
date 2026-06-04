# Verifica aggiornamenti da nuove fonti JSON

- Data: 2026-02-05T18:43:54Z
- Baseline: `veterinary_database_tradotto_pulito_rimappato.json` (voci: **708**)
- Updated: `veterinary_database_tradotto_pulito_rimappato_aggiornato.json` (voci: **708**)

## Integrità / differenze strutturali

- Voci updated non presenti in baseline (per pagina): **0**
- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **0**

## Copertura aggiornamenti

- Voci con `FONTI_ESTERNE`: **122**
- Voci con `AGGIORNAMENTI_UE`: **104**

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
| ENDOSCOPIA/BIOPSIA | 49 | 17 | 34.7% |
| VACCINAZIONI | 35 | 10 | 28.6% |
| ODONTOIATRIA | 31 | 13 | 41.9% |
| NUTRIZIONE | 26 | 4 | 15.4% |

*Coerenza titolo: match di parole chiave nel titolo IT/EN (euristica semplice).

## Possibili mismatch (categoria presente ma titolo non 'coerente')

- Totale: **73** (euristica, non è un giudizio clinico)

| Pag. | Voce (titolo clamp) | Categorie |
|---:|---|---|
| 104 | RISULTATI PATOLOGICI Dipende dall'eziologia sottostante. | ENDOSCOPIA/BIOPSIA, ODONTOIATRIA |
| 124 | Aggressione: tra cani in casa | NUTRIZIONE |
| 134 | Aggressione, protezione del cibo e delle risorse: cani (continua) | VACCINAZIONI, NUTRIZIONE |
| 152 | Alopecia non infiammatoria: cani (continua) | ENDOSCOPIA/BIOPSIA |
| 210 | Asma, bronchite – Gatti (continua) | VACCINAZIONI |
| 228 | Blocco atrioventricolare completo (terzo grado) | VACCINAZIONI |
| 268 | Reazioni trasfusionali di sangue | VACCINAZIONI |
| 280 | Bronchiectasie | VACCINAZIONI |
| 296 | Diarrea infettiva canina (continua) | VACCINAZIONI |
| 298 | Malattia respiratoria infettiva del cane (continua) | VACCINAZIONI |
| 336 | Malattia di Chagas (tripanosomiasi americana) | VACCINAZIONI, ODONTOIATRIA, NUTRIZIONE |
| 390 | Malattie renali congenite e dello sviluppo | VACCINAZIONI, ENDOSCOPIA/BIOPSIA, NUTRIZIONE |
| 410 | Epatopatia associata al rame | ENDOSCOPIA/BIOPSIA, NUTRIZIONE, VACCINAZIONI |
| 412 | Epatopatia associata al rame (continua) | NUTRIZIONE, VACCINAZIONI, ENDOSCOPIA/BIOPSIA, ODONTOIATRIA |
| 424 | Malattia Del Legamento Crociato, Craniale | ODONTOIATRIA |
| 522 | Lesioni al cavo elettrico | ODONTOIATRIA |
| 528 | Endocardite Infettiva (continua) | VACCINAZIONI |
| 532 | Eosinofilia | ENDOSCOPIA/BIOPSIA |
| 534 | Complesso del granuloma eosinofilo (continua) | ENDOSCOPIA/BIOPSIA |
| 536 | Epilessia genetica (idiopatica): cani | VACCINAZIONI |
| 572 | Paura e aggressività nelle visite veterinarie: gatti | NUTRIZIONE, VACCINAZIONI, ODONTOIATRIA, ENDOSCOPIA/BIOPSIA |
| 574 | Paura e aggressività nelle visite veterinarie: cani | NUTRIZIONE, VACCINAZIONI, ODONTOIATRIA, ENDOSCOPIA/BIOPSIA |
| 580 | Osteite alveolare felina | ODONTOIATRIA |
| 588 | Infezione da virus dell’immunodeficienza felina (FIV). | VACCINAZIONI |
| 590 | Diarrea infettiva felina | VACCINAZIONI |
| 592 | Peritonite Infettiva Felina (FIP) | VACCINAZIONI |
| 596 | Infezione da virus della leucemia felina (FeLV). | VACCINAZIONI |
| 614 | Fibrosarcoma, osso | ODONTOIATRIA |
| 622 | Reazioni alimentari, dermatologiche | NUTRIZIONE, ENDOSCOPIA/BIOPSIA, VACCINAZIONI |
| 628 | Dilatazione gastrica e sindrome del volvolo | ENDOSCOPIA/BIOPSIA |
| 630 | Disturbi della motilità gastrica | ENDOSCOPIA/BIOPSIA |
| 632 | Gastrite cronica | ENDOSCOPIA/BIOPSIA |
| 640 | Reflusso gastroesofageo | ENDOSCOPIA/BIOPSIA |
| 666 | Inclinazione della testa in linea (continua) | ODONTOIATRIA |
| 674 | Helicobacter spp. (continua) | ENDOSCOPIA/BIOPSIA |
| 676 | Emangiosarcoma, osso | ODONTOIATRIA |
| 710 | Epatite canina infettiva (virale). | VACCINAZIONI |
| 740 | Sporcare la casa: gatti (continua) | NUTRIZIONE |
| 842 | Disturbi da immunodeficienza primaria | VACCINAZIONI |
| 854 | Malattia infiammatoria intestinale (continua) | ENDOSCOPIA/BIOPSIA |

## Campione (voci aggiornate)

| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |
|---:|---|---|---|
| 268 | Reazioni trasfusionali di sangue | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 34, 3, 37, 6, 42 — termini: reaz… |
| 280 | Bronchiectasie | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 4, 11, 43, 17, 19 — termini: bro… |
| 294 | Cimurro canino (continua) | VACCINAZIONI, ODONTOIATRIA, ENDOSCOPIA/BIOPSIA | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 3, 36, 7, 17, 23 — termini: cani… |
| 300 | Parvovirus canino (continua) | VACCINAZIONI, ENDOSCOPIA/BIOPSIA, ODONTOIATRIA | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 34, 3, 7, 43, 44 — termini: parv… |
| 412 | Epatopatia associata al rame (continua) | NUTRIZIONE, VACCINAZIONI, ENDOSCOPIA/BIOPSIA, ODONTOIATRIA | - Nutritional Assessment Guidelines — pag. 1, 7 — termini: association |
| 614 | Fibrosarcoma, osso | ODONTOIATRIA | - World Small Animal Veterinary Association Global Dental Guidelines — pag. 11, 15, 16, 1… |
| 632 | Gastrite cronica | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 642 | Ostruzione gastrointestinale (continua) | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 910 | Leptospirosi | VACCINAZIONI | - GUIDELINES FOR THE VACCINATION OF DOGS AND CATS — pag. 35, 4, 36, 37, 39 — termini: lep… |
| 938 | Linfoma: cani | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 978 | Meningoencefalomielite eosinofila | ENDOSCOPIA/BIOPSIA | - Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestin… |
| 1068 | Obesità | NUTRIZIONE | - Nutritional Assessment Guidelines — pag. 8, 11, 6 — termini: obesità |

---
Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni.
