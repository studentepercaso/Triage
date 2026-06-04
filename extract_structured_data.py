#!/usr/bin/env python3
"""
Script per estrarre dati strutturati dal Blackwell's Veterinary Consult
e creare un database ricercabile con tutte le sezioni separate.
"""

import json
import sys
import re
from pathlib import Path
from typing import Dict, List, Optional, Any

# Lista delle sezioni tipiche nel formato Blackwell's
SECTIONS = [
    "BASICS",
    "OVERVIEW", 
    "DEFINITION",
    "PATHOPHYSIOLOGY",
    "SYSTEMS AFFECTED",
    "INCIDENCE/PREVALENCE",
    "SIGNALMENT",
    "SIGNS",
    "CAUSES",
    "RISK FACTORS",
    "GENETICS",
    "DIAGNOSIS",
    "DIFFERENTIAL DIAGNOSIS",
    "CBC/BIOCHEMISTRY/URINALYSIS",
    "OTHER LABORATORY TESTS",
    "IMAGING",
    "DIAGNOSTIC PROCEDURES",
    "PATHOLOGIC FINDINGS",
    "TREATMENT",
    "APPROPRIATE HEALTH CARE",
    "NURSING CARE",
    "ACTIVITY",
    "DIET",
    "CLIENT EDUCATION",
    "SURGICAL CONSIDERATIONS",
    "MEDICATIONS",
    "DRUG(S) OF CHOICE",
    "CONTRAINDICATIONS",
    "PRECAUTIONS",
    "POSSIBLE INTERACTIONS",
    "ALTERNATIVE DRUG(S)",
    "FOLLOW-UP",
    "PATIENT MONITORING",
    "PREVENTION/AVOIDANCE",
    "PROGNOSIS",
    "MISCELLANEOUS",
    "SEE ALSO",
    "ABBREVIATIONS"
]

def clean_text(text: str) -> str:
    """Pulisce il testo rimuovendo spazi multipli e newline superflui."""
    if not text:
        return ""
    # Rimuovi spazi multipli
    text = re.sub(r'\s+', ' ', text)
    # Rimuovi newline multipli
    text = re.sub(r'\n+', '\n', text)
    return text.strip()

def extract_sections(text: str) -> Dict[str, str]:
    """
    Estrae le sezioni dal testo in base alle intestazioni in MAIUSCOLO.
    Ritorna un dizionario con chiave = sezione, valore = contenuto.
    """
    sections_data = {}
    
    if not text:
        return sections_data
    
    # Crea pattern per trovare tutte le sezioni
    # Cerchiamo parole in maiuscolo che sono sezioni note
    section_pattern = r'\b(' + '|'.join(re.escape(s) for s in SECTIONS) + r')\b'
    
    # Trova tutte le occorrenze di sezioni
    matches = list(re.finditer(section_pattern, text))
    
    if not matches:
        # Se non troviamo sezioni strutturate, tutto il testo va in "content"
        return {"full_text": clean_text(text)}
    
    # Estrai il contenuto tra le sezioni
    for i, match in enumerate(matches):
        section_name = match.group(1)
        start_pos = match.end()
        
        if i + 1 < len(matches):
            end_pos = matches[i + 1].start()
        else:
            end_pos = len(text)
        
        content = text[start_pos:end_pos].strip()
        content = clean_text(content)
        
        if content:
            sections_data[section_name] = content
    
    return sections_data

def parse_page(page: Dict) -> Dict[str, Any]:
    """
    Parsa una singola pagina del documento e estrae le informazioni strutturate.
    """
    page_num = page.get('pageNumber', 0)
    full_text = page.get('text', '')
    
    if not full_text:
        return None
    
    # Estrai il nome della condizione/argomento
    # Tipicamente il titolo appare dopo "Blackwell's Five-Minute Veterinary Consult"
    title_match = re.search(r'Blackwell.*?Consult\s+[A-Z]\s+(.*?)(?:\s+BASICS|\s+OVERVIEW|\s+DEFINITION|$)', full_text)
    name = ""
    if title_match:
        name = clean_text(title_match.group(1))
    else:
        # Prova a estrarre il titolo dalla prima riga significativa
        lines = [l.strip() for l in full_text.split('\n') if l.strip()]
        for line in lines[:5]:
            if len(line) > 3 and not line.startswith('Canine and Feline'):
                name = line
                break
    
    # Determina il tipo di contenuto
    content_type = "disease"  # default
    if "PROCEDURE" in full_text or "TYPE OF PROCEDURE" in full_text:
        content_type = "procedure"
    elif "TEST EXPLANATION" in full_text:
        content_type = "lab_test"
    elif "GLOSSARY" in full_text:
        content_type = "glossary"
    
    # Estrai sezioni strutturate
    sections = extract_sections(full_text)
    
    return {
        "page_number": page_num,
        "name": name,
        "content_type": content_type,
        "full_text": clean_text(full_text),
        "sections": sections
    }

def process_veterinary_data(input_file: str, output_file: str):
    """
    Processa il file JSON del Blackwell's e crea il database strutturato.
    """
    print(f"Leggendo file: {input_file}")
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    pages = data.get('pages', [])
    print(f"Totale pagine trovate: {len(pages)}")
    
    structured_entries = []
    
    for i, page in enumerate(pages):
        if i % 100 == 0:
            print(f"  Processate {i} pagine...")
        
        entry = parse_page(page)
        if entry and entry['name']:
            structured_entries.append(entry)
    
    print(f"\nTotale voci estratte con successo: {len(structured_entries)}")
    
    # Crea il database finale
    database = {
        "metadata": {
            "source": "Blackwell's Five-Minute Veterinary Consult: Canine and Feline, 7th Edition",
            "total_entries": len(structured_entries),
            "extraction_date": "2026-02-03",
            "version": "1.0"
        },
        "available_sections": SECTIONS,
        "entries": structured_entries
    }
    
    # Salva il database
    print(f"Salvando database in: {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(database, f, ensure_ascii=False, indent=2)
    
    print(f"\nDatabase creato con successo!")
    print(f"File: {output_file}")
    print(f"Dimensione: {Path(output_file).stat().st_size / (1024*1024):.2f} MB")
    
    # Statistiche sulle sezioni
    section_counts = {}
    for entry in structured_entries:
        for section in entry.get('sections', {}).keys():
            section_counts[section] = section_counts.get(section, 0) + 1
    
    print(f"\nTop 10 sezioni più comuni:")
    for section, count in sorted(section_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"  - {section}: {count} voci")
    
    return database

def create_search_index(database_file: str, index_file: str):
    """
    Crea un indice di ricerca ottimizzato dal database strutturato.
    """
    print(f"\nCreando indice di ricerca...")
    
    with open(database_file, 'r', encoding='utf-8') as f:
        database = json.load(f)
    
    entries = database['entries']
    
    # Crea indici per ricerca rapida
    name_index = {}  # nome -> entry_ids
    keyword_index = {}  # keyword -> entry_ids
    
    for entry in entries:
        entry_id = entry['page_number']
        name = entry['name'].lower()
        
        # Indice per nome
        words = name.replace('-', ' ').replace(',', ' ').split()
        for word in words:
            word = word.strip('()[]')
            if len(word) > 2:
                if word not in name_index:
                    name_index[word] = []
                name_index[word].append(entry_id)
        
        # Indice per sezioni
        full_text = entry.get('full_text', '').lower()
        keywords = [
            'dog', 'cat', 'puppy', 'kitten', 'infection', 'disease', 
            'treatment', 'diagnosis', 'symptom', 'cancer', 'tumor',
            'acute', 'chronic', 'bacterial', 'viral', 'fungal'
        ]
        for kw in keywords:
            if kw in full_text:
                if kw not in keyword_index:
                    keyword_index[kw] = []
                keyword_index[kw].append(entry_id)
    
    # Salva l'indice
    search_index = {
        "metadata": database['metadata'],
        "name_index": name_index,
        "keyword_index": keyword_index,
        "entries_count": len(entries)
    }
    
    with open(index_file, 'w', encoding='utf-8') as f:
        json.dump(search_index, f, ensure_ascii=False, indent=2)
    
    print(f"Indice creato: {index_file}")
    print(f"  - {len(name_index)} parole nel name_index")
    print(f"  - {len(keyword_index)} keywords nel keyword_index")
    
    return search_index

def main():
    if len(sys.argv) < 2:
        print("Uso: python extract_structured_data.py <file_blackwell.json> [output.json]")
        print("\nEsempio:")
        print("  python extract_structured_data.py Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "veterinary_database.json"
    index_file = "veterinary_search_index.json"
    
    # Verifica file input
    if not Path(input_file).exists():
        print(f"Errore: File '{input_file}' non trovato.")
        sys.exit(1)
    
    try:
        # Estrai dati strutturati
        database = process_veterinary_data(input_file, output_file)
        
        # Crea indice di ricerca
        create_search_index(output_file, index_file)
        
        print(f"\n{'='*60}")
        print("Estrazione completata con successo!")
        print(f"{'='*60}")
        print(f"\nFile creati:")
        print(f"  1. {output_file} - Database strutturato completo")
        print(f"  2. {index_file} - Indice di ricerca ottimizzato")
        print(f"\nEsempio di ricerca nel database:")
        print("  - python search_veterinary.py 'diabetes'")
        print("  - python search_veterinary.py --section BASICS 'renal'")
        
    except json.JSONDecodeError as e:
        print(f"Errore: File JSON non valido - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Errore inaspettato: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
