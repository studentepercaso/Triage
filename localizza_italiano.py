#!/usr/bin/env python3
"""
Script per localizzare il database veterinario in italiano.
Traduce i nomi delle sezioni e aggiunge metadati in italiano.
"""

import json
import sys
from pathlib import Path

# Mappatura sezioni ENG -> ITA
SECTIONS_ITA = {
    "BASICS": "NOZIONI_BASE",
    "OVERVIEW": "PANORAMICA",
    "DEFINITION": "DEFINIZIONE",
    "PATHOPHYSIOLOGY": "FISIOPATOLOGIA",
    "SYSTEMS AFFECTED": "SISTEMI_COINVOLTI",
    "INCIDENCE/PREVALENCE": "INCIDENZA/PREVALENZA",
    "SIGNALMENT": "SEGNALAZIONE",
    "SIGNS": "SEGNI_CLINICI",
    "CAUSES": "CAUSE",
    "RISK FACTORS": "FATTORI_RISCHIO",
    "GENETICS": "GENETICA",
    "DIAGNOSIS": "DIAGNOSI",
    "DIFFERENTIAL DIAGNOSIS": "DIAGNOSI_DIFFERENZIALE",
    "CBC/BIOCHEMISTRY/URINALYSIS": "ESAMI_EMATOCHIMICI_URINE",
    "OTHER LABORATORY TESTS": "ALTRI_TEST_LABORATORIO",
    "IMAGING": "DIAGNOSTICA_IMMAGINI",
    "DIAGNOSTIC PROCEDURES": "PROCEDURE_DIAGNOSTICHE",
    "PATHOLOGIC FINDINGS": "RISULTATI_PATOLOGICI",
    "TREATMENT": "TRATTAMENTO",
    "APPROPRIATE HEALTH CARE": "ASSISTENZA_SANITARIA",
    "NURSING CARE": "ASSISTENZA_INFERMIERISTICA",
    "ACTIVITY": "ATTIVITA",
    "DIET": "DIETA",
    "CLIENT EDUCATION": "EDUCAZIONE_PROPRIETARIO",
    "SURGICAL CONSIDERATIONS": "CONSIDERAZIONI_CHIRURGICHE",
    "MEDICATIONS": "FARMACI",
    "DRUG(S) OF CHOICE": "FARMACI_SCELTA",
    "CONTRAINDICATIONS": "CONTROINDICAZIONI",
    "PRECAUTIONS": "PRECAUZIONI",
    "POSSIBLE INTERACTIONS": "POSSIBILI_INTERAZIONI",
    "ALTERNATIVE DRUG(S)": "FARMACI_ALTERNATIVI",
    "FOLLOW-UP": "FOLLOW_UP",
    "PATIENT MONITORING": "MONITORAGGIO_PAZIENTE",
    "PREVENTION/AVOIDANCE": "PREVENZIONE",
    "PROGNOSIS": "PROGNOSI",
    "MISCELLANEOUS": "MISCELLANEA",
    "SEE ALSO": "VEDERE_ANCHE",
    "ABBREVIATIONS": "ABBREVIAZIONI",
    "TYPE OF PROCEDURE": "TIPO_PROCEDURA",
    "PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY": "SPIEGAZIONE_PROCEDURA_FISIOLOGIA",
    "TYPE OF SPECIMEN": "TIPO_CAMPIONE",
    "TEST EXPLANATION AND RELATED PHYSIOLOGY": "SPIEGAZIONE_TEST_FISIOLOGIA",
    "ECG Features": "CARATTERISTICHE_ECG",
    "HISTORICAL FINDINGS": "ANAMNESI",
    "PHYSICAL EXAMINATION FINDINGS": "ESAME_OBIETTIVO",
    "QUESTIONS TO ASK THE OWNER": "DOMANDE_PROPRIETARIO",
    "INFLUENCES OF SIGNALMENT": "INFLUENZE_SEGNALAZIONE",
    "INTERFERING FACTORS": "FATTORI_INTERFERENZA",
    "ABNORMAL FINDINGS": "RISULTATI_ANOMALI",
    "CRITICAL VALUES": "VALORI_CRITICI",
    "full_text": "TESTO_COMPLETO"
}

def localizza_database(input_file: str, output_file: str):
    """
    Crea una versione localizzata del database con sezioni in italiano.
    """
    print(f"Lettura database: {input_file}")
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("Localizzazione in italiano...")
    
    # Crea nuovo database con struttura italiana
    db_italiano = {
        "metadata": {
            "fonte": "Blackwell's Five-Minute Veterinary Consult: Canine and Feline, 7th Edition",
            "titolo_italiano": "Consulto Veterinario Blackwell - Cani e Felini, 7a Edizione",
            "totale_voci": data['metadata']['total_entries'],
            "data_estrazione": data['metadata']['extraction_date'],
            "versione": "1.0-it",
            "localizzazione": "it-IT"
        },
        "sezioni_disponibili": {
            "italiano": list(SECTIONS_ITA.values()),
            "inglese": list(SECTIONS_ITA.keys()),
            "mappatura": SECTIONS_ITA
        },
        "voci": []
    }
    
    # Converte ogni voce
    for entry in data['entries']:
        voce_it = {
            "numero_pagina": entry.get('page_number'),
            "nome": entry.get('name'),
            "nome_italiano": None,  # Potrebbe essere tradotto con API
            "tipo_contenuto": entry.get('content_type'),
            "testo_completo": entry.get('full_text'),
            "sezioni": {}
        }
        
        # Traduci nomi sezioni
        sections = entry.get('sections', {})
        for eng_name, content in sections.items():
            ita_name = SECTIONS_ITA.get(eng_name, eng_name)
            voce_it["sezioni"][ita_name] = content
        
        db_italiano["voci"].append(voce_it)
    
    # Salva database italiano
    print(f"Salvataggio database italiano: {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(db_italiano, f, ensure_ascii=False, indent=2)
    
    print(f"\n[OK] Database italiano creato!")
    print(f"  File: {output_file}")
    print(f"  Dimensione: {Path(output_file).stat().st_size / (1024*1024):.2f} MB")
    print(f"  Voci: {len(db_italiano['voci'])}")
    print(f"  Sezioni tradotte: {len(SECTIONS_ITA)}")
    
    return db_italiano

def crea_legenda(output_file: str = "legenda_sezioni.md"):
    """
    Crea un file di legenda con la mappatura delle sezioni.
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# Legenda Sezioni Database Veterinario\n\n")
        f.write("Mappatura delle sezioni da inglese a italiano.\n\n")
        f.write("| Sezione (Inglese) | Sezione (Italiano) |\n")
        f.write("|-------------------|-------------------|\n")
        
        for eng, ita in sorted(SECTIONS_ITA.items()):
            f.write(f"| {eng} | {ita} |\n")
    
    print(f"\n[OK] Legenda creata: {output_file}")

def main():
    input_file = "veterinary_database.json"
    output_file = "veterinary_database_italiano.json"
    
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    
    if not Path(input_file).exists():
        print(f"Errore: File '{input_file}' non trovato.")
        print("Esegui prima: python extract_structured_data.py")
        sys.exit(1)
    
    try:
        localizza_database(input_file, output_file)
        crea_legenda()
        
        print(f"\n{'='*60}")
        print("LOCALIZZAZIONE COMPLETATA!")
        print(f"{'='*60}")
        print(f"\nFile creati:")
        print(f"  1. {output_file} - Database con etichette italiane")
        print(f"  2. legenda_sezioni.md - Mappatura completa ENG->ITA")
        
    except Exception as e:
        print(f"Errore: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
