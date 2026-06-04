#!/usr/bin/env python3
"""
Integra i due libri di pronto soccorso nel web JSON.
- Textbook of Small Animal Emergency Medicine (1428 pg)
- Small Animal Critical Care Medicine 3rd Ed (1293 pg)

Strategia: splitta per capitolo usando i numeri di capitolo e i titoli.
Aggiunge le voci come tipo "procedure" (emergenza).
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


def load_all_pages(pattern):
    pages = []
    for fn in sorted(glob.glob(pattern)):
        with open(fn, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for p in data.get('pages', []):
            text = p.get('text', '').strip()
            if len(text) > 50:
                pages.append((p.get('pageNumber', 0), text))
    pages.sort()
    return pages


def extract_chapters_by_number(pages, skip_pages=30, max_page=9999):
    """
    Split pages into chapters by detecting chapter number patterns.
    Pattern: a line starting with a number (chapter#) followed by title.
    """
    # Build page texts
    page_texts = {}
    for pg, text in pages:
        if pg < skip_pages or pg > max_page:
            continue
        page_texts[pg] = text

    # Detect chapter starts: look for pages where a chapter number appears prominently
    # Common pattern: "CHAPTER_NUMBER\nTitle\nAuthors"
    # or just "NUMBER\nTitle" at the start of a page
    chapters = []
    current_chapter = None
    current_pages = []

    for pg in sorted(page_texts.keys()):
        text = page_texts[pg]
        lines = text.split('\n')

        # Check if this page starts a new chapter
        # Look for a standalone number near the top (chapter number)
        new_chapter = None
        for i, line in enumerate(lines[:8]):
            stripped = line.strip()
            # Match chapter number (1-300)
            if re.match(r'^(\d{1,3})$', stripped):
                chapter_num = int(stripped)
                if 1 <= chapter_num <= 300:
                    # Next non-empty line should be the title
                    title = ""
                    for j in range(i+1, min(i+5, len(lines))):
                        candidate = lines[j].strip()
                        if candidate and len(candidate) > 3 and not candidate.isdigit():
                            title = candidate
                            break
                    if title and len(title) > 5 and len(title) < 120:
                        new_chapter = (chapter_num, title)
                        break

        if new_chapter:
            # Save previous chapter
            if current_chapter and current_pages:
                full_text = '\n\n'.join(page_texts.get(p, '') for p in current_pages)
                if len(full_text) > 200:
                    chapters.append((current_chapter, full_text))
            current_chapter = new_chapter
            current_pages = [pg]
        elif current_chapter:
            current_pages.append(pg)

    # Save last chapter
    if current_chapter and current_pages:
        full_text = '\n\n'.join(page_texts.get(p, '') for p in current_pages)
        if len(full_text) > 200:
            chapters.append((current_chapter, full_text))

    return chapters


SECTION_PATTERNS = [
    (r'(?:^|\n)\s*Introduction\s*\n', 'DEFINIZIONE'),
    (r'(?:^|\n)\s*Presentation\s*\n', 'SEGNI_CLINICI'),
    (r'(?:^|\n)\s*Clinical (?:Signs|Presentation)\s*\n', 'SEGNI_CLINICI'),
    (r'(?:^|\n)\s*Signalment\s*\n', 'SEGNALAZIONE'),
    (r'(?:^|\n)\s*History\s*\n', 'ANAMNESI'),
    (r'(?:^|\n)\s*Diagnosis\s*\n', 'PROCEDURE_DIAGNOSTICHE'),
    (r'(?:^|\n)\s*Diagnostic (?:Tests|Evaluation|Approach|Workup)\s*\n', 'PROCEDURE_DIAGNOSTICHE'),
    (r'(?:^|\n)\s*Laboratory (?:Findings|Tests)\s*\n', 'ESAMI_EMATOCHIMICI_URINE'),
    (r'(?:^|\n)\s*Imaging\s*\n', 'DIAGNOSTICA_IMMAGINI'),
    (r'(?:^|\n)\s*Treatment\s*\n', 'FARMACI_SCELTA'),
    (r'(?:^|\n)\s*Therapy\s*\n', 'FARMACI_SCELTA'),
    (r'(?:^|\n)\s*Management\s*\n', 'ASSISTENZA_SANITARIA'),
    (r'(?:^|\n)\s*Emergency (?:Treatment|Management|Therapy)\s*\n', 'FARMACI_SCELTA'),
    (r'(?:^|\n)\s*Medical (?:Management|Treatment|Therapy)\s*\n', 'FARMACI_SCELTA'),
    (r'(?:^|\n)\s*Surgical (?:Management|Treatment)\s*\n', 'CONSIDERAZIONI_CHIRURGICHE'),
    (r'(?:^|\n)\s*Prognosis\s*\n', 'PROGNOSI'),
    (r'(?:^|\n)\s*Outcome\s*\n', 'PROGNOSI'),
    (r'(?:^|\n)\s*Monitoring\s*\n', 'MONITORAGGIO_PAZIENTE'),
    (r'(?:^|\n)\s*Complications\s*\n', 'POSSIBILI_COMPLICAZIONI'),
    (r'(?:^|\n)\s*Differential Diagnosis\s*\n', 'DIAGNOSI_DIFFERENZIALE'),
    (r'(?:^|\n)\s*Etiology\s*\n', 'CAUSA'),
    (r'(?:^|\n)\s*Pathophysiology\s*\n', 'FISIOPATOLOGIA'),
    (r'(?:^|\n)\s*Prevention\s*\n', 'PREVENZIONE'),
    (r'(?:^|\n)\s*Fluid Therapy\s*\n', 'ASSISTENZA_INFERMIERISTICA'),
    (r'(?:^|\n)\s*Nutrition(?:al)?\s*\n', 'DIETA'),
    (r'(?:^|\n)\s*References\s*\n', 'BIBLIOGRAFIA'),
]


def parse_chapter_sections(text):
    """Parse chapter text into named sections."""
    sections = {}
    current_section = "DEFINIZIONE"
    current_text = []

    for pattern, section_name in SECTION_PATTERNS:
        # Find all matches and split
        pass

    # Simple approach: scan line by line
    for line in text.split('\n'):
        stripped = line.strip()
        matched = False
        for pattern, section_name in SECTION_PATTERNS:
            if re.match(pattern.lstrip(r'(?:^|\n)').strip(), '\n' + stripped + '\n'):
                if current_text:
                    content = '\n'.join(current_text).strip()
                    if content and len(content) > 20:
                        if current_section in sections:
                            sections[current_section] += '\n' + content
                        else:
                            sections[current_section] = content
                current_section = section_name
                current_text = []
                matched = True
                break
        if not matched and stripped:
            current_text.append(stripped)

    # Save last section
    if current_text:
        content = '\n'.join(current_text).strip()
        if content and len(content) > 20:
            if current_section in sections:
                sections[current_section] += '\n' + content
            else:
                sections[current_section] = content

    # Remove bibliography (usually very long and not useful)
    sections.pop('BIBLIOGRAFIA', None)

    # Cap section length
    for k in sections:
        if len(sections[k]) > 8000:
            sections[k] = sections[k][:8000] + '...'

    return sections


def process_book(pages, book_label, skip_pages, max_page):
    """Process a single emergency book into entries."""
    chapters = extract_chapters_by_number(pages, skip_pages, max_page)
    print(f"  Capitoli trovati: {len(chapters)}")

    entries = []
    for (chapter_num, title), text in chapters:
        # Clean title
        title = re.sub(r'\s+', ' ', title).strip()
        # Skip very short chapters (< 500 chars, probably just headers)
        if len(text) < 500:
            continue

        sections = parse_chapter_sections(text)
        if not sections:
            # Use whole text as DEFINIZIONE
            sections = {"DEFINIZIONE": text[:8000]}

        # Ensure we have species keywords
        text_lower = text.lower()
        has_dog = bool(re.search(r'\b(dog|canine|puppy)\b', text_lower))
        has_cat = bool(re.search(r'\b(cat|feline|kitten)\b', text_lower))
        species_note = ""
        if has_dog and has_cat:
            species_note = "Applicabile a cani e gatti. "
        elif has_dog:
            species_note = "Applicabile a cani. "
        elif has_cat:
            species_note = "Applicabile a gatti. "

        if "DEFINIZIONE" in sections:
            sections["DEFINIZIONE"] = species_note + sections["DEFINIZIONE"]
        else:
            first_key = next(iter(sections))
            sections[first_key] = species_note + sections[first_key]

        nome = f"[EM] {title}"
        entries.append({
            "nome": nome,
            "tipo_contenuto": "procedure",
            "nome_originale": f"Ch.{chapter_num}: {title} ({book_label})",
            "sezioni": sections,
        })

    return entries


def run():
    print(f"[{datetime.now():%H:%M:%S}] Integrazione libri emergenza...")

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

    # 1. Textbook of Small Animal Emergency Medicine
    print("\n1. Textbook of Small Animal Emergency Medicine")
    em_pages = load_all_pages("Textbook of Small Animal Emergency Medicine_chunk_*.json")
    if em_pages:
        em_entries = process_book(em_pages, "EM Textbook", skip_pages=35, max_page=1400)
        total += add_entries(em_entries, "Emergency Medicine")

    # 2. Small Animal Critical Care Medicine 3rd Ed
    print("\n2. Small Animal Critical Care Medicine 3rd Ed")
    cc_pages = load_all_pages("Small Animal Critical Care Medicine, 3rd Edition_chunk_*.json")
    if cc_pages:
        cc_entries = process_book(cc_pages, "Critical Care 3rd", skip_pages=40, max_page=1260)
        total += add_entries(cc_entries, "Critical Care")

    db["metadata"]["totale_voci"] = len(voci)
    db["metadata"]["libri_emergenza_integrati"] = total
    db["metadata"]["data_integrazione_emergenza"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\n{'='*50}")
    print(f"Voci prima: {initial}")
    print(f"Voci emergenza aggiunte: {total}")
    print(f"Voci totali: {len(voci)}")


if __name__ == "__main__":
    run()
