# Database Veterinario Blackwell's - Guida Completa

> Documento canonico aggiornato: `DOCUMENTAZIONE_COMPLETA.md`
>
> Questo README resta utile come panoramica storica del progetto, ma alcune sezioni riflettono versioni intermedie della pipeline. Per file attivi, dataset corrente, comandi di test e stato reale del repo, usa prima `DOCUMENTAZIONE_COMPLETA.md`.
>
> **Stato attuale (2026-06):** dataset attivo `...repair_full_linee_guida_web.json` con **1733 voci** e **33 fonti** a catalogo (i numeri storici "939" qui sotto sono d'archivio). Validazione invarianti con `validate.py`, build derivati con `build.py`. Novita app: flusso "Chiudi caso" + statistiche accuratezza, UI piu pulita. I conteggi storici sotto NON sono aggiornati: sono mantenuti come traccia.

## Panoramica

Sistema completo per gestire, strutturare, localizzare e ricercare il database veterinario "Blackwell's Five-Minute Veterinary Consult: Canine and Feline, 7th Edition".

---

## Contenuti del Progetto

### Script Principali

| Script | Funzione |
|--------|----------|
| **split_json_by_tokens.py** | Divide il JSON in chunk di ~200k token per LLM |
| **extract_structured_data.py** | Estrae dati strutturati e crea database JSON |
| **localizza_italiano.py** | Localizza etichette sezioni in italiano |
| **traduzione_contenuto.py** | Traduce contenuto medico in italiano |
| **aggiorna_db_con_fonti.py** | Aggiunge riferimenti/citazioni a fonti esterne (senza sovrascrivere i testi) |
| **riscrivi_db_con_aggiornamenti.py** | Aggiunge testo (sintesi) nelle voci basato sulle fonti collegate |
| **confronta_fonti.py** | Confronta fonti esterne vs baseline e genera report |
| **cerca_veterinario.py** | Ricerca avanzata nel database italiano |
| **search_veterinary.py** | Ricerca nel database inglese |
| **esporta_dati.py** | Esporta database in CSV, HTML, Markdown, Excel |

### Database Generati

| File | Descrizione | Dimensione |
|------|-------------|------------|
| `veterinary_database.json` | Database strutturato (inglese) | 11.11 MB |
| `veterinary_database_italiano.json` | Sezioni tradotte in italiano | 11.16 MB |
| `veterinary_database_test.json` | Test traduzione offline | 15.69 MB |
| `veterinary_database_tradotto.json` | Database completamente tradotto* | - |
| `veterinary_database_tradotto_con_fonti.json` | Tradotto + riferimenti a fonti esterne (sezione `FONTI_ESTERNE`) | - |
| `veterinary_database_tradotto_aggiornato.json` | Tradotto + testo sintetico da fonti esterne (sezione `AGGIORNAMENTI_UE`) | - |
| `veterinary_database_tradotto_aggiornato_pulito.json` | Come sopra, ma ripulito da front‑matter/appendici/indice e titoli corrotti (consigliato per la UI) | - |
| `veterinary_database_tradotto_aggiornato_pulito_rimappato.json` | Come sopra, ma con titoli rimappati dal PDF (riduce mismatch titolo↔contenuto) | - |
| Chunk 001-014 | File divisi per token | ~700 KB ciascuno |

*Da generare con traduzione online

### Report

- `REPORT_CONFRONTO_FONTI.md` — confronto (a campione) fonti esterne vs baseline
- `REPORT_MAPPING_FONTI.md` — mapping fonti → voci + conteggi
- `REPORT_TESTO_AGGIORNATO.md` — report generazione sezione `AGGIORNAMENTI_UE`
- `REPORT_PULIZIA_DB.md` — report pulizia (front‑matter/appendici/indice rimossi)
- `REPORT_RIMAPPATURA_TITOLI.md` — report rimappatura titoli (DB ↔ PDF)

### Bibliografia consigliata

- `BIBLIOGRAFIA_LINEE_GUIDA.md` - shortlist di linee guida e bibliografia esterna da integrare per triage, diagnostica ed esami discriminanti
- `MOBILE_APP_SETUP.md` - stato della base iOS/Android, bundle Capacitor e passi successivi

### File di Esportazione

| File | Descrizione |
|------|-------------|
| `veterinary_export.csv` | Formato CSV tabulare |
| `veterinary_export.html` | Pagina HTML con tabella |
| `veterinary_export.md` | Documentazione Markdown |
| `veterinary_export.xlsx` | Foglio Excel formattato* |

*Richiede: `pip install openpyxl`

---

## Quick Start

### 1. Ricerca nel Database

```bash
# Ricerca per nome malattia
python cerca_veterinario.py diabete

# Ricerca in sezione specifica
python cerca_veterinario.py -s DIAGNOSI renale

# Ricerca nel testo completo
python cerca_veterinario.py -f "vomito cronico"

# Mostra tutte le sezioni disponibili
python cerca_veterinario.py --sezioni
```

### 2. Esportare Dati

```bash
# Esporta in CSV, HTML, Markdown
python esporta_dati.py --csv --html --markdown

# Esporta tutto (incluso Excel se disponibile)
python esporta_dati.py --tutto
```

### 3. Tradurre il Contenuto Medico

```bash
# Installare dipendenze
pip install deep-translator

# Tradurre online
python traduzione_contenuto.py online

# Test offline
python traduzione_contenuto.py offline

# Visualizzare guida
python traduzione_contenuto.py --guida

# Analizzare contenuto
python traduzione_contenuto.py --analizza
```

### 4. Dividere in Chunk per LLM

```bash
# Divide il file JSON in chunk di 200k token
python split_json_by_tokens.py Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json
```

### 5. Aggiornamenti UE (con o senza sezione dedicata)

```bash
# Modalita classica: crea sezione AGGIORNAMENTI_UE
python riscrivi_db_con_aggiornamenti.py \
  --input veterinary_database_tradotto_con_fonti.json \
  --output veterinary_database_tradotto_aggiornato.json

# Modalita inline-only: integra nelle sezioni target (es. PREVENZIONE/DIETA/PROCEDURE_DIAGNOSTICHE)
# senza creare AGGIORNAMENTI_UE
python riscrivi_db_con_aggiornamenti.py \
  --input veterinary_database_tradotto_con_fonti.json \
  --output veterinary_database_tradotto_aggiornato_inline.json \
  --inline-only
```

---

## Sito locale (ricerca via browser)

Per avviare la UI locale:

```powershell
.\start_web.ps1
```

Poi apri:

- `http://localhost:8000/web/`

Caratteristiche principali della UI aggiornata:

- Ricerca su titolo, testo completo, sezione specifica.
- Modalita `Solo aggiornamenti` compatibile con:
  - sezione classica `AGGIORNAMENTI_UE`
  - integrazione inline (`[AGGIORNAMENTI_UE_INLINE]`)
- Modalita interattiva (beta): selezione specie/eta/sesso + sintomo iniziale, domande successive su sintomi correlati, punteggio di confidenza per candidato, prior clinico euristico da incidenza/prevalenza e suggerimento esami per ridurre i candidati. Candidati limitati alle sole malattie (esclusi farmaci, procedure, lab_test e capitoli d'urgenza `[EM]`). Aggiornamento motore 2026-06-28: benchmark top-1 55.0% -> 68.3%, top-3 77.5% -> 95.0% (vedi `DOCUMENTAZIONE_COMPLETA.md`).
- Riepilogo risultati live (`resultsSummary`) e reset rapido filtri.
- Scorciatoie tastiera: `/` oppure `Ctrl+K` per focus sulla ricerca.
- Dataset UI fisso: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json`

## Verifica operativa rapida

```powershell
# sintassi script
Get-ChildItem -Filter *.py | ForEach-Object { python -m py_compile $_.FullName }

# smoke test mobile / Capacitor
npm run test:mobile:smoke

# verifica importazione sul dataset UI attuale
python verifica_importazione_db.py \
  --db veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json \
  --out REPORT_VERIFICA_IMPORTAZIONE_LINEE_GUIDA_WEB.md

# verifica fonti/aggiornamenti (nota: il dataset UI attuale usa FONTI_ESTERNE; AGGIORNAMENTI_UE puo essere assente)
python verifica_fonti_aggiornamenti.py \
  --updated veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json \
  --out REPORT_VERIFICA_FONTI_AGGIORNAMENTI_LINEE_GUIDA_WEB.md
```

---

## Sezioni del Database

Il database contiene **51 sezioni** strutturate, organizzate come segue:

### Sezioni Informative
- **NOZIONI_BASE** - Introduzione e concetti base
- **PANORAMICA** - Vista d'insieme della condizione
- **DEFINIZIONE** - Definizione medica
- **FISIOPATOLOGIA** - Meccanismi patologici
- **GENETICA** - Fattori genetici

### Sezioni Diagnostiche
- **SEGNALAZIONE** - Specie, razza, età, sesso predisposti (443 voci)
- **SEGNI_CLINICI** - Sintomi e manifestazioni cliniche (442 voci)
- **DIAGNOSI_DIFFERENZIALE** - Diagnosi alternative (436 voci)
- **CAUSE** - Cause della condizione (434 voci)
- **FATTORI_RISCHIO** - Fattori di rischio (399 voci)
- **ESAMI_EMATOCHIMICI_URINE** - Esami di laboratorio (415 voci)
- **ALTRI_TEST_LABORATORIO** - Test diagnostici aggiuntivi (366 voci)
- **DIAGNOSTICA_IMMAGINI** - Radiologia e imaging (355 voci)
- **PROCEDURE_DIAGNOSTICHE** - Procedure diagnostiche (396 voci)
- **RISULTATI_PATOLOGICI** - Risultati patologici

### Sezioni Terapeutiche
- **TRATTAMENTO** - Piano di trattamento
- **ASSISTENZA_SANITARIA** - Assistenza medica
- **FARMACI_SCELTA** - Farmaci consigliati (408 voci)
- **FARMACI_ALTERNATIVI** - Farmaci alternativi
- **CONTROINDICAZIONI** - Controindicazioni
- **PRECAUZIONI** - Precauzioni
- **POSSIBILI_INTERAZIONI** - Interazioni farmacologiche
- **CONSIDERAZIONI_CHIRURGICHE** - Aspetti chirurgici

### Sezioni di Gestione
- **ASSISTENZA_INFERMIERISTICA** - Cure infermieristiche
- **DIETA** - Raccomandazioni dietetiche
- **ATTIVITA** - Limitazioni di attività
- **EDUCAZIONE_PROPRIETARIO** - Informazioni per il proprietario
- **FOLLOW_UP** - Follow-up consigliato
- **MONITORAGGIO_PAZIENTE** - Parametri di monitoraggio
- **PROGNOSI** - Prognosi della condizione
- **PREVENZIONE** - Misure preventive

### Altre Sezioni
- INCIDENZA/PREVALENZA
- SISTEMI_COINVOLTI
- ABBREVIAZIONI
- MISCELLANEA
- VEDERE_ANCHE
- ...e altre

---

## Statistiche Database

```
Totale voci:              939
Totale caratteri:         4,630,059
Totale sezioni:          9,528
Media caratteri/voce:    4,930
Totale sezioni uniche:   51
```

### Top 10 Sezioni per Numero di Voci

1. SEGNALAZIONE: 443 voci
2. SEGNI_CLINICI: 442 voci
3. DIAGNOSI_DIFFERENZIALE: 436 voci
4. CAUSE: 434 voci
5. ESAMI_EMATOCHIMICI_URINE: 415 voci
6. FARMACI_SCELTA: 408 voci
7. FATTORI_RISCHIO: 399 voci
8. PROCEDURE_DIAGNOSTICHE: 396 voci
9. ALTRI_TEST_LABORATORIO: 366 voci
10. DIAGNOSTICA_IMMAGINI: 355 voci

---

## Installazione Dipendenze

### Dipendenze Opzionali

Per traduzione online:
```bash
pip install deep-translator
```

Per esportazione Excel:
```bash
pip install openpyxl
```

Per tutte le funzionalità:
```bash
pip install deep-translator openpyxl
```

---

## Flusso di Lavoro Consigliato

### 1. Estrazione Iniziale (Una volta)
```bash
# Estrai il database strutturato
python extract_structured_data.py Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json

# Localizza in italiano
python localizza_italiano.py
```

### 2. Traduzione del Contenuto (Opzionale)
```bash
# Installa dipendenze
pip install deep-translator

# Traduci il contenuto medico
python traduzione_contenuto.py online
```

### 3. Esportazione dei Dati
```bash
# Esporta in vari formati
python esporta_dati.py --tutto
```

### 4. Ricerca e Interrogazione
```bash
# Cerca nel database italiano tradotto
python cerca_veterinario.py -s DIAGNOSI "infezione batterica"

# O usa il database inglese
python search_veterinary.py -s DIAGNOSIS "bacterial infection"
```

---

## Esempi di Utilizzo Avanzato

### Ricerca Combinata
```bash
# Trova diagnosi per cani con sintomi respiratori
python cerca_veterinario.py -s DIAGNOSI "cane" -f "respiratorio"
```

### Esportazione Personalizzata
```bash
# Esporta solo in CSV
python esporta_dati.py -i veterinary_database_tradotto.json --csv

# Esporta in Markdown (perfetto per documentazione)
python esporta_dati.py --markdown
```

### Analisi Contenuto
```bash
# Analizza le caratteristiche del database
python traduzione_contenuto.py --analizza

# Visualizza statistiche dettagliate
python esporta_dati.py --analizza
```

---

## Formato Dati

### Struttura JSON Database

```json
{
  "metadata": {
    "source": "Blackwell's Five-Minute Veterinary Consult...",
    "total_entries": 939,
    "version": "1.0-it"
  },
  "entries": [
    {
      "page_number": 123,
      "name": "Nome Condizione",
      "content_type": "disease",
      "sections": {
        "SEGNALAZIONE": "Testo sezione...",
        "SEGNI_CLINICI": "Testo sezione...",
        "DIAGNOSI": "Testo sezione..."
      }
    }
  ]
}
```

### Struttura CSV Esportato

```csv
Pagina,Nome,Tipo,Numero Sezioni,Sezioni,Lunghezza Testo
123,Nome Condizione,disease,5,SEGNALAZIONE; SEGNI_CLINICI; DIAGNOSI...,4930
```

---

## Troubleshooting

### Errore: File non trovato
```
Assicurati di essere nella cartella corretta e che il file esista
```

### Errore: Caratteri speciali in Windows
```
Gli script usano encoding UTF-8 automaticamente.
Se hai problemi, aggiungi all'inizio dello script:
import sys
sys.stdout.reconfigure(encoding='utf-8')
```

### Errore: Modulo non trovato
```
Installa le dipendenze:
pip install deep-translator openpyxl
```

### Traduzione molto lenta
```
La traduzione online richiede ~30-60 minuti per 939 voci.
Usa modalità offline per test rapidi:
python traduzione_contenuto.py offline
```

---

## Note Importanti

1. **Backup**: Il file originale non viene mai modificato. Tutti gli script creano nuovi file.

2. **Licenza**: Il contenuto medico mantiene i diritti del Blackwell's Consult originale.

3. **Accuratezza Medica**: Usa sempre il contenuto tradotto come riferimento secondario. L'originale inglese rimane la fonte primaria di verità.

4. **API Rate Limits**: La traduzione online ha limiti di velocità. Usa la modalità offline per test.

5. **Performance**: Il database completo è ~11 MB. I chunk da 200k token sono più gestibili per LLM.

---

## Supporto e Contributi

Per problemi o suggerimenti, consulta la documentazione interna o i commenti negli script.

---

## Licenza

Questo sistema di gestione database è fornito per uso personale/educativo.
Il contenuto medico originale rimane di proprietà dell'editore Blackwell's.

---

**Versione:** 1.0  
**Data:** Febbraio 2026  
**Lingua:** Italiano
