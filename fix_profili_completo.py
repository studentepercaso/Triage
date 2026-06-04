#!/usr/bin/env python3
"""
Fix sistematico su TUTTI i 677 profili triage:
1. Per ogni patologia, legge SEGNI_CLINICI dal web JSON
2. Estrae i token sintomo dal testo
3. Confronta con i token nel profilo triage
4. Aggiunge i token mancanti
5. Raccoglie tutti i token per aggiornare CLINICAL_QUESTION_MAP
"""
import json, re, unicodedata, ast, collections
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
PROFILES = "triage_profili_patologie_v7.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

# Mappa completa: pattern nel testo → token canonico per il triage
SYMPTOM_TOKEN_EXTRACTION = [
    # GI
    (r'\bvomit[oia]\b', 'vomito'),
    (r'\bdiarr[ei]a\b', 'diarrea'),
    (r'\bmelena\b', 'melena'),
    (r'\bematemesi\b', 'ematemesi'),
    (r'\bematochezia\b', 'ematochezia'),
    (r'\banoressia\b', 'anoressia'),
    (r'\binappetenza\b', 'anoressia'),
    (r'\bpolifagia\b', 'polifagia'),
    (r'\btenesmo\b', 'tenesmo'),
    (r'\brigurgito\b', 'rigurgito'),
    (r'\bscialorrea\b', 'scialorrea'),
    (r'\bsalivazione\b', 'salivazione'),
    (r'\bptialismo\b', 'ptialismo'),
    (r'\bdisfagia\b', 'disfagia'),
    (r'\bdistensione addominale\b', 'distensione_addominale'),
    (r'\bdolore addominale\b', 'dolore_addominale'),
    (r'\bcostipazione\b', 'costipazione'),
    (r'\bstipsi\b', 'costipazione'),
    (r'\bnausea\b', 'nausea'),
    (r'\bileus\b', 'ileo'),
    (r'\bflatulenza\b', 'flatulenza'),
    # Respiratorio
    (r'\btosse\b', 'tosse'),
    (r'\bdispnea\b', 'dispnea'),
    (r'\btachipnea\b', 'tachipnea'),
    (r'\bstarnuti\b', 'starnuti'),
    (r'\bcianosi\b', 'cianosi'),
    (r'\bstridore\b', 'stridore'),
    (r'\bortopnea\b', 'ortopnea'),
    (r'\bscolo nasale\b', 'scolo_nasale'),
    (r'\brinorrea\b', 'scolo_nasale'),
    (r'\bapnea\b', 'apnea'),
    (r'\bemottisi\b', 'emottisi'),
    # Cardiaco
    (r'\btachicardia\b', 'tachicardia'),
    (r'\bbradicardia\b', 'bradicardia'),
    (r'\bsoffio\b', 'soffio'),
    (r'\bsoffio cardiaco\b', 'soffio'),
    (r'\baritmia\b', 'aritmia'),
    (r'\bsincope\b', 'sincope'),
    (r'\bascite\b', 'ascite'),
    (r'\bedema\b', 'edema'),
    (r'\bipotensione\b', 'ipotensione'),
    (r'\bipertensione\b', 'ipertensione'),
    (r'\bversamento pericardico\b', 'versamento_pericardico'),
    (r'\bversamento pleurico\b', 'versamento_pleurico'),
    (r'\bversamento addominale\b', 'ascite'),
    (r'\bversamento\b', 'versamento'),
    # Urinario
    (r'\bpoliuria\b', 'poliuria'),
    (r'\bpolidipsia\b', 'polidipsia'),
    (r'\bdisuria\b', 'disuria'),
    (r'\bstranguria\b', 'stranguria'),
    (r'\bpollachiuria\b', 'pollachiuria'),
    (r'\bematuria\b', 'ematuria'),
    (r'\banuria\b', 'anuria'),
    (r'\boliguria\b', 'oliguria'),
    (r'\bincontinenza urinaria\b', 'incontinenza_urinaria'),
    (r'\bperiuria\b', 'periuria'),
    (r'\bproteinuria\b', 'proteinuria'),
    # Neurologico
    (r'\bconvulsion[ei]\b', 'convulsioni'),
    (r'\bcrisi convulsiv[ae]\b', 'convulsioni'),
    (r'\batass[iy]a\b', 'atassia'),
    (r'\bparesi\b', 'paresi'),
    (r'\bparalisi\b', 'paralisi'),
    (r'\btremor[ei]\b', 'tremori'),
    (r'\bnistagmo\b', 'nistagmo'),
    (r'\bhead tilt\b', 'head_tilt'),
    (r'\binclinazione della testa\b', 'head_tilt'),
    (r'\bmidriasi\b', 'midriasi'),
    (r'\bmiosi\b', 'miosi'),
    (r'\bcecit\w\b', 'cecita'),
    (r'\bdisorientamento\b', 'disorientamento'),
    (r'\bstupor\w?\b', 'stupore'),
    (r'\bcoma\b', 'coma'),
    (r'\btetraparesi\b', 'tetraparesi'),
    (r'\bparaparesi\b', 'paraparesi'),
    (r'\bdeficit propriocett\w+\b', 'deficit_propriocettivo'),
    # Generale
    (r'\bletargia\b', 'letargia'),
    (r'\babbattimento\b', 'letargia'),
    (r'\bdepression[ei]\b', 'depressione'),
    (r'\bfebbre\b', 'febbre'),
    (r'\bipertermia\b', 'ipertermia'),
    (r'\bipotermia\b', 'ipotermia'),
    (r'\bperdita di peso\b', 'perdita_peso'),
    (r'\bdimagrimento\b', 'perdita_peso'),
    (r'\bcachessia\b', 'cachessia'),
    (r'\bdisidratazione\b', 'disidratazione'),
    (r'\bdebolezza\b', 'debolezza'),
    (r'\bcollasso\b', 'collasso'),
    (r'\bshock\b', 'shock'),
    (r'\bintolleranza all.esercizio\b', 'intolleranza_esercizio'),
    (r'\baumento di peso\b', 'aumento_peso'),
    (r'\bobesit\w\b', 'obesita'),
    (r'\bprostrazione\b', 'prostrazione'),
    # Cute
    (r'\bprurit[oi]\b', 'prurito'),
    (r'\balopecia\b', 'alopecia'),
    (r'\beritema\b', 'eritema'),
    (r'\bpapul[ae]\b', 'papule'),
    (r'\bpustol[ae]\b', 'pustole'),
    (r'\bulcer[ae]\b', 'ulcere'),
    (r'\bnoduli?\b', 'noduli'),
    (r'\bdesquamazione\b', 'desquamazione'),
    (r'\bseborrea\b', 'seborrea'),
    (r'\biperpigmentazione\b', 'iperpigmentazione'),
    (r'\bscolo auricolare\b', 'scolo_auricolare'),
    (r'\bdermatite\b', 'dermatite'),
    (r'\bpioderm\w+\b', 'piodermite'),
    (r'\bleccamento\b', 'leccamento'),
    (r'\bsquam[ae]\b', 'squame'),
    (r'\bcrost[ae]\b', 'croste'),
    (r'\bforuncolosi\b', 'foruncolosi'),
    (r'\bstomatite\b', 'stomatite'),
    (r'\bstomatiti\b', 'stomatite'),
    # Oculare
    (r'\bepifora\b', 'epifora'),
    (r'\bblefarospasmo\b', 'blefarospasmo'),
    (r'\banisocoria\b', 'anisocoria'),
    (r'\buveite\b', 'uveite'),
    (r'\bedema corneale\b', 'edema_corneale'),
    (r'\bbuftalmia\b', 'buftalmia'),
    (r'\bchemosi\b', 'chemosi'),
    (r'\bscolo oculare\b', 'scolo_oculare'),
    (r'\bcongiuntivite\b', 'congiuntivite'),
    # Ematologico
    (r'\bpetecchi[ae]\b', 'petecchie'),
    (r'\becchimos[ie]\b', 'ecchimosi'),
    (r'\bepistassi\b', 'epistassi'),
    (r'\bittero\b', 'ittero'),
    (r'\bpallore\b', 'pallore'),
    (r'\bmucose pallid[ae]\b', 'pallore'),
    (r'\blinfoaden\w+\b', 'linfoadenopatia'),
    (r'\bsplenomegalia\b', 'splenomegalia'),
    (r'\bepatomegalia\b', 'epatomegalia'),
    (r'\bemorragia\b', 'emorragia'),
    (r'\banemia\b', 'anemia'),
    (r'\btrombocitopenia\b', 'trombocitopenia'),
    # Muscoloscheletrico
    (r'\bzoppi[acae]\b', 'zoppia'),
    (r'\btumefazione\b', 'tumefazione'),
    (r'\brigidita\b', 'rigidita'),
    (r'\bcrepitio\b', 'crepitio'),
    # Riproduttivo
    (r'\bscolo vaginale\b', 'scolo_vaginale'),
    (r'\bscolo vulvare\b', 'scolo_vaginale'),
    (r'\bdistocia\b', 'distocia'),
    (r'\bginecomastia\b', 'ginecomastia'),
    # Comportamentale
    (r'\baggressivit\w\b', 'aggressivita'),
    (r'\bansia\b', 'ansia'),
    (r'\bfobia\b', 'fobia'),
    (r'\bvocalizzazione\b', 'vocalizzazione'),
    (r'\bpica\b', 'pica'),
    (r'\bcoprofagia\b', 'coprofagia'),
    # Addominale
    (r'\bmassa palpabile\b', 'massa_palpabile'),
    (r'\bmassa addominale\b', 'massa_addominale'),
    (r'\bdistensione\b', 'distensione'),
]


def extract_tokens_from_text(text):
    """Estrae token canonici da un testo di segni clinici."""
    text_norm = norm(text)
    tokens = set()
    for pattern, token in SYMPTOM_TOKEN_EXTRACTION:
        if re.search(pattern, text_norm):
            tokens.add(token)
    return tokens


def run():
    print(f"[{datetime.now():%H:%M:%S}] Fix profili triage completo — tutte le 677 patologie")

    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        db = json.load(f)
    voci = db['voci']

    profiles = json.load(open(PROFILES, 'r', encoding='utf-8'))

    # Build index nome→entry per il web JSON
    voci_by_norm_name = {}
    for v in voci:
        nn = norm(v.get('nome', ''))
        if nn:
            voci_by_norm_name[nn] = v

    # Stats
    total_patched = 0
    total_tokens_added = 0
    all_tokens_used = collections.Counter()
    patologie_senza_match = 0
    patologie_migliorate = 0

    for p in profiles:
        name = p.get('name', '')
        name_norm = norm(name)

        # Find matching web JSON entry
        entry = voci_by_norm_name.get(name_norm)
        if not entry:
            # Fuzzy match
            for nn, v in voci_by_norm_name.items():
                if name_norm in nn or nn in name_norm:
                    entry = v
                    break

        if not entry:
            patologie_senza_match += 1
            continue

        # Extract all symptom text from the entry
        sez = entry.get('sezioni', {})
        symptom_text = ' '.join(
            str(sez.get(k, '')) for k in
            ['SEGNI_CLINICI', 'SIGNS', 'ANAMNESI', 'ESAME_OBIETTIVO',
             'DEFINIZIONE', 'FISIOPATOLOGIA']
            if k in sez
        )

        # Also check full text for additional symptoms
        full_text = str(entry.get('testo_completo', '') or '')[:5000]
        combined_text = symptom_text + ' ' + full_text

        # Extract tokens from text
        text_tokens = extract_tokens_from_text(combined_text)

        # Get existing profile tokens
        existing_tokens = set()
        card = p.get('cardinal_symptoms') or []
        sec = p.get('secondary_symptoms') or []
        for item in card + sec:
            if isinstance(item, dict):
                existing_tokens.add(item.get('norm', ''))
            else:
                existing_tokens.add(str(item))

        # Find missing tokens
        missing = text_tokens - existing_tokens

        # Filter: only add clinically meaningful tokens (not too generic)
        GENERIC_TOKENS = {'distensione', 'edema', 'versamento', 'depressione', 'anemia',
                          'shock', 'ipertensione', 'ipotensione'}
        # Keep generic tokens only if they're the main feature
        meaningful_missing = set()
        for t in missing:
            if t in GENERIC_TOKENS and len(existing_tokens) > 3:
                continue  # Skip generic if already has enough specific tokens
            meaningful_missing.add(t)

        if meaningful_missing:
            # Add to cardinal_symptoms
            for tok in meaningful_missing:
                card.append({'norm': tok, 'label': tok.replace('_', ' ')})
                total_tokens_added += 1
                all_tokens_used[tok] += 1

            p['cardinal_symptoms'] = card
            total_patched += 1
            patologie_migliorate += 1

        # Track all tokens
        for tok in existing_tokens | meaningful_missing:
            if tok:
                all_tokens_used[tok] += 1

    # Save patched profiles
    with open(PROFILES, 'w', encoding='utf-8') as f:
        json.dump(profiles, f, ensure_ascii=False, indent=2)

    print(f"\n=== RISULTATI ===")
    print(f"  Profili analizzati: {len(profiles)}")
    print(f"  Profili patchati: {total_patched}")
    print(f"  Token aggiunti totali: {total_tokens_added}")
    print(f"  Token unici usati: {len(all_tokens_used)}")
    print(f"  Patologie senza match nel web JSON: {patologie_senza_match}")
    print(f"  Patologie migliorate: {patologie_migliorate}")

    # Report tokens by frequency
    print(f"\n  Top 40 token nei profili (dopo patch):")
    for tok, count in all_tokens_used.most_common(40):
        print(f"    {count:4d}x | {tok}")

    # Check which tokens DON'T have a clinical question
    CURRENT_MAP_TOKENS = {
        "vomito", "diarrea", "melena", "ematemesi", "ematochezia", "anoressia",
        "inappetenza", "polifagia", "tenesmo", "rigurgito", "scialorrea", "disfagia",
        "distensione", "distensione_addominale", "dolore_addominale",
        "tosse", "dispnea", "tachipnea", "starnuti", "cianosi", "stridore",
        "tachicardia", "bradicardia", "soffio", "aritmia", "sincope", "ascite",
        "poliuria", "polidipsia", "disuria", "stranguria", "pollachiuria", "ematuria",
        "anuria", "oliguria", "periuria",
        "convulsioni", "atassia", "paresi", "paralisi", "tremori", "nistagmo",
        "head_tilt", "midriasi", "cecita",
        "letargia", "febbre", "ipertermia", "ipotermia", "perdita_peso",
        "disidratazione", "debolezza", "collasso",
        "prurito", "alopecia", "eritema", "noduli", "ulcere",
        "epifora", "blefarospasmo", "anisocoria",
        "petecchie", "ittero", "pallore", "linfoadenopatia", "splenomegalia", "emorragia",
        "zoppia", "tumefazione",
        "scolo_vaginale", "distocia", "aggressivita", "ansia",
        # Round 2
        "edema", "mucose", "versamento", "stomatite", "stomatiti", "saliva",
        "salivazione", "ptialismo", "squame", "congiuntiva", "epatomegalia",
        "linfoadenomegalia", "foruncolosi", "circolare", "anemia_immunomediata",
    }

    unmapped_new = set()
    for tok in all_tokens_used:
        if tok and tok not in CURRENT_MAP_TOKENS and len(tok) >= 3:
            unmapped_new.add(tok)

    if unmapped_new:
        print(f"\n  TOKEN SENZA DOMANDA CLINICA ({len(unmapped_new)}):")
        for tok in sorted(unmapped_new):
            freq = all_tokens_used[tok]
            print(f"    {freq:4d}x | {tok}")

    return unmapped_new


if __name__ == "__main__":
    unmapped = run()
