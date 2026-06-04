#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 1 - Fonti orfane & catalogo.
- Aggiunge al fonti_catalogo le 5 fonti locali referenziate ma assenti.
- Converte le 4 voci con FONTI_ESTERNE solo-testo in array strutturato.
- Asserisce l'invariante: ogni fonti_esterne[].fonte_id esiste in fonti_catalogo.
Lavora in place sul dataset canonico (backup gia presente).
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

# 5 voci di catalogo per gli id orfani (verificati sui dati reali)
NEW_CATALOG = [
    {
        "id": "guidelines_for_the_vaccination_of_dogs_and_cats",
        "titolo": "WSAVA Vaccination Guidelines (2016)",
        "categoria": "vaccinazioni",
        "files": ["JSAP-57-E1.json"],
        "anno": 2016,
        "source_kind": "file",
        "note": "WSAVA Vaccination Guidelines Group (VGG), JSAP 57:E1, 2016. Storico (vedi WSAVA Vaccination 2024).",
    },
    {
        "id": "world_small_animal_veterinary_association_global_dental_guidelines",
        "titolo": "WSAVA Global Dental Guidelines (2020)",
        "categoria": "odontoiatria",
        "files": ["J of Small Animal Practice - 2020 - Niemiec - World Small Animal Veterinary Association Global Dental Guidelines.json"],
        "anno": 2020,
        "source_kind": "file",
        "note": "Niemiec et al., WSAVA Global Dental Guidelines, JSAP 2020.",
    },
    {
        "id": "endoscopic_biopsy_and_histopathologic_guidelines_for_the_evaluation_of_gastroint",
        "titolo": "ACVIM/WSAVA GI Endoscopic, Biopsy & Histopathology Guidelines (2010)",
        "categoria": "endoscopia/biopsia",
        "files": ["Veterinary Internal Medicine - 2010 -  - Endoscopic  Biopsy  and Histopathologic Guidelines for the Evaluation of (2).json"],
        "anno": 2010,
        "source_kind": "file",
        "note": "WSAVA International GI Standardization Group, J Vet Intern Med 2010;24:10-26.",
    },
    {
        "id": "nutritional_assessment_guidelines",
        "titolo": "WSAVA Nutritional Assessment Guidelines (2011)",
        "categoria": "nutrizione",
        "files": ["WSAVA-Nutrition-Assessment-Guidelines-2011-JSAP.json"],
        "anno": 2011,
        "source_kind": "file",
        "note": "WSAVA Nutritional Assessment Guidelines Task Force, JSAP 2011.",
    },
    {
        "id": "book_1_indb",
        "titolo": "Veterinary Clinical Pathology and Laboratory Diagnosis",
        "categoria": "laboratorio/diagnostica",
        "files": ["Veterinary Clinical Pathology and Laboratory Diagnosis.json"],
        "source_kind": "file",
        "note": "Metadato PDF interno errato ('Book 1.indb'); id legacy mantenuto per non rompere i riferimenti esistenti.",
    },
]

# mapping per le 4 voci con FONTI_ESTERNE solo-testo
TEXT_REF_MAP = [
    ("vaccination of dogs and cats", "guidelines_for_the_vaccination_of_dogs_and_cats", "WSAVA Vaccination Guidelines (2016)", "vaccinazioni"),
    ("endoscopic", "endoscopic_biopsy_and_histopathologic_guidelines_for_the_evaluation_of_gastroint", "ACVIM/WSAVA GI Endoscopic, Biopsy & Histopathology Guidelines (2010)", "endoscopia/biopsia"),
    ("differential diagnosis", "small_animal_medical_differential_diagnosis_4th_edition_vet_ebooks_com", "Small Animal Medical Differential Diagnosis, 4th Edition", "generico"),
]


def parse_pages(text):
    m = re.search(r"pag\.?\s*([0-9,\s]+)", text)
    if not m:
        return []
    return [int(x) for x in re.findall(r"\d+", m.group(1))]


def parse_termini(text):
    m = re.search(r"termini:\s*(.+)$", text)
    if not m:
        return []
    return [t.strip() for t in re.split(r"[,;]", m.group(1)) if t.strip()]


def main():
    d = json.load(open(DB, encoding="utf-8"))
    cat = d.get("fonti_catalogo", [])
    cat_ids = {str(c.get("id")) for c in cat}

    # 1) aggiungi le 5 voci di catalogo mancanti
    added = []
    for entry in NEW_CATALOG:
        if entry["id"] not in cat_ids:
            cat.append(entry)
            cat_ids.add(entry["id"])
            added.append(entry["id"])
    d["fonti_catalogo"] = cat
    print("Catalogo: aggiunte", len(added), "voci ->", added)

    # 2) converti le 4 voci FONTI_ESTERNE solo-testo in array strutturato
    conv = 0
    for v in d["voci"]:
        sez = v.get("sezioni") or {}
        fe_text = sez.get("FONTI_ESTERNE")
        if fe_text and not v.get("fonti_esterne"):
            low = fe_text.lower()
            matched = None
            for needle, fid, titolo, categoria in TEXT_REF_MAP:
                if needle in low:
                    matched = (fid, titolo, categoria)
                    break
            if not matched:
                print("  [WARN] non mappata:", v.get("nome"), "|", fe_text[:80])
                continue
            fid, titolo, categoria = matched
            v["fonti_esterne"] = [{
                "fonte_id": fid,
                "titolo": titolo,
                "categoria": categoria,
                "pagine": parse_pages(fe_text),
                "termini": parse_termini(fe_text),
                "source_kind": "file",
            }]
            conv += 1
    print("FONTI_ESTERNE solo-testo convertite in array:", conv)

    # 3) invariante: ogni fonte_id usato deve esistere a catalogo
    used = set()
    for v in d["voci"]:
        for f in (v.get("fonti_esterne") or []):
            if isinstance(f, dict) and f.get("fonte_id"):
                used.add(f["fonte_id"])
    orphans = sorted(used - cat_ids)
    print("catalogo totale:", len(cat), "| fonte_id usati:", len(used), "| ORFANI:", orphans)
    assert not orphans, f"Ancora orfani: {orphans}"

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 1 completata. 0 orfani.")


if __name__ == "__main__":
    main()
