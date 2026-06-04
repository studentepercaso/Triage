#!/usr/bin/env python3
"""
Script per dividere un file JSON in chunk di ~200.000 token.
Preserva la struttura del JSON (array di oggetti) dividendolo per pagine/elementi.
"""

import json
import sys
import os
from pathlib import Path

# Stima: 1 token ≈ 4 caratteri per modelli LLM (GPT, Claude, etc.)
# Per maggiore sicurezza, usiamo 3.5 caratteri/token
CHARS_PER_TOKEN = 3.5
MAX_TOKENS = 200_000
MAX_CHARS = int(MAX_TOKENS * CHARS_PER_TOKEN)  # ~700k caratteri per chunk

def count_tokens(text):
    """Stima il numero di token in un testo."""
    if not text:
        return 0
    return len(text) / CHARS_PER_TOKEN

def split_json_by_tokens(input_file, output_prefix=None, max_tokens=MAX_TOKENS):
    """
    Divide un file JSON in chunk basati sul numero di token.
    Supporta JSON con struttura: {"pages": [...]} o array diretto [...]
    """
    input_path = Path(input_file)
    if not input_path.exists():
        print(f"Errore: File '{input_file}' non trovato.")
        sys.exit(1)
    
    if output_prefix is None:
        output_prefix = input_path.stem + "_chunk"
    
    print(f"Lettura di: {input_file}")
    
    # Leggi il file JSON
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Determina la struttura del JSON
    list_key = None
    if isinstance(data, dict) and 'pages' in data:
        # Struttura: {"metadata": {...}, "pages": [...]}
        list_key = 'pages'
        items = data[list_key]
        has_metadata = True
        metadata = {k: v for k, v in data.items() if k != list_key}
        print(f"Struttura rilevata: oggetto con {len(items)} pagine")
    elif isinstance(data, dict) and 'voci' in data:
        # Struttura: {"metadata": {...}, "voci": [...]}
        list_key = 'voci'
        items = data[list_key]
        has_metadata = True
        metadata = {k: v for k, v in data.items() if k != list_key}
        print(f"Struttura rilevata: oggetto con {len(items)} voci")
    elif isinstance(data, dict) and 'entries' in data:
        # Struttura: {"metadata": {...}, "entries": [...]}
        list_key = 'entries'
        items = data[list_key]
        has_metadata = True
        metadata = {k: v for k, v in data.items() if k != list_key}
        print(f"Struttura rilevata: oggetto con {len(items)} entries")
    elif isinstance(data, list):
        # Struttura: array diretto
        items = data
        has_metadata = False
        metadata = None
        print(f"Struttura rilevata: array con {len(items)} elementi")
    else:
        print("Errore: Struttura JSON non supportata. Deve essere un array o un oggetto con campo 'pages', 'voci' o 'entries'")
        sys.exit(1)
    
    if not items:
        print("Errore: Nessun elemento trovato nel JSON")
        sys.exit(1)
    
    chunks = []
    current_chunk = []
    current_tokens = 0
    total_tokens = 0
    
    print(f"\nDivisione in chunk di ~{max_tokens:,} token...")
    print(f"(Stima: 1 token = {CHARS_PER_TOKEN} caratteri)")
    
    for i, item in enumerate(items):
        # Calcola i token per questo elemento
        item_json = json.dumps(item, ensure_ascii=False)
        item_tokens = count_tokens(item_json)
        total_tokens += item_tokens
        
        # Se l'elemento singolo supera il limite, lo mettiamo comunque in un chunk a se
        if item_tokens > max_tokens:
            print(f"  Avviso: Elemento {i+1} troppo grande ({item_tokens:,.0f} token), creo chunk separato")
            if current_chunk:
                chunks.append(current_chunk)
                current_chunk = []
                current_tokens = 0
            chunks.append([item])  # Chunk singolo per questo elemento
            continue
        
        # Se aggiungere questo elemento supera il limite, chiudi il chunk corrente
        if current_tokens + item_tokens > max_tokens and current_chunk:
            chunks.append(current_chunk)
            current_chunk = [item]
            current_tokens = item_tokens
        else:
            current_chunk.append(item)
            current_tokens += item_tokens
    
    # Aggiungi l'ultimo chunk se non vuoto
    if current_chunk:
        chunks.append(current_chunk)
    
    print(f"\nTotale token stimati: {total_tokens:,.0f}")
    print(f"Numero di chunk creati: {len(chunks)}")
    
    # Salva i chunk
    output_files = []
    for idx, chunk_items in enumerate(chunks, 1):
        if has_metadata:
            key = list_key if list_key else 'pages'
            chunk_data = {**metadata, key: chunk_items}
        else:
            chunk_data = chunk_items
        
        output_file = f"{output_prefix}_{idx:03d}.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(chunk_data, f, ensure_ascii=False, indent=2)
        
        # Calcola statistiche
        chunk_tokens = sum(count_tokens(json.dumps(item, ensure_ascii=False)) for item in chunk_items)
        output_files.append(output_file)
        print(f"  {output_file}: {len(chunk_items)} elementi, ~{chunk_tokens:,.0f} token")
    
    return output_files

def main():
    if len(sys.argv) < 2:
        print("Uso: python split_json_by_tokens.py <file.json> [prefisso_output] [max_token]")
        print("\nEsempi:")
        print("  python split_json_by_tokens.py libro.json")
        print("  python split_json_by_tokens.py libro.json mio_libro 150000")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_prefix = sys.argv[2] if len(sys.argv) > 2 else None
    max_tokens = int(sys.argv[3]) if len(sys.argv) > 3 else MAX_TOKENS
    
    try:
        files = split_json_by_tokens(input_file, output_prefix, max_tokens)
        print(f"\nCompletato! Creati {len(files)} file.")
    except json.JSONDecodeError as e:
        print(f"Errore: File JSON non valido - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Errore: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
