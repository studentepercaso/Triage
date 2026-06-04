#!/usr/bin/env python3
"""
Round 2: Integra Differential Diagnosis + Farmaci Veterinari IT.
"""
import json, re, unicodedata, glob
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def extract_diff_diagnosis():
    """Extract differential diagnosis entries from the Small Animal DD book."""
    # Load translated pages
    all_pages = []
    for fn in sorted(glob.glob('Small Animal Medical Differential*_tradotto_it.json')):
        with open(fn, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for p in data.get('pages', []):
            text = p.get('text', '').strip()
            if len(text) > 50:
                all_pages.append((p.get('pageNumber', 0), text))
    all_pages.sort()

    if not all_pages:
        return []

    # Build full text
    full_text = '\n\n'.join(text for pg, text in all_pages if 22 <= pg <= 320)

    known_signs = [
        'Distensione addominale', 'Versamento addominale e ascite', 'Aborto',
        'Dolore addominale acuto', 'Comportamento aggressivo',
        'Alopecia', 'Anoressia', 'Anuria e oliguria', 'Ansia e fobie',
        'Ascite', 'Atassia e incoordinazione', 'Bradicardia',
        'Cachessia e atrofia muscolare', 'Collasso', 'Costipazione',
        'Tosse', 'Diarrea', 'Dispnea', 'Disuria',
        'Epistassi', 'Febbre', 'Alitosi', 'Inclinazione della testa',
        'Ematemesi', 'Ematochezia', 'Ematuria', 'Emorragia prolungata',
        'Ipertermia', 'Ipotermia', 'Ittero',
        'Incontinenza urinaria', 'Incontinenza fecale',
        'Zoppia', 'Linfoadenopatia', 'Melena', 'Nistagmo',
        'Polidipsia e poliuria', 'Prurito', 'Convulsioni',
        'Starnuti e secrezione nasale', 'Sincope', 'Tachicardia',
        'Tremore', 'Vomito', 'Debolezza', 'Perdita di peso',
    ]

    entries = []
    full_norm = norm(full_text)

    for i, sign in enumerate(known_signs):
        sign_norm = norm(sign)
        idx = full_norm.find(sign_norm)
        if idx < 0:
            continue

        # Find end: next sign or +3000 chars
        end = len(full_text)
        for next_sign in known_signs[i+1:]:
            next_norm = norm(next_sign)
            next_idx = full_norm.find(next_norm, idx + len(sign_norm) + 50)
            if next_idx > 0:
                end = next_idx
                break

        # Extract content
        content = full_text[idx:min(idx + 4000, end)].strip()
        # Remove the sign name from the beginning
        content = content[len(sign):].strip()

        if len(content) < 100:
            continue

        entries.append({
            "nome": f"Diagnosi differenziale: {sign}",
            "tipo_contenuto": "procedure",
            "nome_originale": f"Differential Diagnosis: {sign}",
            "sezioni": {
                "DEFINIZIONE": f"Diagnosi differenziali per il segno clinico: {sign}. Fonte: Small Animal Medical Differential Diagnosis, 4th Edition.",
                "DIAGNOSI_DIFFERENZIALE": content[:4000],
            },
        })

    return entries


def extract_farmaci():
    """Extract unique veterinary drugs grouped by active ingredient."""
    with open('medicinali_veterinari_it.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Group by active ingredient (cleaned)
    by_ingredient = {}
    for item in data:
        raw = item.get('principio_attivo', '')
        if not raw or len(raw) < 3:
            continue
        # Clean: "CLORTETRACICLINA - 200 GRAMMO (I)" → "CLORTETRACICLINA"
        clean = re.sub(r'\s*[-–]\s*\d.*$', '', str(raw)).strip()
        clean = re.sub(r'\s*\(.*\)\s*$', '', clean).strip()
        clean = clean.title()
        if len(clean) < 3 or len(clean) > 60:
            continue
        by_ingredient.setdefault(clean, []).append(item)

    entries = []
    for ingredient, products in sorted(by_ingredient.items()):
        # Collect species
        species = set()
        brands = set()
        atc_codes = set()
        confezioni = []
        prescriptions = set()

        for p in products:
            sp = str(p.get('specie', '')).strip()
            if sp and sp != '-':
                for s in sp.split(','):
                    s = s.strip()
                    if s:
                        species.add(s)
            brand = str(p.get('medicinale_veterinario', '')).strip()
            if brand:
                brands.add(brand)
            atc = str(p.get('atc_vet', '')).strip()
            if atc and atc != '-':
                atc_codes.add(atc)
            conf = str(p.get('descrizione_confezione', '')).strip()
            if conf:
                confezioni.append(conf)
            rx = str(p.get('modalita_prescrizione', '')).strip()
            if rx and rx != '-':
                prescriptions.add(rx)

        # Build entry
        sections = {
            "DEFINIZIONE": f"Principio attivo veterinario: {ingredient}. Farmaco registrato in Italia per uso veterinario.",
        }
        if species:
            sp_text = ", ".join(sorted(species)[:10])
            sections["SEGNALAZIONE"] = f"Specie di destinazione: {sp_text}."
            # Add species keywords for search
            if any(s.lower() in ['cani', 'cane', 'canini'] for s in species):
                sections["DEFINIZIONE"] += " Applicabile a cani."
            if any(s.lower() in ['gatti', 'gatto', 'felini'] for s in species):
                sections["DEFINIZIONE"] += " Applicabile a gatti."
        if brands:
            sections["VARIE"] = "Nomi commerciali: " + ", ".join(sorted(brands)[:15]) + "."
        if atc_codes:
            sections["ABBREVIAZIONI"] = "Codici ATC-Vet: " + ", ".join(sorted(atc_codes)[:5]) + "."
        if prescriptions:
            sections["PRECAUZIONI"] = "Modalita prescrizione: " + ", ".join(sorted(prescriptions)) + "."
        if confezioni:
            sections["FARMACI_SCELTA"] = "Confezioni disponibili:\n" + "\n".join(f"• {c}" for c in sorted(set(confezioni))[:10])

        entries.append({
            "nome": f"Farmaco: {ingredient}",
            "tipo_contenuto": "procedure",
            "nome_originale": ingredient,
            "sezioni": sections,
        })

    return entries


def run():
    print(f"[{datetime.now():%H:%M:%S}] Integrazione round 2...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)
    voci = db["voci"]
    existing_norms = {norm(e.get("nome", "")) for e in voci}
    initial = len(voci)

    def add_entries(entries, label):
        added = 0
        for e in entries:
            nn = norm(e["nome"])
            if nn in existing_norms or len(nn) < 4:
                continue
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
            existing_norms.add(nn)
            added += 1
        print(f"  [{label}] Aggiunte: {added}/{len(entries)}")
        return added

    total = 0

    # 1. Differential Diagnosis
    print("\n1. Small Animal Differential Diagnosis")
    dd = extract_diff_diagnosis()
    print(f"   Entries estratte: {len(dd)}")
    total += add_entries(dd, "Diff Diagnosis")

    # 2. Farmaci
    print("\n2. Medicinali Veterinari IT")
    farmaci = extract_farmaci()
    print(f"   Principi attivi: {len(farmaci)}")
    total += add_entries(farmaci, "Farmaci IT")

    db["metadata"]["totale_voci"] = len(voci)
    db["metadata"]["integrazione_round2"] = total

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\nVoci prima: {initial}, Aggiunte: {total}, Totale: {len(voci)}")


if __name__ == "__main__":
    run()
