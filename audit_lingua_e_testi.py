#!/usr/bin/env python3
"""
Audit completo lingua e qualità testi:
1. Voci con nome in inglese (non tradotte)
2. Sezioni con contenuto in inglese
3. Testo incomprensibile/corrotto (OCR artifacts, caratteri strani)
4. Testo troncato (finisce a metà frase)
5. Contenuto troppo corto (< 50 car per sezione)
6. Duplicazione interna (stessa frase ripetuta)
7. Artefatti di formattazione (numeri pagina nel testo, header libro)
"""
import json, re, unicodedata, collections
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    return t

# Parole inglesi comuni che indicano testo non tradotto
EN_WORDS = {
    'the', 'and', 'with', 'for', 'from', 'that', 'this', 'have', 'been',
    'should', 'which', 'their', 'these', 'those', 'would', 'could',
    'treatment', 'disease', 'clinical', 'signs', 'diagnosis', 'patient',
    'management', 'therapy', 'associated', 'including', 'however',
    'although', 'because', 'following', 'common', 'severe', 'acute',
    'chronic', 'systemic', 'secondary', 'primary', 'usually', 'often',
    'typically', 'approximately', 'particularly', 'administration',
    'monitoring', 'complications', 'prognosis', 'etiology', 'pathophysiology',
}

# Parole italiane che confermano testo in italiano
IT_WORDS = {
    'del', 'della', 'delle', 'degli', 'nel', 'nella', 'nelle', 'con',
    'per', 'che', 'sono', 'essere', 'puo', 'possono', 'anche', 'questo',
    'questa', 'questi', 'queste', 'viene', 'vengono', 'deve', 'devono',
    'trattamento', 'malattia', 'segni', 'clinici', 'diagnosi', 'paziente',
    'terapia', 'farmaci', 'somministrare', 'monitorare', 'prognosi',
}

def detect_language(text, min_words=20):
    """Detect if text is primarily English or Italian. Returns 'en', 'it', or 'mixed'."""
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    if len(words) < min_words:
        return 'short'
    en_count = sum(1 for w in words if w in EN_WORDS)
    it_count = sum(1 for w in words if w in IT_WORDS)
    total = len(words)
    en_ratio = en_count / total
    it_ratio = it_count / total
    if en_ratio > 0.08 and en_ratio > it_ratio * 1.5:
        return 'en'
    if it_ratio > 0.05:
        return 'it'
    if en_ratio > 0.05:
        return 'mixed'
    return 'unknown'


def check_ocr_artifacts(text):
    """Check for common OCR/extraction artifacts."""
    issues = []
    # Excessive special characters
    special_ratio = len(re.findall(r'[^\w\s.,;:!?\-()\'"/°%€$£\n]', text)) / max(len(text), 1)
    if special_ratio > 0.05:
        issues.append('troppi_caratteri_speciali')
    # Lines of just numbers (page numbers)
    if re.search(r'^\d{1,4}\s*$', text, re.MULTILINE):
        issues.append('numeri_pagina')
    # Book headers in text
    if re.search(r'Blackwell.s Five.Minute|Textbook of Small Animal|Small Animal Critical', text):
        issues.append('header_libro')
    # Broken words (lots of single characters)
    single_chars = len(re.findall(r'\b[a-zA-Z]\b', text))
    if single_chars > len(text) * 0.03:
        issues.append('parole_spezzate')
    # Repeated phrases
    sentences = re.split(r'[.!?]\s+', text)
    if len(sentences) > 5:
        seen = set()
        repeats = 0
        for s in sentences:
            s_clean = s.strip()[:80]
            if s_clean in seen and len(s_clean) > 20:
                repeats += 1
            seen.add(s_clean)
        if repeats > 2:
            issues.append(f'frasi_ripetute({repeats})')
    return issues


def check_truncation(text):
    """Check if text appears truncated."""
    text = text.rstrip()
    if not text:
        return False
    # Ends mid-word or mid-sentence without punctuation
    last_char = text[-1]
    if last_char.isalpha() and len(text) > 100:
        # Check if it's just a word at the end or truly truncated
        last_word = text.split()[-1] if text.split() else ''
        if len(last_word) > 2 and last_word[-1].isalpha():
            return True
    if text.endswith('...') or text.endswith('[...'):
        return True  # Intentionally truncated (by us), not a problem
    return False


def run():
    print(f"[{datetime.now():%H:%M:%S}] Audit lingua e qualità testi")
    print("=" * 75)

    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        db = json.load(f)
    voci = db['voci']

    # ═══ 1. NOMI IN INGLESE ═══
    print("\n1. NOMI IN INGLESE")
    en_names = []
    for i, v in enumerate(voci):
        nome = v.get('nome', '')
        lang = detect_language(nome, min_words=3)
        if lang == 'en':
            en_names.append((i, nome[:70], v.get('tipo_contenuto', '')))
        elif not any(c in nome for c in 'àèéìòùÀÈÉÌÒÙ'):
            # No accented chars — might be English
            words = nome.lower().split()
            en_hits = sum(1 for w in words if w in EN_WORDS)
            if en_hits >= 2 and len(words) >= 3:
                en_names.append((i, nome[:70], v.get('tipo_contenuto', '')))

    print(f"   Voci con nome in inglese: {len(en_names)}")
    # Group by type
    by_type = collections.Counter(t for _, _, t in en_names)
    for t, c in by_type.most_common():
        print(f"     {t}: {c}")
    for i, nome, tipo in en_names[:20]:
        print(f"     [{i}] [{tipo}] {nome}")
    if len(en_names) > 20:
        print(f"     ... +{len(en_names)-20}")

    # ═══ 2. SEZIONI IN INGLESE ═══
    print("\n2. SEZIONI CON CONTENUTO IN INGLESE")
    en_sections = []
    for i, v in enumerate(voci):
        nome = v.get('nome', '')[:40]
        for sk, sv in v.get('sezioni', {}).items():
            text = str(sv)
            if len(text) < 50:
                continue
            lang = detect_language(text)
            if lang == 'en':
                en_sections.append((i, nome, sk, len(text), text[:100]))

    print(f"   Sezioni in inglese: {len(en_sections)}")
    for i, nome, sk, tl, sample in en_sections[:15]:
        print(f"     [{i}] {nome} / {sk} ({tl} car)")
        print(f"       → {sample}...")
    if len(en_sections) > 15:
        print(f"     ... +{len(en_sections)-15}")

    # ═══ 3. ARTEFATTI OCR/ESTRAZIONE ═══
    print("\n3. ARTEFATTI OCR/ESTRAZIONE")
    artifact_voci = []
    for i, v in enumerate(voci):
        nome = v.get('nome', '')[:50]
        all_text = ' '.join(str(sv) for sv in v.get('sezioni', {}).values())
        issues = check_ocr_artifacts(all_text)
        if issues:
            artifact_voci.append((i, nome, issues))

    print(f"   Voci con artefatti: {len(artifact_voci)}")
    issue_counts = collections.Counter()
    for _, _, issues in artifact_voci:
        for iss in issues:
            issue_counts[iss.split('(')[0]] += 1
    for iss, c in issue_counts.most_common():
        print(f"     {iss}: {c}")
    for i, nome, issues in artifact_voci[:10]:
        print(f"     [{i}] {nome}: {issues}")

    # ═══ 4. TESTO TRONCATO ═══
    print("\n4. SEZIONI TRONCATE")
    truncated = []
    for i, v in enumerate(voci):
        nome = v.get('nome', '')[:40]
        for sk, sv in v.get('sezioni', {}).items():
            text = str(sv).rstrip()
            if len(text) > 100 and check_truncation(text):
                if not text.endswith('...]'):  # skip our intentional truncations
                    truncated.append((i, nome, sk, text[-60:]))

    print(f"   Sezioni troncate: {len(truncated)}")
    for i, nome, sk, tail in truncated[:15]:
        print(f"     [{i}] {nome} / {sk}")
        print(f"       ...{tail}")

    # ═══ 5. CONTENUTO TROPPO CORTO ═══
    print("\n5. SEZIONI TROPPO CORTE (<30 car)")
    short_sections = []
    for i, v in enumerate(voci):
        nome = v.get('nome', '')[:40]
        for sk, sv in v.get('sezioni', {}).items():
            text = str(sv).strip()
            if 5 < len(text) < 30 and sk not in ('SINONIMI', 'ABBREVIAZIONI'):
                short_sections.append((i, nome, sk, text))

    print(f"   Sezioni molto corte: {len(short_sections)}")
    for i, nome, sk, text in short_sections[:15]:
        print(f"     [{i}] {nome} / {sk}: '{text}'")

    # ═══ 6. RIEPILOGO ═══
    print(f"\n{'='*75}")
    print(f"RIEPILOGO AUDIT LINGUA E TESTI")
    print(f"  Voci totali: {len(voci)}")
    print(f"  Nomi in inglese: {len(en_names)}")
    print(f"  Sezioni in inglese: {len(en_sections)}")
    print(f"  Voci con artefatti: {len(artifact_voci)}")
    print(f"  Sezioni troncate: {len(truncated)}")
    print(f"  Sezioni troppo corte: {len(short_sections)}")

    # Save detailed report
    report = {
        'en_names': [(i, n) for i, n, t in en_names],
        'en_sections': [(i, n, sk) for i, n, sk, tl, s in en_sections],
        'artifact_count': len(artifact_voci),
        'truncated_count': len(truncated),
        'short_count': len(short_sections),
    }
    return report


if __name__ == "__main__":
    run()
