# Verifica aggiornamenti da nuove fonti JSON

- Data: 2026-02-06T09:36:16Z
- Baseline: `veterinary_database_tradotto.json` (voci: **939**)
- Updated: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline.json` (voci: **708**)

## Integrità / differenze strutturali

- Voci updated non presenti in baseline (per pagina): **0**
- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **23**
  - Esempi:
    - Pagina 290: Infezioni da coronavirus canino
    - Pagina 294: Cimurro canino (continua)
    - Pagina 300: Parvovirus canino (continua)
    - Pagina 382: Colite e proctite
    - Pagina 492: Dente/Denti scoloriti (continua)
    - Pagina 582: Infezione da Calicivirus felino (continua)
    - Pagina 584: Infezione da herpesvirus felino (continua)
    - Pagina 610: Diarrea dell'intestino crasso sensibile alle fibre
    - Pagina 624: Reazioni alimentari (gastrointestinali), avverse
    - Pagina 628: Dilatazione gastrica e sindrome del volvolo
    - Pagina 630: Disturbi della motilità gastrica
    - Pagina 632: Gastrite cronica

## Copertura aggiornamenti

- Voci con `FONTI_ESTERNE`: **41**
- Voci con `AGGIORNAMENTI_UE`: **0**

## Fonti caricate (sanity check)

| Fonte | Categoria | File | Pagine | Pagine con testo |
|---|---|---:|---:|---:|
| Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation… | endoscopia/biopsia | 1 | 17 | 17 |
| Blackwell's Five-Minute Veterinary Consult: Laboratory Tests and Diag… | laboratorio/diagnostica | 5 | 808 | 807 |
| Nutritional Assessment Guidelines | nutrizione | 1 | 12 | 12 |
| World Small Animal Veterinary Association Global Dental Guidelines | odontoiatria | 1 | 126 | 126 |
| GUIDELINES FOR THE VACCINATION OF DOGS AND CATS | vaccinazioni | 1 | 45 | 45 |

## Categorie in `AGGIORNAMENTI_UE` + pertinenza titoli (euristica)

- Nessuna categoria trovata (nessuna voce aggiornata?).

## Possibili mismatch (categoria presente ma titolo non 'coerente')

- Totale: **0** (euristica, non è un giudizio clinico)

## Campione (voci aggiornate)

| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |
|---:|---|---|---|

---
Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni.
