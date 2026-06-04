# Guida alla Traduzione del Database Veterinario

## Opzioni di Traduzione

### 1. Traduzione Online (GoogleTranslator)
Traduce automaticamente il contenuto medico usando l'API di Google Translate.

**Vantaggi:**
- Traduzione accurata e naturale
- Mantiene il significato medico

**Svantaggi:**
- Richiede connessione internet
- Rate limits API
- Tempo più lungo

**Installazione:**
```bash
pip install deep-translator
```

**Uso:**
```bash
python traduzione_contenuto.py online
```

### 2. Traduzione Offline (Placeholder)
Mantiene il testo originale con sostituzioni minimali.

**Vantaggi:**
- Veloce
- Non richiede dipendenze
- No rate limits

**Svantaggi:**
- Testo rimane in inglese
- Solo per test

**Uso:**
```bash
python traduzione_contenuto.py offline
```

## Processo Consigliato

1. **Test Offline:**
   ```bash
   python traduzione_contenuto.py offline
   ```
   Verifica che lo script funzioni correttamente.

2. **Traduzione Online:**
   ```bash
   python traduzione_contenuto.py online
   ```
   Traducira il database completo.

## Note Importanti

- Ogni voce contiene ~1000-5000 caratteri
- Il database ha ~939 voci
- Tempo stimato per traduzione online: 30-60 minuti
- I termini medici vengono preservati dove appropriato

## Alternativa: Traduzione Manuale/Semi-Automatica

Se desideri una traduzione più accurata per i termini medici:
1. Estrai un file CSV dal database
2. Usa uno strumento CAT (Computer-Assisted Translation)
3. Reimporta il contenuto tradotto

