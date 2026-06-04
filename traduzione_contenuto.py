#!/usr/bin/env python3
"""
Script per tradurre il contenuto medico del database in italiano.
Supporta sia traduzione offline che online (tramite API).
"""

import json
import sys
import time
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

# Evita errori di encoding su Windows (cp1252) quando il testo contiene simboli speciali
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Prova a importare librerie per traduzione
try:
    from deep_translator import GoogleTranslator
    TRANSLATOR_AVAILABLE = True
    print("[INFO] GoogleTranslator disponibile")
except ImportError:
    TRANSLATOR_AVAILABLE = False
    print("[INFO] Installare: pip install deep-translator")

_GOOGLE_TRANSLATOR = None

def _get_google_translator():
    global _GOOGLE_TRANSLATOR
    if _GOOGLE_TRANSLATOR is None:
        _GOOGLE_TRANSLATOR = GoogleTranslator(source="en", target="it")
    return _GOOGLE_TRANSLATOR

def carica_database(db_file: str) -> Dict:
    """Carica il database."""
    with open(db_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def salva_database(data: Dict, output_file: str):
    """Salva il database."""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def traduttore_placeholder(testo: str) -> str:
    """
    Placeholder per traduzione offline.
    Ritorna il testo originale (usa questo per test).
    """
    # Dizionario minimo di traduzioni comuni nel contesto veterinario
    vocabolario = {
        "dog": "cane",
        "cat": "gatto",
        "clinical signs": "segni clinici",
        "diagnosis": "diagnosi",
        "treatment": "trattamento",
        "physical examination": "esame obiettivo",
        "laboratory": "laboratorio",
        "infection": "infezione",
        "bacterial": "batterico",
        "viral": "virale",
        "fungal": "fungino",
        "acute": "acuto",
        "chronic": "cronico",
        "prescription": "prescrizione",
        "medication": "farmaco",
        "therapy": "terapia",
        "clinical": "clinico",
        "patient": "paziente",
        "disease": "malattia",
        "condition": "condizione",
        "symptom": "sintomo",
    }
    
    # Applica sostituzioni semplici
    risultato = testo
    for eng, ita in vocabolario.items():
        risultato = risultato.replace(eng, f"[{ita}]")
    
    return risultato

def traduci_testo(testo: str, max_chars: int = 4500, retry: int = 3) -> str:
    """
    Traduce un testo dall'inglese all'italiano.
    """
    if not TRANSLATOR_AVAILABLE:
        return testo
    
    if not testo or len(testo.strip()) < 10:
        return testo
    
    translator = _get_google_translator()

    # Limita la lunghezza per API rate limits
    if len(testo) > max_chars:
        # Dividi in parti, preferendo tagli su newline/spazio per ridurre artefatti
        parti: List[str] = []
        start = 0
        while start < len(testo):
            end = min(start + max_chars, len(testo))
            if end < len(testo):
                cut = testo.rfind("\n", start, end)
                if cut == -1:
                    cut = testo.rfind(" ", start, end)
                if cut != -1 and cut > start + int(max_chars * 0.5):
                    end = cut
            parti.append(testo[start:end])
            start = end

        risultati: List[str] = []
        for i, parte in enumerate(parti):
            print(f"    Traducendo parte {i+1}/{len(parti)}...")
            tradotto = _translate_with_retry(translator, parte, retry=retry)
            risultati.append(tradotto)
            time.sleep(0.35)  # rate limiting “soft”

        return " ".join(risultati).strip()
    
    for tentativo in range(retry):
        try:
            tradotto = translator.translate(testo)
            return tradotto
        except Exception as e:
            if tentativo < retry - 1:
                print(f"    Tentativo {tentativo+1} fallito, riprovo...")
                time.sleep(1)
            else:
                print(f"    Errore traduzione: {e}")
                return testo

def _translate_with_retry(translator, text: str, retry: int = 3, base_sleep: float = 0.8) -> str:
    for tentativo in range(retry):
        try:
            return translator.translate(text)
        except Exception as e:
            if tentativo >= retry - 1:
                print(f"    Errore traduzione: {e}")
                return text
            sleep_s = base_sleep * (2 ** tentativo)
            print(f"    Tentativo {tentativo+1} fallito ({e}), riprovo tra {sleep_s:.1f}s...")
            time.sleep(sleep_s)
    return text

def _build_full_text_from_sections(sezioni: Dict[str, str]) -> str:
    parts: List[str] = []
    for nome_sezione, contenuto in sezioni.items():
        if contenuto is None:
            continue
        contenuto = str(contenuto).strip()
        if not contenuto:
            continue
        parts.append(f"[{nome_sezione}]\n{contenuto}")
    return "\n\n".join(parts).strip()

def _parse_full_text_to_sections(text: str, allowed_section_names: List[str]) -> Dict[str, str]:
    """
    Estrae sezioni da un testo formattato come:
      [SEZIONE]\ncontenuto...\n\n[ALTRA]\ncontenuto...

    Usa allowed_section_names come whitelist per evitare falsi positivi.
    """
    if not text:
        return {}

    allowed = {s.strip(): s.strip() for s in allowed_section_names if s and str(s).strip()}
    header_re = re.compile(r"^\[\s*(.+?)\s*\]\s*$")

    current = None
    out: Dict[str, List[str]] = {}

    for line in str(text).splitlines():
        m = header_re.match(line.strip())
        if m:
            name = m.group(1).strip()
            if name in allowed:
                current = allowed[name]
                out.setdefault(current, [])
                continue
        if current is None:
            continue
        out[current].append(line)

    return {k: "\n".join(v).strip() for k, v in out.items()}

def _translate_sections_packed(sezioni: Dict[str, str], max_chars: int = 4500, retry: int = 3) -> Dict[str, str]:
    """
    Traduce le sezioni riducendo drasticamente il numero di chiamate API:
    impacchetta più sezioni in blocchi delimitati da marker non traducibili.
    """
    if not sezioni:
        return {}

    translator = _get_google_translator()
    keys = list(sezioni.keys())
    blocks: List[str] = []
    big_sections: Dict[int, str] = {}

    for idx, k in enumerate(keys):
        contenuto = sezioni.get(k, "")
        if contenuto is None:
            contenuto = ""
        contenuto = str(contenuto)
        marker_start = f"@@@S{idx:03d}@@@"
        marker_end = f"@@@E{idx:03d}@@@"
        block = f"{marker_start}\n{contenuto}\n{marker_end}\n"
        if len(block) > max_chars:
            big_sections[idx] = contenuto
        else:
            blocks.append(block)

    # Raggruppa i blocchi in segmenti <= max_chars
    segments: List[str] = []
    current = ""
    for block in blocks:
        if not current:
            current = block
            continue
        if len(current) + len(block) + 1 > max_chars:
            segments.append(current)
            current = block
        else:
            current += "\n" + block
    if current:
        segments.append(current)

    translated_blob_parts: List[str] = []
    for i, seg in enumerate(segments):
        print(f"    Traducendo blocco {i+1}/{len(segments)}...")
        translated = _translate_with_retry(translator, seg, retry=retry)
        translated_blob_parts.append(translated)
        time.sleep(0.35)

    translated_blob = "\n".join(translated_blob_parts)

    # Estrae contenuti tradotti dai marker
    out_by_idx: Dict[int, str] = {}
    pattern = re.compile(r"@@@S\\s*(\\d{3})\\s*@@@\\s*(.*?)\\s*@@@E\\s*\\1\\s*@@@", re.DOTALL)
    for m in pattern.finditer(translated_blob):
        out_by_idx[int(m.group(1))] = m.group(2).strip()

    # Traduce separatamente eventuali sezioni troppo grandi
    for idx, contenuto in big_sections.items():
        print(f"    Traducendo sezione grande {idx+1}/{len(keys)}...")
        out_by_idx[idx] = traduci_testo(contenuto, max_chars=max_chars, retry=retry).strip()

    out: Dict[str, str] = {}
    missing = 0
    for idx, k in enumerate(keys):
        if idx in out_by_idx and out_by_idx[idx]:
            out[k] = out_by_idx[idx]
        else:
            missing += 1
            out[k] = str(sezioni.get(k, ""))

    if missing:
        print(f"    [WARN] {missing} sezioni non parsate dai marker: lasciate originali")

    return out

def traduci_database(
    input_file: str,
    output_file: str,
    modalita: str = "offline",
    strategy: str = "packed",
    resume: bool = False,
    checkpoint_every: int = 10,
    max_chars: int = 4500,
    retry: int = 3,
    limit: Optional[int] = None,
):
    """
    Traduce il database in italiano.
    
    modalita: "offline" (placeholder) o "online" (GoogleTranslator)
    """
    print(f"Caricamento database: {input_file}")
    database = carica_database(input_file)
    
    # Supporta sia formato italiano (voci) sia formato inglese (entries)
    if 'voci' in database:
        voci = database.get('voci', [])
        formato = "it"
    else:
        voci = database.get('entries', [])
        formato = "en"
    print(f"Voci da tradurre: {len(voci)}")
    
    # Modalita traduzione
    if modalita == "online" and not TRANSLATOR_AVAILABLE:
        raise RuntimeError("GoogleTranslator non disponibile. Installa: pip install deep-translator")
    
    print(f"\nModalita traduzione: {modalita}")
    print(f"Strategia: {strategy}")
    print("="*60)
    
    # Resume (riprende da output parziale)
    start_index = 0
    if resume and Path(output_file).exists():
        try:
            db_tradotto = carica_database(output_file)
            existing = db_tradotto.get('voci', db_tradotto.get('entries', []))
            start_index = len(existing)
            print(f"[RESUME] Riprendo da {output_file} (gia' tradotte {start_index} voci)")
        except Exception as e:
            print(f"[RESUME] Impossibile leggere output esistente ({e}), ricomincio da zero")
            start_index = 0
            db_tradotto = database.copy()
    else:
        db_tradotto = database.copy()

    # Inizializza struttura output
    if formato == "it":
        db_tradotto['voci'] = db_tradotto.get('voci', [])[:start_index]
    else:
        db_tradotto['entries'] = db_tradotto.get('entries', [])[:start_index]

    # Aggiorna metadata
    meta = dict(db_tradotto.get('metadata', {}) or {})
    meta['data_traduzione'] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta['traduzione_modalita'] = modalita
    meta['traduzione_servizio'] = "GoogleTranslator" if modalita == "online" else "offline"
    if 'versione' in meta and isinstance(meta['versione'], str) and 'tradotto' not in meta['versione']:
        meta['versione'] = meta['versione'] + "-tradotto"
    db_tradotto['metadata'] = meta
    
    total = len(voci) if limit is None else min(limit, len(voci))
    for idx in range(start_index, total):
        voce = voci[idx]
        if (idx + 1) % 25 == 0 or idx == start_index:
            print(f"  [{idx+1}/{total}] ...")
        
        if formato == "it":
            sezioni_in = voce.get('sezioni', {}) or {}
            testo_originale = voce.get('testo_completo')
        else:
            sezioni_in = voce.get('sections', {}) or {}
            testo_originale = voce.get('full_text')
        
        if modalita == "online":
            if strategy == "by-entry":
                # 1) costruisci un testo unico con intestazioni non traducibili (già in italiano)
                full_text = _build_full_text_from_sections(sezioni_in)
                # 2) traduci il testo unico (riduce chiamate e mantiene delimitatori)
                full_text_tradotto = traduci_testo(full_text, max_chars=max_chars, retry=retry).strip()
                # 3) riparsa le sezioni dal testo tradotto usando le stesse intestazioni
                sezioni_tradotte = _parse_full_text_to_sections(full_text_tradotto, list(sezioni_in.keys()))

                # fallback: se non riesce a riparsare, non perdere dati
                if not sezioni_tradotte and sezioni_in:
                    print("    [WARN] parsing sezioni fallito: mantengo sezioni originali")
                    sezioni_tradotte = {k: str(v or "") for k, v in sezioni_in.items()}
            elif strategy == "packed":
                sezioni_tradotte = _translate_sections_packed(sezioni_in, max_chars=max_chars, retry=retry)
            elif strategy == "per-section":
                sezioni_tradotte = {}
                for nome_sezione, contenuto in sezioni_in.items():
                    sezioni_tradotte[nome_sezione] = traduci_testo(str(contenuto or ""), max_chars=max_chars, retry=retry).strip()
            else:
                raise ValueError("strategy deve essere 'by-entry', 'packed' o 'per-section'")
        else:
            sezioni_tradotte = {k: str(v or "") for k, v in sezioni_in.items()}

        testo_tradotto = _build_full_text_from_sections(sezioni_tradotte)

        if formato == "it":
            voce_tradotta = {
                'numero_pagina': voce.get('numero_pagina'),
                'nome': voce.get('nome'),
                'tipo_contenuto': voce.get('tipo_contenuto'),
                'testo_completo_originale': testo_originale,
                'testo_completo': testo_tradotto if testo_tradotto else (testo_originale or ""),
                'sezioni': sezioni_tradotte,
            }
            db_tradotto['voci'].append(voce_tradotta)
        else:
            entry_tradotta = dict(voce)
            entry_tradotta['full_text_original'] = testo_originale
            entry_tradotta['full_text'] = testo_tradotto if testo_tradotto else (testo_originale or "")
            entry_tradotta['sections'] = sezioni_tradotte
            db_tradotto['entries'].append(entry_tradotta)

        # Checkpoint
        if checkpoint_every and (idx + 1) % checkpoint_every == 0:
            salva_database(db_tradotto, output_file)
            print(f"  [checkpoint] salvato: {output_file}")
    
    # Salva
    print(f"\nSalvataggio database tradotto: {output_file}")
    salva_database(db_tradotto, output_file)
    
    print(f"\n[OK] Traduzione completata!")
    print(f"File: {output_file}")
    print(f"Dimensione: {Path(output_file).stat().st_size / (1024*1024):.2f} MB")
    
    return db_tradotto

def analizza_caratteristiche_contenuto(db_file: str):
    """Analizza le caratteristiche del contenuto."""
    print(f"\nANALISI CONTENUTO")
    print("="*60)
    
    database = carica_database(db_file)
    voci = database.get('voci', [])
    
    total_chars = 0
    total_sezioni = 0
    sezioni_count = {}
    
    for voce in voci:
        testo = voce.get('testo_completo', '')
        total_chars += len(testo)
        
        for sezione in voce.get('sezioni', {}).keys():
            total_sezioni += 1
            sezioni_count[sezione] = sezioni_count.get(sezione, 0) + 1
    
    print(f"Totale voci: {len(voci)}")
    print(f"Totale caratteri: {total_chars:,}")
    print(f"Totale sezioni: {total_sezioni:,}")
    print(f"Media caratteri per voce: {total_chars//len(voci):,.0f}")
    print(f"\nTop 10 sezioni per numero di voci:")
    for sezione, count in sorted(sezioni_count.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  - {sezione}: {count}")

def crea_guida_traduzione(output_file: str = "GUIDA_TRADUZIONE.md"):
    """Crea una guida per la traduzione."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("""# Guida alla Traduzione del Database Veterinario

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

""")
    print(f"Guida creata: {output_file}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Traduce il contenuto medico del database veterinario',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  python traduzione_contenuto.py offline
  python traduzione_contenuto.py online
  python traduzione_contenuto.py --analizza
  python traduzione_contenuto.py --guida
        """
    )
    
    parser.add_argument('modalita', nargs='?', choices=['offline', 'online'], 
                       default='offline', help='Modalita traduzione')
    parser.add_argument('-i', '--input', default='veterinary_database_italiano.json',
                       help='File input')
    parser.add_argument('-o', '--output', default='veterinary_database_tradotto.json',
                       help='File output')
    parser.add_argument('--strategy', choices=['by-entry', 'packed', 'per-section'], default='by-entry',
                       help='Strategia traduzione (by-entry consigliata; packed = piu veloce ma fragile)')
    parser.add_argument('--resume', action='store_true',
                       help='Riprende da un output parziale se esiste')
    parser.add_argument('--checkpoint-every', type=int, default=10,
                       help='Salva ogni N voci (0 = disabilita)')
    parser.add_argument('--max-chars', type=int, default=4500,
                       help='Dimensione massima chunk per chiamata')
    parser.add_argument('--retry', type=int, default=3,
                       help='Tentativi per chunk')
    parser.add_argument('--limit', type=int, default=None,
                       help='Traduce solo le prime N voci (per test)')
    parser.add_argument('--analizza', action='store_true',
                       help='Analizza il contenuto')
    parser.add_argument('--guida', action='store_true',
                       help='Crea guida traduzione')
    
    args = parser.parse_args()
    
    # Crea guida
    if args.guida:
        crea_guida_traduzione()
        return
    
    # Analizza
    if args.analizza:
        analizza_caratteristiche_contenuto(args.input)
        return
    
    # Traduce
    try:
        traduttore = traduci_database(
            args.input,
            args.output,
            args.modalita,
            strategy=args.strategy,
            resume=args.resume,
            checkpoint_every=args.checkpoint_every,
            max_chars=args.max_chars,
            retry=args.retry,
            limit=args.limit,
        )
        
        if args.modalita == "online":
            print("\nProssimi step:")
            print("  1. Verifica le traduzioni nel file di output")
            print("  2. Usa cerca_veterinario.py per cercare nel database tradotto")
        
    except Exception as e:
        print(f"Errore: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    # Se lo script è eseguito come modulo
    if len(sys.argv) > 1:
        main()
    else:
        print("Utilizzo: python traduzione_contenuto.py [offline|online]")
        print("           python traduzione_contenuto.py --guida")
        print("           python traduzione_contenuto.py --analizza")
