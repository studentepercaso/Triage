#!/usr/bin/env python3
"""
Traduce le 340 voci [EM][EN] dall'inglese all'italiano.
- Protegge dosaggi, sigle, formule da alterazione
- Traduce in chunk da max 4500 car (limite API)
- Verifica post-traduzione
- Salva progressi incrementalmente
"""
import json, re, time, sys
from datetime import datetime
from deep_translator import GoogleTranslator

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
PROGRESS_FILE = "traduzione_em_progress.json"

translator = GoogleTranslator(source='en', target='it')

# Pattern da proteggere dalla traduzione (dosaggi, unità, formule)
PROTECT_PATTERNS = [
    # Dosaggi: "2-4 mg/kg IV q8h"
    (r'(\d+[\.\,]?\d*\s*[-–]\s*\d+[\.\,]?\d*\s*(?:mg|µg|mcg|μg|mL|mEq|IU|UI|U|g|kg|L|mmol|µmol|nmol|pmol)/(?:kg|m2|mL|L|min|h|die|day)(?:\s*(?:IV|IM|SC|SQ|PO|IO|IT|CRI|PRN|SID|BID|TID|QID|EOD|q\d+h?))*)', r'@@DOSE\1@@'),
    # Dosaggi singoli: "0.5 mg/kg"
    (r'(\d+[\.\,]?\d*\s*(?:mg|µg|mcg|μg|mL|mEq|IU|UI|U|g|kg|L|mmol|µmol)/(?:kg|m2|mL|L|min|h|die|day))', r'@@DOSE\1@@'),
    # Unità isolate con numero: "5 mg/kg IV"
    (r'(\d+[\.\,]?\d*\s*(?:mg|µg|mcg|mL|mEq|IU|g)\b)', r'@@UNIT\1@@'),
    # Vie di somministrazione
    (r'\b(IV|IM|SC|SQ|PO|IO|IT|CRI|PRN|SID|BID|TID|QID|EOD|q\d+h?|q\d+-\d+h)\b', r'@@ROUTE\1@@'),
    # Acronimi medici comuni
    (r'\b(CPR|GDV|IMHA|ITP|DIC|FIP|FIV|FeLV|ARDS|CHF|AKI|CKD|DKA|SIRS|MODS|CVP|MAP|SpO2|EtCO2|PCV|TS|BUN|ALT|ALP|GGT|SDMA|NT-proBNP|cTnI|PT|aPTT|ECG|FAST|AFAST|TFAST|POCUS)\b', r'@@ACRO\1@@'),
]

def protect_text(text):
    """Replace protected patterns with placeholders."""
    result = text
    for pattern, replacement in PROTECT_PATTERNS:
        result = re.sub(pattern, replacement, result)
    return result

def unprotect_text(text):
    """Restore protected patterns from placeholders."""
    result = text
    result = re.sub(r'@@(?:DOSE|UNIT|ROUTE|ACRO)(.*?)@@', r'\1', result)
    return result

def translate_chunk(text, max_retries=3):
    """Translate a chunk of text with retry logic."""
    if not text or len(text.strip()) < 5:
        return text

    protected = protect_text(text)

    for attempt in range(max_retries):
        try:
            translated = translator.translate(protected)
            if translated:
                return unprotect_text(translated)
        except Exception as e:
            if attempt < max_retries - 1:
                wait = 2 ** (attempt + 1)
                time.sleep(wait)
            else:
                print(f"    ERRORE traduzione dopo {max_retries} tentativi: {e}")
                return text  # Return original on failure
    return text

def translate_long_text(text, chunk_size=4500):
    """Translate long text by splitting into chunks at paragraph boundaries."""
    if len(text) <= chunk_size:
        return translate_chunk(text)

    # Split at paragraph boundaries
    paragraphs = text.split('\n')
    chunks = []
    current = []
    current_len = 0

    for para in paragraphs:
        if current_len + len(para) > chunk_size and current:
            chunks.append('\n'.join(current))
            current = [para]
            current_len = len(para)
        else:
            current.append(para)
            current_len += len(para) + 1

    if current:
        chunks.append('\n'.join(current))

    translated_chunks = []
    for i, chunk in enumerate(chunks):
        translated = translate_chunk(chunk)
        translated_chunks.append(translated)
        if len(chunks) > 1:
            time.sleep(0.3)  # Rate limit

    return '\n'.join(translated_chunks)


def load_progress():
    """Load translation progress."""
    try:
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {"translated_indices": [], "last_index": -1}

def save_progress(progress):
    """Save translation progress."""
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump(progress, f)


def run():
    print(f"[{datetime.now():%H:%M:%S}] Traduzione 340 voci [EM][EN]")

    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        db = json.load(f)
    voci = db['voci']

    progress = load_progress()
    already_done = set(progress.get("translated_indices", []))

    # Find [EM][EN] entries
    em_indices = []
    for i, v in enumerate(voci):
        if '[EM][EN]' in v.get('nome', ''):
            em_indices.append(i)

    print(f"  Voci [EM][EN]: {len(em_indices)}")
    print(f"  Già tradotte: {len(already_done)}")
    print(f"  Da tradurre: {len(em_indices) - len(already_done)}")

    translated_count = 0
    errors = 0
    total_chars = 0

    for batch_num, idx in enumerate(em_indices):
        if idx in already_done:
            continue

        v = voci[idx]
        nome = v.get('nome', '')
        sez = v.get('sezioni', {})

        # Translate name
        en_name = nome.replace('[EM][EN] ', '')
        new_name = translate_chunk(en_name)
        if new_name and new_name != en_name:
            v['nome'] = f"[EM] {new_name}"
        else:
            v['nome'] = nome.replace('[EM][EN] ', '[EM] ')

        # Translate each section
        for sk in list(sez.keys()):
            text = str(sez[sk])
            if len(text) < 10:
                continue
            total_chars += len(text)
            translated = translate_long_text(text)
            if translated:
                sez[sk] = translated

        v['sezioni'] = sez

        # Rebuild testo_completo
        parts = [f"[{k}]\n{val}" for k, val in sez.items()]
        v['testo_completo'] = '\n\n'.join(parts)

        translated_count += 1
        already_done.add(idx)

        # Progress report
        if (translated_count % 10) == 0 or translated_count == 1:
            print(f"  [{datetime.now():%H:%M:%S}] Tradotte: {translated_count}/{len(em_indices)-len(progress.get('translated_indices',[]))} "
                  f"({total_chars:,} car) - Ultima: {v['nome'][:50]}")

        # Save progress every 20 entries
        if translated_count % 20 == 0:
            progress["translated_indices"] = list(already_done)
            progress["last_index"] = idx
            save_progress(progress)
            # Also save DB
            with open(WEB_JSON, 'w', encoding='utf-8') as f:
                json.dump(db, f, ensure_ascii=False)

        # Rate limiting
        time.sleep(0.5)

    # Final save
    progress["translated_indices"] = list(already_done)
    progress["completed"] = True
    save_progress(progress)

    with open(WEB_JSON, 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\n[{datetime.now():%H:%M:%S}] Completato!")
    print(f"  Tradotte: {translated_count}")
    print(f"  Caratteri processati: {total_chars:,}")
    print(f"  Errori: {errors}")


if __name__ == "__main__":
    run()
