#!/usr/bin/env python3
"""
Script per ricercare nel database veterinario in italiano.
"""

import json
import sys
import argparse
from pathlib import Path

def carica_database(db_file: str = "veterinary_database_italiano.json"):
    """Carica il database veterinario italiano."""
    if not Path(db_file).exists():
        print(f"Errore: Database '{db_file}' non trovato.")
        print("Esegui prima: python localizza_italiano.py")
        sys.exit(1)
    
    with open(db_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def cerca_per_nome(database, query: str):
    """Cerca voci per nome della condizione/malattia."""
    query = query.lower()
    risultati = []
    
    for voce in database['voci']:
        nome = voce.get('nome', '').lower()
        if query in nome:
            risultati.append(voce)
    
    return risultati

def cerca_per_sezione(database, nome_sezione: str, query: str):
    """Cerca voci che contengono la query in una specifica sezione."""
    query = query.lower()
    risultati = []
    
    for voce in database['voci']:
        sezioni = voce.get('sezioni', {})
        if nome_sezione in sezioni:
            contenuto = sezioni[nome_sezione].lower()
            if query in contenuto:
                risultati.append(voce)
    
    return risultati

def cerca_testo_completo(database, query: str):
    """Esegue ricerca full-text su tutte le voci."""
    query = query.lower()
    risultati = []
    
    for voce in database['voci']:
        testo_completo = voce.get('testo_completo', '').lower()
        if query in testo_completo:
            risultati.append(voce)
    
    return risultati

def stampa_sicuro(testo: str):
    """Stampa testo gestendo caratteri speciali."""
    try:
        print(testo)
    except UnicodeEncodeError:
        testo = testo.encode('ascii', 'replace').decode('ascii')
        print(testo)

def mostra_risultato(voce, mostra_sezioni: bool = False):
    """Visualizza una voce del database."""
    print(f"\n{'='*70}")
    stampa_sicuro(f"==> {voce.get('nome', 'N/D')}")
    print(f"   Pagina: {voce.get('numero_pagina', 'N/D')}")
    print(f"   Tipo: {voce.get('tipo_contenuto', 'N/D')}")
    
    sezioni = voce.get('sezioni', {})
    
    if sezioni:
        disponibili = list(sezioni.keys())
        print(f"   Sezioni: {', '.join(disponibili[:5])}")
        if len(disponibili) > 5:
            print(f"   ... e altre {len(disponibili) - 5}")
        
        if mostra_sezioni:
            print(f"\n--- CONTENUTO ---")
            for nome_sezione, contenuto in sezioni.items():
                print(f"\n[{nome_sezione}]")
                if len(contenuto) > 800:
                    stampa_sicuro(f"{contenuto[:800]}...")
                else:
                    stampa_sicuro(contenuto)
    
    print(f"{'='*70}")

def elenca_sezioni(database):
    """Mostra tutte le sezioni disponibili."""
    print(f"\n{'='*70}")
    print("SEZIONI DISPONIBILI")
    print(f"{'='*70}\n")
    
    mappatura = database['sezioni_disponibili']['mappatura']
    for i, (eng, ita) in enumerate(sorted(mappatura.items()), 1):
        print(f"  {i:2}. {ita}")
    
    print(f"\nTotale: {len(mappatura)} sezioni")

def main():
    parser = argparse.ArgumentParser(
        description='Ricerca nel database veterinario (italiano)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  python cerca_veterinario.py diabete
  python cerca_veterinario.py -s DIAGNOSI renale
  python cerca_veterinario.py -f "distress respiratorio"
  python cerca_veterinario.py --sezioni
        """
    )
    
    parser.add_argument('query', nargs='?', help='Termine da cercare')
    parser.add_argument('-d', '--database', default='veterinary_database_italiano.json',
                       help='Percorso del database')
    parser.add_argument('-s', '--sezione', 
                       help='Cerca nella sezione specifica (es: DIAGNOSI, TRATTAMENTO)')
    parser.add_argument('-f', '--testo-completo', action='store_true',
                       help='Ricerca nel testo completo')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Mostra contenuto completo')
    parser.add_argument('--sezioni', action='store_true',
                       help='Elenca tutte le sezioni')
    parser.add_argument('-l', '--limite', type=int, default=20,
                       help='Limita risultati (default: 20)')
    
    args = parser.parse_args()
    
    # Carica database
    database = carica_database(args.database)
    
    # Mostra sezioni
    if args.sezioni:
        elenca_sezioni(database)
        return
    
    # Verifica query
    if not args.query:
        parser.print_help()
        print("\nErrore: Specifica un termine di ricerca")
        sys.exit(1)
    
    # Esegui ricerca
    print(f"\n[RICERCA] '{args.query}'")
    print(f"{'='*70}\n")
    
    risultati = []
    
    if args.sezione:
        risultati = cerca_per_sezione(database, args.sezione.upper(), args.query)
        print(f"Criterio: Sezione '{args.sezione.upper()}'")
    elif args.testo_completo:
        risultati = cerca_testo_completo(database, args.query)
        print(f"Criterio: Testo completo")
    else:
        risultati = cerca_per_nome(database, args.query)
        print(f"Criterio: Nome malattia")
    
    # Mostra risultati
    if not risultati:
        print(f"\n[X] Nessun risultato trovato per '{args.query}'")
        return
    
    print(f"\n[OK] Trovati {len(risultati)} risultati")
    
    if args.limite > 0:
        mostrati = risultati[:args.limite]
        if len(risultati) > args.limite:
            print(f"(Visualizzati i primi {args.limite})")
        risultati = mostrati
    
    for voce in risultati:
        mostra_risultato(voce, args.verbose)
    
    print(f"\n{'='*70}")
    print(f"Totale: {len(risultati)} risultati mostrati")

if __name__ == "__main__":
    main()
