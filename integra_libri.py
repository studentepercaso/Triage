#!/usr/bin/env python3
"""
Integra i libri non ancora nel database:
1. Blackwell's Lab Tests & Diagnostic Procedures (tradotto)
2. Small Animal Medical Differential Diagnosis
3. WSAVA guidelines (Dental, Vaccination, Nutrition)
4. ACVIM Endoscopy Guidelines
5. Vet Clinical Pathology
6. Medicinali Veterinari IT
"""
import json, re, unicodedata, os, glob
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def load_all_pages(pattern):
    """Load all translated chunks matching pattern, return sorted pages."""
    pages = []
    for fn in sorted(glob.glob(pattern)):
        with open(fn, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for p in data.get('pages', []):
            text = p.get('text', '').strip()
            if len(text) > 50:
                pages.append((p.get('pageNumber', 0), text, p.get('text_originale', '')))
    pages.sort(key=lambda x: x[0])
    return pages


# ═══════════════════════════════════════════════════════════════════════════
# 1. BLACKWELL'S LAB TESTS — parsing strutturato
# ═══════════════════════════════════════════════════════════════════════════

LAB_SECTION_PATTERNS = [
    (r'(?:NOZIONI DI BASE|BASICS)\s*', 'DEFINIZIONE'),
    (r'(?:TIPO DI PROCEDURA|TYPE OF PROCEDURE)\s*', 'TIPO_PROCEDURA'),
    (r'(?:SPIEGAZIONE E FISIOLOGIA|EXPLANATION AND PHYSIOLOGY)\s*', 'FISIOPATOLOGIA'),
    (r'(?:INDICAZIONI|INDICATIONS)\s*', 'INDICAZIONI'),
    (r'(?:CONTROINDICAZIONI|CONTRAINDICATIONS)\s*', 'CONTROINDICAZIONI'),
    (r'(?:POTENZIALI COMPLICAZIONI|POTENTIAL COMPLICATIONS)\s*', 'POSSIBILI_COMPLICAZIONI'),
    (r'(?:EDUCAZIONE DEL CLIENTE|CLIENT EDUCATION)\s*', 'EDUCAZIONE_PROPRIETARIO'),
    (r'(?:PROCEDURA|PROCEDURE)\s*', 'PROCEDURE_DIAGNOSTICHE'),
    (r'(?:PREPARAZIONE DEL PAZIENTE|PATIENT PREPARATION)\s*', 'ASSISTENZA_INFERMIERISTICA'),
    (r'(?:VALORI NORMALI|NORMAL VALUES|NORMAL FINDINGS)\s*', 'VALORI_NORMALI'),
    (r'(?:VALORI ANOMALI|ABNORMAL VALUES|ABNORMAL FINDINGS)\s*', 'RISULTATI_ANOMALI'),
    (r'(?:RISULTATI CRITICI|CRITICAL VALUES)\s*', 'RISULTATI_CRITICI'),
    (r'(?:FATTORI DI INTERFERENZA|INTERFERING FACTORS)\s*', 'FATTORI_INTERFERENZA'),
    (r'(?:ARTEFATTI|ARTIFACTS)\s*', 'ARTEFATTI'),
    (r'(?:VANTAGGI|ADVANTAGES)\s*', 'VANTAGGI'),
    (r'(?:SVANTAGGI|DISADVANTAGES)\s*', 'SVANTAGGI'),
    (r'(?:FARMACI CHE POSSONO|DRUGS THAT)\s*', 'FARMACI'),
]

def parse_lab_test_entry(text, title):
    """Parse a lab test entry from raw text into sections."""
    sections = {}
    current_section = "DEFINIZIONE"
    current_text = []

    for line in text.split('\n'):
        line_stripped = line.strip()
        matched = False
        for pattern, section_name in LAB_SECTION_PATTERNS:
            if re.match(pattern, line_stripped, re.IGNORECASE):
                # Save current
                if current_text:
                    content = '\n'.join(current_text).strip()
                    if content and len(content) > 10:
                        sections[current_section] = content
                current_section = section_name
                current_text = []
                # Add remainder of line after the header
                remainder = re.sub(pattern, '', line_stripped, flags=re.IGNORECASE).strip()
                if remainder:
                    current_text.append(remainder)
                matched = True
                break
        if not matched:
            current_text.append(line_stripped)

    # Save last section
    if current_text:
        content = '\n'.join(current_text).strip()
        if content and len(content) > 10:
            sections[current_section] = content

    return sections


def extract_lab_tests(pages):
    """Extract lab test entries from raw pages."""
    entries = []
    # Concatenate all pages
    full_text = ""
    for pg, text, orig in pages:
        if pg < 46:  # Skip preface, contributors, etc.
            continue
        if pg > 780:  # Skip appendices
            continue
        full_text += text + "\n\n"

    # Split by test entry headers — the pattern is a line with the test name
    # followed by "NOZIONI DI BASE" or similar
    # Each entry starts with its title prominently

    # Strategy: split by "NOZIONI DI BASE" or "BASICS" patterns
    parts = re.split(r'(?=(?:NOZIONI DI BASE|BASICS)\s+TIPO DI )', full_text)

    # Alternative: use page boundaries and detect title changes
    # Actually, let's use a simpler approach — group pages by test entry
    # Each test spans 2-6 pages, starts with the title in the first line

    current_title = ""
    current_pages_text = []

    for pg, text, orig in pages:
        if pg < 46 or pg > 780:
            continue

        # Check if this page starts a new entry
        lines = text.strip().split('\n')
        first_line = lines[0].strip() if lines else ""

        # A new entry typically starts with a number and "Blackwell" or "Consultazione"
        # or has "NOZIONI DI BASE" early in the text
        has_basics = bool(re.search(r'NOZIONI DI BASE|TIPO DI PROCEDURA|TIPO DI CAMPIONE', text[:500]))

        if has_basics and current_pages_text:
            # Save previous entry
            full_entry_text = '\n'.join(current_pages_text)
            if current_title and len(full_entry_text) > 100:
                sections = parse_lab_test_entry(full_entry_text, current_title)
                if sections:
                    entries.append({
                        "nome": current_title,
                        "tipo_contenuto": "lab_test",
                        "sezioni": sections,
                    })
            # Start new entry
            # Extract title — it's usually between the page header and "NOZIONI DI BASE"
            pre_basics = text[:text.find('NOZIONI DI BASE')] if 'NOZIONI DI BASE' in text else text[:200]
            # Clean up the title
            title_lines = [l.strip() for l in pre_basics.split('\n') if l.strip()]
            # Remove page numbers and "Blackwell" headers
            title_lines = [l for l in title_lines
                          if not re.match(r'^\d+\s', l)
                          and 'Blackwell' not in l
                          and 'Consultazione' not in l
                          and 'Esami di laboratorio' not in l
                          and len(l) > 3 and len(l) < 80]
            current_title = title_lines[-1] if title_lines else f"Test pagina {pg}"
            current_pages_text = [text]
        else:
            current_pages_text.append(text)

    # Save last entry
    if current_title and current_pages_text:
        full_entry_text = '\n'.join(current_pages_text)
        if len(full_entry_text) > 100:
            sections = parse_lab_test_entry(full_entry_text, current_title)
            if sections:
                entries.append({
                    "nome": current_title,
                    "tipo_contenuto": "lab_test",
                    "sezioni": sections,
                })

    return entries


# ═══════════════════════════════════════════════════════════════════════════
# 2. SMALL ANIMAL DIFFERENTIAL DIAGNOSIS — per segno clinico
# ═══════════════════════════════════════════════════════════════════════════

def extract_diff_diagnosis(pages):
    """Extract differential diagnosis lists organized by clinical sign."""
    entries = []
    full_text = ""
    for pg, text, orig in pages:
        if pg < 5 or pg > 415:
            continue
        full_text += text + "\n\n"

    # This book is organized as: Sign → list of differentials
    # Split by chapter/section headers
    # Each section is a clinical sign with its differentials

    # Look for sections starting with a sign name
    sections = re.split(r'\n(?=[A-Z][A-Z\s]{3,50}\n)', full_text)

    for section in sections:
        lines = section.strip().split('\n')
        if not lines or len(section) < 100:
            continue
        title = lines[0].strip()
        if len(title) < 3 or len(title) > 60:
            continue
        body = '\n'.join(lines[1:]).strip()
        if len(body) < 50:
            continue

        entries.append({
            "nome": f"Diagnosi differenziale: {title}",
            "tipo_contenuto": "procedure",
            "sezioni": {
                "DEFINIZIONE": f"Lista di diagnosi differenziali per il segno clinico: {title}.",
                "DIAGNOSI_DIFFERENZIALE": body,
            },
        })

    return entries


# ═══════════════════════════════════════════════════════════════════════════
# 3. WSAVA / ACVIM GUIDELINES — come voci singole
# ═══════════════════════════════════════════════════════════════════════════

def extract_guideline(pages, title, tipo="procedure"):
    """Extract a guideline as a single entry with the full text in sections."""
    full_text = "\n\n".join(text for _, text, _ in pages if len(text) > 50)
    if len(full_text) < 200:
        return None

    # Split into rough sections based on headings (ALL CAPS lines)
    sections = {}
    current_section = "PANORAMICA"
    current_text = []

    for line in full_text.split('\n'):
        stripped = line.strip()
        # Detect section headers (short, uppercase)
        if (stripped.isupper() and 5 < len(stripped) < 60 and
            not stripped.startswith('•') and
            not re.match(r'^\d', stripped)):
            if current_text:
                content = '\n'.join(current_text).strip()
                if content and len(content) > 30:
                    sections[current_section] = content
            current_section = stripped.replace(' ', '_')[:40]
            current_text = []
        else:
            current_text.append(stripped)

    if current_text:
        content = '\n'.join(current_text).strip()
        if content:
            sections[current_section] = content

    # If too few sections, just use the whole text
    if len(sections) <= 1:
        sections = {"FULL_TEXT": full_text[:15000]}

    return {
        "nome": title,
        "tipo_contenuto": tipo,
        "sezioni": sections,
        "nome_originale": title,
    }


# ═══════════════════════════════════════════════════════════════════════════
# 4. MEDICINALI VETERINARI IT
# ═══════════════════════════════════════════════════════════════════════════

def extract_farmaci(path="medicinali_veterinari_it.json"):
    """Extract unique active ingredients with species/dosage info."""
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Group by active ingredient
    by_ingredient = {}
    items = data if isinstance(data, list) else data.get('data', data.get('medicinali', []))
    if isinstance(items, dict):
        items = list(items.values())

    for item in items:
        if not isinstance(item, dict):
            continue
        name = item.get('principio_attivo', item.get('nome', item.get('name', '')))
        if not name or len(str(name)) < 3:
            continue
        name = str(name).strip()
        by_ingredient.setdefault(name, []).append(item)

    entries = []
    for ingredient, products in sorted(by_ingredient.items()):
        if len(ingredient) < 3 or len(ingredient) > 80:
            continue

        # Collect info across products
        species_set = set()
        dosages = []
        brands = []
        for p in products[:10]:
            sp = str(p.get('specie_destinazione', p.get('specie', '')))
            if sp:
                species_set.add(sp)
            dose = str(p.get('posologia', p.get('dosaggio', p.get('dose', ''))))
            if dose and len(dose) > 5:
                dosages.append(dose[:200])
            brand = str(p.get('nome_commerciale', p.get('nome_prodotto', p.get('brand', ''))))
            if brand and len(brand) > 2:
                brands.append(brand)

        sections = {
            "DEFINIZIONE": f"Principio attivo: {ingredient}.",
        }
        if species_set:
            sections["SEGNALAZIONE"] = "Specie di destinazione: " + ", ".join(sorted(species_set)[:10]) + "."
        if brands:
            sections["VARIE"] = "Nomi commerciali: " + ", ".join(sorted(set(brands))[:10]) + "."
        if dosages:
            sections["FARMACI_SCELTA"] = "Posologia:\n" + "\n".join(f"• {d}" for d in dosages[:5])

        entries.append({
            "nome": f"Farmaco: {ingredient}",
            "tipo_contenuto": "procedure",
            "sezioni": sections,
            "nome_originale": ingredient,
        })

    return entries


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def run():
    print(f"[{datetime.now():%H:%M:%S}] Integrazione libri nel web JSON...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)
    voci = db["voci"]
    existing_norms = {norm(e.get("nome", "")) for e in voci}
    initial_count = len(voci)

    def add_entries(entries, source_label):
        added = 0
        for e in entries:
            nome_norm = norm(e["nome"])
            if nome_norm in existing_norms or len(nome_norm) < 4:
                continue
            # Build testo_completo
            parts = [f"[{k}]\n{v}" for k, v in e.get("sezioni", {}).items()]
            testo = "\n\n".join(parts)

            voci.append({
                "numero_pagina": 0,
                "nome": e["nome"],
                "tipo_contenuto": e["tipo_contenuto"],
                "testo_completo_originale": testo,
                "testo_completo": testo,
                "sezioni": e["sezioni"],
                "nome_originale": e.get("nome_originale", e["nome"]),
            })
            existing_norms.add(nome_norm)
            added += 1
        print(f"  [{source_label}] Aggiunte: {added}/{len(entries)}")
        return added

    total_added = 0

    # 1. Blackwell's Lab Tests
    print("\n1. Blackwell's Lab Tests & Diagnostic Procedures")
    lab_pages = load_all_pages("Blackwells-five-minute-veterinary-consult-Laboratory*_tradotto_it.json")
    if lab_pages:
        lab_entries = extract_lab_tests(lab_pages)
        print(f"   Entries estratte: {len(lab_entries)}")
        total_added += add_entries(lab_entries, "Lab Tests")
    else:
        print("   Nessun chunk tradotto trovato")

    # 2. WSAVA Dental Guidelines
    print("\n2. WSAVA Dental Guidelines")
    dental_pages = load_all_pages("J of Small Animal Practice*Dental*_tradotto_it.json")
    if dental_pages:
        dental = extract_guideline(dental_pages, "Linee guida WSAVA Odontoiatria (2020)")
        if dental:
            total_added += add_entries([dental], "WSAVA Dental")
    else:
        # Try raw file
        fn = "J of Small Animal Practice - 2020 - Niemiec - World Small Animal Veterinary Association Global Dental Guidelines.json"
        if os.path.exists(fn):
            with open(fn,'r',encoding='utf-8') as f:
                data = json.load(f)
            pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
            dental = extract_guideline(pages, "WSAVA Global Dental Guidelines (2020)")
            if dental:
                total_added += add_entries([dental], "WSAVA Dental (EN)")

    # 3. WSAVA Vaccination Guidelines
    print("\n3. WSAVA Vaccination Guidelines")
    fn = "JSAP-57-E1.json"
    if os.path.exists(fn):
        vacc_pages_t = load_all_pages("JSAP-57-E1*_tradotto_it.json")
        if vacc_pages_t:
            vacc = extract_guideline(vacc_pages_t, "Linee guida WSAVA Vaccinazione (2016)")
        else:
            with open(fn,'r',encoding='utf-8') as f:
                data = json.load(f)
            pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
            vacc = extract_guideline(pages, "WSAVA Vaccination Guidelines (2016)")
        if vacc:
            total_added += add_entries([vacc], "WSAVA Vaccination")

    # 4. WSAVA Nutrition
    print("\n4. WSAVA Nutrition Assessment")
    fn = "WSAVA-Nutrition-Assessment-Guidelines-2011-JSAP.json"
    if os.path.exists(fn):
        with open(fn,'r',encoding='utf-8') as f:
            data = json.load(f)
        pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
        nutr = extract_guideline(pages, "WSAVA Nutritional Assessment Guidelines (2011)")
        if nutr:
            total_added += add_entries([nutr], "WSAVA Nutrition")

    # 5. ACVIM Endoscopy/GI Guidelines
    print("\n5. ACVIM Endoscopy & GI Biopsy Guidelines")
    fn = "ACVIM-GI-Endoscopic-Biopsy-Guidelines-2010.json"  # rinominato (era WSAVA-Vaccination-guidelines-2024.json, mal nominato)
    if os.path.exists(fn):
        with open(fn,'r',encoding='utf-8') as f:
            data = json.load(f)
        title = data.get('metadata',{}).get('title','')
        if 'Endoscop' in title:
            pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
            endo = extract_guideline(pages, "ACVIM Linee guida Endoscopia e Biopsia GI")
            if endo:
                total_added += add_entries([endo], "ACVIM Endoscopy")

    fn2 = "Veterinary Internal Medicine - 2010 -  - Endoscopic  Biopsy  and Histopathologic Guidelines for the Evaluation of (2).json"
    if os.path.exists(fn2):
        with open(fn2,'r',encoding='utf-8') as f:
            data = json.load(f)
        pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
        endo2 = extract_guideline(pages, "ACVIM Endoscopic Biopsy & Histopathologic GI Guidelines (2010)")
        if endo2:
            total_added += add_entries([endo2], "ACVIM Endoscopy 2010")

    # 6. Small Animal Differential Diagnosis
    print("\n6. Small Animal Medical Differential Diagnosis")
    diff_pages = load_all_pages("Small Animal Medical Differential*_tradotto_it.json")
    if diff_pages:
        diff_entries = extract_diff_diagnosis(diff_pages)
        print(f"   Entries estratte: {len(diff_entries)}")
        # Only add meaningful ones (>200 char body)
        good_diff = [e for e in diff_entries if len(str(e.get('sezioni',{}).get('DIAGNOSI_DIFFERENZIALE',''))) > 200]
        print(f"   Entries valide (>200 car): {len(good_diff)}")
        total_added += add_entries(good_diff, "Diff Diagnosis")
    else:
        fn = "Small Animal Medical Differential Diagnosis, 4th Edition.json"
        if os.path.exists(fn):
            with open(fn,'r',encoding='utf-8') as f:
                data = json.load(f)
            pages = [(p['pageNumber'], p.get('text',''), '') for p in data.get('pages',[]) if len(p.get('text',''))>50]
            diff_entries = extract_diff_diagnosis(pages)
            good_diff = [e for e in diff_entries if len(str(e.get('sezioni',{}).get('DIAGNOSI_DIFFERENZIALE',''))) > 200]
            print(f"   Entries EN valide: {len(good_diff)}")
            total_added += add_entries(good_diff, "Diff Diagnosis EN")

    # 7. Medicinali Veterinari IT
    print("\n7. Medicinali Veterinari IT")
    farmaci = extract_farmaci()
    print(f"   Principi attivi unici: {len(farmaci)}")
    # Only add ones with dosage info
    good_farmaci = [f for f in farmaci if "FARMACI_SCELTA" in f.get("sezioni", {})]
    print(f"   Con posologia: {len(good_farmaci)}")
    total_added += add_entries(good_farmaci, "Farmaci IT")

    # Update metadata
    db["metadata"]["totale_voci"] = len(voci)
    db["metadata"]["libri_integrati"] = total_added
    db["metadata"]["data_integrazione_libri"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    print(f"\n[{datetime.now():%H:%M:%S}] Salvataggio...")
    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\n{'='*50}")
    print(f"Voci prima: {initial_count}")
    print(f"Voci aggiunte: {total_added}")
    print(f"Voci totali: {len(voci)}")


if __name__ == "__main__":
    run()
