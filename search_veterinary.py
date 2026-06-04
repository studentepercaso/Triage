#!/usr/bin/env python3
"""
Script per ricercare nel database veterinario strutturato.
Permette ricerche per nome malattia, specie, sezione specifica o keyword.
"""

import json
import sys
import argparse
from pathlib import Path
from typing import List, Dict, Any, Optional

def load_database(db_file: str = "veterinary_database.json") -> Dict:
    """Carica il database veterinario."""
    if not Path(db_file).exists():
        print(f"Errore: Database '{db_file}' non trovato.")
        print("Esegui prima: python extract_structured_data.py")
        sys.exit(1)
    
    with open(db_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def search_by_name(database: Dict, query: str, exact: bool = False) -> List[Dict]:
    """Cerca voci per nome della condizione/malattia."""
    query = query.lower()
    results = []
    
    for entry in database['entries']:
        name = entry.get('name', '').lower()
        if exact:
            if query == name:
                results.append(entry)
        else:
            if query in name:
                results.append(entry)
    
    return results

def search_by_section(database: Dict, section_name: str, query: str) -> List[Dict]:
    """Cerca voci che contengono la query in una specifica sezione."""
    query = query.lower()
    results = []
    
    for entry in database['entries']:
        sections = entry.get('sections', {})
        if section_name in sections:
            content = sections[section_name].lower()
            if query in content:
                results.append(entry)
    
    return results

def search_by_species(database: Dict, species: str) -> List[Dict]:
    """Cerca voci relative a una specifica specie (dog, cat, canine, feline)."""
    species = species.lower()
    results = []
    
    # Mappa termini comuni
    species_map = {
        'dog': ['dog', 'canine', 'puppy', 'dogs'],
        'cat': ['cat', 'feline', 'kitten', 'cats'],
        'both': ['dog and cat', 'canine and feline', 'dogs and cats']
    }
    
    search_terms = species_map.get(species, [species])
    
    for entry in database['entries']:
        # Controlla nel SIGNALMENT
        signalment = entry.get('sections', {}).get('SIGNALMENT', '').lower()
        
        if any(term in signalment for term in search_terms):
            results.append(entry)
        # Controlla anche nel full_text
        elif any(term in entry.get('full_text', '').lower() for term in search_terms[:2]):
            results.append(entry)
    
    return results

def search_full_text(database: Dict, query: str) -> List[Dict]:
    """Esegue ricerca full-text su tutte le voci."""
    query = query.lower()
    results = []
    
    for entry in database['entries']:
        full_text = entry.get('full_text', '').lower()
        if query in full_text:
            results.append(entry)
    
    return results

def safe_print(text: str):
    """Stampa testo gestendo caratteri speciali."""
    try:
        print(text)
    except UnicodeEncodeError:
        # Rimuovi o sostituisci caratteri problematici
        text = text.encode('ascii', 'replace').decode('ascii')
        print(text)

def display_result(entry: Dict, show_sections: bool = False):
    """Visualizza una voce del database in formato leggibile."""
    print(f"\n{'='*70}")
    safe_print(f"==> {entry.get('name', 'N/D')}")
    print(f"   Pagina: {entry.get('page_number', 'N/D')}")
    print(f"   Tipo: {entry.get('content_type', 'N/D')}")
    
    sections = entry.get('sections', {})
    
    if sections:
        available = list(sections.keys())
        print(f"   Sezioni disponibili: {', '.join(available[:5])}")
        if len(available) > 5:
            print(f"   ... e altre {len(available) - 5} sezioni")
        
        if show_sections:
            print(f"\n--- CONTENUTO ---")
            for section_name, content in sections.items():
                print(f"\n[{section_name}]")
                # Tronca contenuti molto lunghi
                if len(content) > 800:
                    safe_print(f"{content[:800]}...")
                else:
                    safe_print(content)
    
    print(f"{'='*70}")

def list_sections(database: Dict):
    """Mostra tutte le sezioni disponibili nel database."""
    print(f"\n{'='*70}")
    print("SEZIONI DISPONIBILI NEL DATABASE")
    print(f"{'='*70}\n")
    
    sections = database.get('available_sections', [])
    for i, section in enumerate(sections, 1):
        print(f"  {i:2}. {section}")
    
    print(f"\nTotale: {len(sections)} sezioni")

def main():
    parser = argparse.ArgumentParser(
        description='Ricerca nel database veterinario strutturato',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi di utilizzo:
  # Ricerca per nome malattia
  python search_veterinary.py diabetes
  
  # Ricerca nel contenuto di una sezione specifica
  python search_veterinary.py -s BASICS renal
  
  # Ricerca voci specifiche per cani
  python search_veterinary.py -p dog
  
  # Ricerca full-text
  python search_veterinary.py -f "respiratory distress"
  
  # Mostra contenuto completo
  python search_veterinary.py -v diabetes
  
  # Lista tutte le sezioni disponibili
  python search_veterinary.py --sections
        """
    )
    
    parser.add_argument('query', nargs='?', help='Termine da cercare')
    parser.add_argument('-d', '--database', default='veterinary_database.json',
                       help='Percorso del database (default: veterinary_database.json)')
    parser.add_argument('-s', '--section', 
                       help='Cerca nella sezione specifica (es: BASICS, DIAGNOSIS, TREATMENT)')
    parser.add_argument('-p', '--species', 
                       help='Filtra per specie: dog, cat, both')
    parser.add_argument('-f', '--full-text', action='store_true',
                       help='Ricerca full-text in tutto il contenuto')
    parser.add_argument('-e', '--exact', action='store_true',
                       help='Ricerca esatta (non parziale)')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Mostra il contenuto completo delle sezioni')
    parser.add_argument('--sections', action='store_true',
                       help='Lista tutte le sezioni disponibili')
    parser.add_argument('-l', '--limit', type=int, default=20,
                       help='Limita il numero di risultati (default: 20)')
    
    args = parser.parse_args()
    
    # Carica database
    database = load_database(args.database)
    
    # Mostra sezioni disponibili
    if args.sections:
        list_sections(database)
        return
    
    # Verifica query
    if not args.query:
        parser.print_help()
        print("\nErrore: Specifica un termine di ricerca")
        sys.exit(1)
    
    
    results = []
    
    if args.section:
        # Ricerca in sezione specifica
        results = search_by_section(database, args.section.upper(), args.query)
        print(f"Criterio: Sezione '{args.section.upper()}'")
        
    elif args.species:
        # Ricerca per specie
        results = search_by_species(database, args.species)
        print(f"Criterio: Specie '{args.species}'")
        
    elif args.full_text:
        # Ricerca full-text
        results = search_full_text(database, args.query)
        print(f"Criterio: Full-text")
        
    else:
        # Ricerca per nome (default)
        results = search_by_name(database, args.query, args.exact)
        print(f"Criterio: Nome malattia/condizione")
    
    # Mostra risultati
    if not results:
        print(f"\n[X] Nessun risultato trovato per '{args.query}'")
        print("\nSuggerimenti:")
        print("  - Prova una ricerca full-text con -f")
        print("  - Prova ricerca con caratteri jolly (es: 'diabet*')")
        print("  - Usa --sections per vedere le sezioni disponibili")
        return
    
    print(f"\n[OK] Trovati {len(results)} risultati")
    
    if args.limit > 0:
        # Limita risultati mostrati
        shown = results[:args.limit]
        if len(results) > args.limit:
            print(f"(Visualizzati i primi {args.limit} - usa -l 0 per mostrare tutti)")
        results = shown
    
    # Visualizza risultati
    for entry in results:
        display_result(entry, args.verbose)
    
    print(f"\n{'='*70}")
    print(f"Totale risultati mostrati: {len(results)}")
    print(f"Per maggiori dettagli, usa -v (verbose)")
    print(f"Nel file: {args.database}")

if __name__ == "__main__":
    main()
