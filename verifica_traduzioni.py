#!/usr/bin/env python3
"""
Verifica qualità delle traduzioni [EM]:
1. Controlla che i dosaggi siano rimasti intatti (mg/kg, mL, ecc.)
2. Controlla che le sigle mediche siano corrette
3. Controlla che non ci siano frasi in inglese residue
4. Controlla che il testo sia comprensibile (non traduzione assurda)
5. Segnala problemi specifici
"""
import json, re, collections
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

EN_WORDS = {'the','and','with','for','from','that','this','have','been',
            'should','which','their','these','would','could','treatment',
            'disease','clinical','signs','diagnosis','patient','management',
            'therapy','associated','including','however','although','because',
            'following','common','severe'}

IT_WORDS = {'del','della','delle','degli','nel','nella','con','per','che',
            'sono','essere','puo','possono','anche','viene','deve',
            'trattamento','malattia','segni','clinici','diagnosi','paziente'}


def check_dosages(text):
    """Verify dosages are intact in translated text."""
    issues = []
    # Check common dosage patterns
    dosages = re.findall(r'(\d+[\.,]?\d*)\s*(?:mg|µg|mcg|mL|mEq|IU|UI|g|kg)/(?:kg|m2|mL|L|min|h)', text)
    # Check for garbled dosages (numbers followed by wrong units)
    garbled = re.findall(r'(\d+)\s*(?:milligrammi|grammi|chilogrammi|millilitri)\s*/\s*(?:kg|m2)', text)
    if garbled:
        issues.append(f"unita_tradotte({len(garbled)})")
    # Check for "mg / kg" with extra spaces (translation artifact)
    spaced = re.findall(r'mg\s+/\s+kg|µg\s+/\s+kg|mL\s+/\s+kg', text)
    if spaced:
        issues.append(f"spazi_unita({len(spaced)})")
    return issues


def check_acronyms(text):
    """Verify medical acronyms weren't altered."""
    issues = []
    # Check common acronyms that should NOT be translated
    bad_translations = [
        (r'\bcpr\b', 'CPR tradotto in minuscolo'),
        (r'\bRCP\b', 'CPR tradotto come RCP'),
        (r'\bIVM\b', 'IV tradotto come IVM'),
        (r'\bCID\b', 'DIC tradotto come CID'),
    ]
    for pattern, issue in bad_translations:
        if re.search(pattern, text):
            issues.append(issue)
    return issues


def check_residual_english(text):
    """Check for residual English in translated text."""
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    if len(words) < 15:
        return 0.0
    en_count = sum(1 for w in words if w in EN_WORDS)
    return en_count / len(words)


def check_translation_artifacts(text):
    """Check for common translation artifacts."""
    issues = []
    # "Il" before English words (partial translation)
    if re.search(r'\bil\s+(patient|treatment|disease)\b', text.lower()):
        issues.append('traduzione_parziale')
    # Parentheses with translation inside
    if re.search(r'\([A-Z][a-z]+ [a-z]+ [a-z]+\)', text):
        pass  # Can be normal medical terms
    # Garbled medical terms
    garbled_terms = [
        (r'\bsangue\s+di\s+tipo\b', 'blood type tradotto letteralmente'),
        (r'\btasso\s+di\s+cuore\b', 'heart rate tradotto letteralmente'),
        (r'\bpressione\s+del\s+sangue\b', 'blood pressure tradotto letteralmente'),
    ]
    for pattern, issue in garbled_terms:
        if re.search(pattern, text.lower()):
            issues.append(issue)
    return issues


def run():
    print(f"[{datetime.now():%H:%M:%S}] Verifica qualità traduzioni [EM]")
    print("=" * 75)

    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        voci = json.load(f)['voci']

    em_voci = [(i, v) for i, v in enumerate(voci) if v.get('nome', '').startswith('[EM]')]
    em_en = [(i, v) for i, v in em_voci if '[EN]' in v.get('nome', '')]
    em_it = [(i, v) for i, v in em_voci if '[EN]' not in v.get('nome', '')]

    print(f"  Voci [EM] totali: {len(em_voci)}")
    print(f"  Già tradotte ([EM] senza [EN]): {len(em_it)}")
    print(f"  Ancora in inglese ([EM][EN]): {len(em_en)}")

    # Check translated entries
    print(f"\n--- Verifica voci tradotte ({len(em_it)}) ---")
    issues_summary = collections.Counter()
    problem_voci = []

    for idx, v in em_it:
        nome = v.get('nome', '')
        all_text = ' '.join(str(sv) for sv in v.get('sezioni', {}).values())
        problems = []

        # 1. Dosages
        dose_issues = check_dosages(all_text)
        if dose_issues:
            problems.extend(dose_issues)

        # 2. Acronyms
        acro_issues = check_acronyms(all_text)
        if acro_issues:
            problems.extend(acro_issues)

        # 3. Residual English
        en_ratio = check_residual_english(all_text)
        if en_ratio > 0.10:
            problems.append(f'inglese_residuo({en_ratio:.0%})')

        # 4. Translation artifacts
        artifact_issues = check_translation_artifacts(all_text)
        if artifact_issues:
            problems.extend(artifact_issues)

        # 5. Check name is in Italian
        name_words = re.findall(r'\b[a-z]{3,}\b', nome.lower())
        name_en = sum(1 for w in name_words if w in EN_WORDS)
        if name_en >= 2 and len(name_words) >= 3:
            problems.append('nome_inglese')

        if problems:
            problem_voci.append((idx, nome[:50], problems))
            for p in problems:
                issues_summary[p.split('(')[0]] += 1

    print(f"  Voci con problemi: {len(problem_voci)}/{len(em_it)}")
    print(f"  Tipi di problemi:")
    for issue, count in issues_summary.most_common():
        print(f"    {issue}: {count}")
    print(f"\n  Campione voci problematiche:")
    for idx, nome, problems in problem_voci[:15]:
        print(f"    [{idx}] {nome}: {problems}")

    # Check a sample of translations for quality
    print(f"\n--- Campione traduzioni (prime 5 voci [EM]) ---")
    for idx, v in em_it[:5]:
        nome = v.get('nome', '')
        sez = v.get('sezioni', {})
        first_key = next(iter(sez), None)
        first_text = str(sez.get(first_key, ''))[:200] if first_key else ''
        print(f"\n  [{idx}] {nome}")
        print(f"    [{first_key}] {first_text}...")

    # Also check [EM][EN] entries still pending
    if em_en:
        print(f"\n--- Voci ancora da tradurre ([EM][EN]): {len(em_en)} ---")
        for idx, v in em_en[:5]:
            print(f"  [{idx}] {v.get('nome', '')[:60]}")

    print(f"\n{'='*75}")
    print(f"RIEPILOGO:")
    print(f"  Tradotte e verificate: {len(em_it)}")
    print(f"  Con problemi: {len(problem_voci)} ({round(100*len(problem_voci)/max(len(em_it),1))}%)")
    print(f"  Ancora in inglese: {len(em_en)}")


if __name__ == "__main__":
    run()
