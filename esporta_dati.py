#!/usr/bin/env python3
"""
Script per esportare il database veterinario in vari formati.
Supporta: CSV, Excel, HTML, Markdown
"""

import json
import csv
import sys
from pathlib import Path
from typing import Dict, List

# Tenta di importare librerie opzionali
try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    EXCEL_AVAILABLE = True
except ImportError:
    EXCEL_AVAILABLE = False

def carica_database(db_file: str) -> Dict:
    """Carica il database."""
    if not Path(db_file).exists():
        print(f"Errore: {db_file} non trovato")
        sys.exit(1)
    
    with open(db_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def esporta_csv(database: Dict, output_file: str):
    """Esporta il database in formato CSV."""
    print(f"Esportazione CSV: {output_file}")
    
    voci = database['voci']
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Header
        writer.writerow([
            'Pagina', 'Nome', 'Tipo', 'Numero Sezioni', 
            'Sezioni', 'Lunghezza Testo'
        ])
        
        # Dati
        for voce in voci:
            sezioni = voce.get('sezioni', {})
            nome_sezioni = ', '.join(sezioni.keys())
            lunghezza = len(voce.get('testo_completo', ''))
            
            writer.writerow([
                voce.get('numero_pagina'),
                voce.get('nome'),
                voce.get('tipo_contenuto'),
                len(sezioni),
                nome_sezioni,
                lunghezza
            ])
    
    print(f"  [OK] Esportato: {Path(output_file).stat().st_size / 1024:.1f} KB")

def esporta_csv_dettagliato(database: Dict, output_dir: str):
    """Esporta un CSV per ogni sezione."""
    print(f"Esportazione CSV dettagliato: {output_dir}")
    
    Path(output_dir).mkdir(exist_ok=True)
    voci = database['voci']
    
    # Raccogli tutte le sezioni
    sezioni = {}
    for voce in voci:
        for nome_sezione, contenuto in voce.get('sezioni', {}).items():
            if nome_sezione not in sezioni:
                sezioni[nome_sezione] = []
            sezioni[nome_sezione].append({
                'pagina': voce.get('numero_pagina'),
                'nome': voce.get('nome'),
                'contenuto': contenuto[:500]  # Tronca per leggibilita CSV
            })
    
    # Esporta un CSV per sezione
    for nome_sezione, dati in sezioni.items():
        nome_file = f"{output_dir}/{nome_sezione}.csv"
        
        with open(nome_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Pagina', 'Nome', 'Contenuto (primi 500 char)'])
            
            for dato in dati:
                writer.writerow([
                    dato['pagina'],
                    dato['nome'],
                    dato['contenuto']
                ])
        
        print(f"  [OK] {nome_sezione}: {len(dati)} voci")

def esporta_excel(database: Dict, output_file: str):
    """Esporta il database in formato Excel."""
    if not EXCEL_AVAILABLE:
        print("Errore: openpyxl non disponibile")
        print("Installa: pip install openpyxl")
        return
    
    print(f"Esportazione Excel: {output_file}")
    
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Database Veterinario"
    
    voci = database['voci']
    
    # Header con formattazione
    header = ['Pagina', 'Nome', 'Tipo', 'Sezioni', 'Lunghezza Testo']
    ws.append(header)
    
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center')
    
    # Dati
    for voce in voci:
        sezioni = voce.get('sezioni', {})
        nome_sezioni = ', '.join(list(sezioni.keys())[:5])  # Prime 5
        if len(sezioni) > 5:
            nome_sezioni += f" ... +{len(sezioni)-5}"
        lunghezza = len(voce.get('testo_completo', ''))
        
        ws.append([
            voce.get('numero_pagina'),
            voce.get('nome'),
            voce.get('tipo_contenuto'),
            nome_sezioni,
            lunghezza
        ])
    
    # Adatta larghezze colonne
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 40
    ws.column_dimensions['E'].width = 15
    
    wb.save(output_file)
    print(f"  [OK] Esportato: {Path(output_file).stat().st_size / 1024:.1f} KB")

def esporta_html(database: Dict, output_file: str):
    """Esporta il database in formato HTML."""
    print(f"Esportazione HTML: {output_file}")
    
    voci = database['voci']
    
    html = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Database Veterinario</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
        th {{ background-color: #4472C4; color: white; font-weight: bold; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .info {{ background-color: #e7f3ff; padding: 10px; margin-bottom: 20px; border-radius: 5px; }}
    </style>
</head>
<body>
    <h1>Database Veterinario</h1>
    <div class="info">
        <p><strong>Totale voci:</strong> {total}</p>
        <p><strong>Data generazione:</strong> {date}</p>
    </div>
    <table>
        <thead>
            <tr>
                <th>Pagina</th>
                <th>Nome</th>
                <th>Tipo</th>
                <th>Sezioni</th>
                <th>Lunghezza</th>
            </tr>
        </thead>
        <tbody>
"""
    
    from datetime import datetime
    html = html.format(
        total=len(voci),
        date=datetime.now().strftime("%d/%m/%Y %H:%M")
    )
    
    for voce in voci:
        sezioni = voce.get('sezioni', {})
        nome_sezioni = ', '.join(list(sezioni.keys())[:3])
        if len(sezioni) > 3:
            nome_sezioni += f" ... +{len(sezioni)-3}"
        lunghezza = len(voce.get('testo_completo', ''))
        
        html += f"""            <tr>
                <td>{voce.get('numero_pagina')}</td>
                <td>{voce.get('nome')}</td>
                <td>{voce.get('tipo_contenuto')}</td>
                <td>{nome_sezioni}</td>
                <td>{lunghezza}</td>
            </tr>
"""
    
    html += """        </tbody>
    </table>
</body>
</html>"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"  [OK] Esportato: {Path(output_file).stat().st_size / 1024:.1f} KB")

def esporta_markdown(database: Dict, output_file: str):
    """Esporta il database in formato Markdown."""
    print(f"Esportazione Markdown: {output_file}")
    
    voci = database['voci']
    
    md = """# Database Veterinario

## Statistiche Generali

- **Totale voci:** {}
- **Formato:** Markdown
- **Data:** {}

---

## Indice Voci

""".format(
        len(voci),
        __import__('datetime').datetime.now().strftime("%d/%m/%Y %H:%M")
    )
    
    # Indice
    for i, voce in enumerate(voci, 1):
        md += f"{i}. [{voce.get('nome')}](#{i})\n"
    
    md += "\n---\n\n"
    
    # Dettagli per ogni voce
    for i, voce in enumerate(voci, 1):
        md += f"## {i}. {voce.get('nome')}\n\n"
        md += f"- **Pagina:** {voce.get('numero_pagina')}\n"
        md += f"- **Tipo:** {voce.get('tipo_contenuto')}\n"
        md += f"- **Sezioni:** {len(voce.get('sezioni', {}))}\n"
        md += f"- **Lunghezza testo:** {len(voce.get('testo_completo', ''))} caratteri\n\n"
        
        sezioni = voce.get('sezioni', {})
        if sezioni:
            md += "### Sezioni Disponibili\n\n"
            for nome_sezione in list(sezioni.keys())[:5]:
                md += f"- {nome_sezione}\n"
            if len(sezioni) > 5:
                md += f"- ... e altre {len(sezioni) - 5}\n"
            md += "\n"
        
        md += "---\n\n"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md)
    
    print(f"  [OK] Esportato: {Path(output_file).stat().st_size / 1024:.1f} KB")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Esporta il database veterinario in vari formati',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  python esporta_dati.py --csv
  python esporta_dati.py --csv-dettagliato
  python esporta_dati.py --excel
  python esporta_dati.py --html
  python esporta_dati.py --markdown
  python esporta_dati.py --tutto
        """
    )
    
    parser.add_argument('-i', '--input', default='veterinary_database_italiano.json',
                       help='File database input')
    parser.add_argument('--csv', action='store_true', help='Esporta CSV')
    parser.add_argument('--csv-dettagliato', action='store_true', help='Esporta CSV per sezione')
    parser.add_argument('--excel', action='store_true', help='Esporta Excel')
    parser.add_argument('--html', action='store_true', help='Esporta HTML')
    parser.add_argument('--markdown', action='store_true', help='Esporta Markdown')
    parser.add_argument('--tutto', action='store_true', help='Esporta tutto')
    
    args = parser.parse_args()
    
    # Se nessun formato specificato, mostra help
    if not any([args.csv, args.csv_dettagliato, args.excel, args.html, args.markdown, args.tutto]):
        parser.print_help()
        return
    
    print(f"Caricamento database: {args.input}")
    database = carica_database(args.input)
    print(f"Voci caricate: {len(database['voci'])}\n")
    
    print("Esportazione in corso...")
    print("="*60)
    
    if args.csv or args.tutto:
        esporta_csv(database, 'veterinary_export.csv')
    
    if args.csv_dettagliato or args.tutto:
        esporta_csv_dettagliato(database, 'csv_per_sezione')
    
    if args.excel or args.tutto:
        if EXCEL_AVAILABLE:
            esporta_excel(database, 'veterinary_export.xlsx')
        else:
            print("Skipping Excel: pip install openpyxl")
    
    if args.html or args.tutto:
        esporta_html(database, 'veterinary_export.html')
    
    if args.markdown or args.tutto:
        esporta_markdown(database, 'veterinary_export.md')
    
    print("="*60)
    print("[OK] Esportazione completata!")

if __name__ == "__main__":
    main()
