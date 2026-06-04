#!/usr/bin/env python3
"""
Utility condivise per gli script di audit del database veterinario.
Port Python delle funzioni JavaScript critiche da web/app.js.
"""
import json, re, unicodedata
from pathlib import Path
from datetime import datetime

# ─── Single source of truth: dataset attivo ────────────────────────────────

CANONICAL_DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

# ─── I/O ───────────────────────────────────────────────────────────────────

def safe_load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def safe_write_json(path, data, indent=None, backup=False):
    """Scrittura JSON canonica (utf-8, ensure_ascii=False). indent=None = minificato
    come il dataset attivo. backup=True crea una copia .bak prima di sovrascrivere."""
    if backup:
        try:
            import shutil, os
            if os.path.exists(path):
                shutil.copyfile(path, str(path) + ".bak")
        except Exception:
            pass
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)

def slugify(text, sep="-"):
    """Slug canonico NFKD-based: minuscolo, ASCII, separatore unico.
    Unica implementazione da usare al posto delle varianti divergenti negli script."""
    s = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", sep, s.lower())
    s = re.sub(re.escape(sep) + r"+", sep, s).strip(sep)
    return s or "x"

def utc_now_iso():
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")

def write_report(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"  Report scritto: {path}")

def render_markdown_table(headers, rows):
    out = []
    out.append("| " + " | ".join(headers) + " |")
    out.append("|" + "|".join(["---"] * len(headers)) + "|")
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return out

def clamp(s, maxlen=80):
    s = str(s).replace("\n", " ").strip()
    return s[:maxlen] + "…" if len(s) > maxlen else s

# ─── Normalizzazione testo (port di normalizeForSearch JS) ──────────────────

def normalize_for_search(text):
    """Port esatta di normalizeForSearch() da app.js line 1318."""
    if not text:
        return ""
    t = str(text)
    # strip invisible formatting chars
    t = re.sub(r'[\u200b-\u200d\u2060\ufeff]', '', t)
    t = re.sub(r'[ \t]+\n', '\n', t)
    t = t.lower()
    # NFD + strip combining marks
    t = unicodedata.normalize("NFD", t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    # replace non-alphanum with space
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def tokenize(text):
    return [w for w in normalize_for_search(text).split() if len(w) > 1]

# ─── Costanti per il blocco titoli (da app.js) ─────────────────────────────

TRIAGE_BLOCKED_TITLES = {
    "basi", "basics", "basic", "index", "indice",
    "indice delle figure", "indice dei segni", "indice dei segni clinici",
    "indici", "glossario", "glossary", "nozioni base", "basi e", "basi di",
}

HEADER_SIG_IT = ["classe", "principio", "genere", "specie", "nomi",
                 "comuni", "clinico", "panoramica", "trattamento", "segni"]
HEADER_SIG_EN = ["class", "toxic", "principle", "genus", "species",
                 "common", "clinical", "overview", "treatment", "signs"]

# ─── Port chain: isSearchBlockedEntry ───────────────────────────────────────

def _is_triage_blocked_title(name):
    n = normalize_for_search(name)
    if not n:
        return True
    if n in TRIAGE_BLOCKED_TITLES:
        return True
    if n in ("basics definition", "basi definition"):
        return True
    if re.match(r'^bas(ic|i|y)(\s|$)', n):
        return True
    return False

def _is_likely_table_header_title(name):
    n = normalize_for_search(name)
    if not n or " " not in n:
        return False
    words = n.split()
    if len(words) < 6:
        return False
    it_hits = sum(1 for tok in HEADER_SIG_IT
                  if f" {tok} " in f" {n} ")
    en_hits = sum(1 for tok in HEADER_SIG_EN
                  if f" {tok} " in f" {n} ")
    if it_hits >= 5 or en_hits >= 5:
        return True
    if (re.search(r'(?:^|\s)(classe|class)(?:\s|$)', n) and
        re.search(r'(?:^|\s)(principio|principle|genere|genus|species|specie)(?:\s|$)', n)):
        return (it_hits + en_hits) >= 3
    return False

def _is_likely_noisy_header(name, full_text=""):
    n = normalize_for_search(name)
    if not n:
        return False
    if _is_likely_table_header_title(name):
        return True
    if len(n) >= 70 and " " in n:
        col = len(re.findall(r'\b(per|for)\b', n))
        if col >= 2 and re.search(r'(classe|principio|principle|specie|species|tossico|toxic|clinico|clinical)', n):
            return True
    if full_text:
        f = normalize_for_search(full_text)[:260]
        if "[testo_completo]" in f and _is_likely_table_header_title(name):
            return True
    return False

def _is_likely_index_header(name):
    n = normalize_for_search(name)
    if not n:
        return False
    comma_count = n.count(",")
    token_count = len(n.split())

    if re.search(r'\b(client\s+education\s+handouts?|fiveminutevet|areavailable|www\.)', str(name)):
        return True
    if re.match(r'^(indice|index|table of contents|sommario|analytical index)\b', n):
        return True
    if re.match(r'^(index|indice)\s+\d', n):
        return True
    if re.match(r'^[ivx]{2,}\s+\d', n):
        return True
    if re.match(r'^\d{2,5}\s', n) and len(n) > 110 and "," in n:
        return True
    if _is_likely_table_header_title(name):
        return True
    if len(n) > 140 and "," in n and (" per " in n or " for " in n):
        return True
    if comma_count >= 4 and token_count >= 28:
        return True
    if comma_count >= 3 and len(n) > 110 and re.search(r'\b(per|for)\b', n):
        return True
    if comma_count >= 2 and re.search(r'(\d{2,5}\b.*,|\b\d{2,5})\s', n) and "(" in n and ")" in n:
        return True
    return False

def _display_entry_name(raw_name):
    """Simplified port - just returns the name or N/D."""
    if not raw_name or not str(raw_name).strip():
        return "N/D"
    return str(raw_name).strip()

def _is_search_blocked_title(name):
    dn = _display_entry_name(name)
    if dn == "N/D":
        return True
    if _is_triage_blocked_title(name):
        return True
    if _is_likely_noisy_header(name):
        return True
    if _is_triage_blocked_title(dn):
        return True
    if _is_likely_noisy_header(dn):
        return True
    return _is_likely_index_header(name)

def is_search_blocked_entry(entry):
    """Port di isSearchBlockedEntry() da app.js line 1582.
    entry = dict con chiavi: nome, nome_originale, testo_completo_originale,
    search_exclude, bucket, contenuto_non_strutturato, nome_da_verificare.
    """
    if not entry:
        return True
    if entry.get("search_exclude") is True:
        return True
    if str(entry.get("bucket", "")).lower() == "appendice":
        return True
    if entry.get("contenuto_non_strutturato") is True:
        return True
    if entry.get("nome_da_verificare") is True:
        return True

    name = entry.get("nome", "")
    name_orig = entry.get("nome_originale", "")
    if _is_search_blocked_title(name):
        return True
    if _is_search_blocked_title(name_orig):
        return True

    full_text = str(entry.get("testo_completo_originale", "") or
                    entry.get("testo_completo", "") or "")
    snippet = full_text[:420].lower()
    if len(name) > 110 and "index" in snippet and len(snippet) > 280:
        return True
    comma_count = name.count(",")
    if comma_count >= 4 and len(name) > 110:
        return True
    if comma_count >= 3 and len(name) > 120:
        return True
    if _is_likely_noisy_header(name, full_text):
        return True
    return False

# ─── Detect species / age / sex (port da app.js 3571-3646) ─────────────────

SIGNALMENT_KEYS = [
    "SEGNALAZIONE", "SIGNALMENT", "RAZZA", "BREED", "SPECIE", "SPECIES",
    "ETA", "AGE", "SESSO", "SEX",
]

def _get_first_section_value(sections, keys):
    if not sections or not isinstance(sections, dict):
        return ""
    for k in keys:
        if k in sections:
            return str(sections[k])
        ku = k.upper()
        if ku in sections:
            return str(sections[ku])
    return ""

def detect_species(name, sections, full_text=""):
    sig = _get_first_section_value(sections, SIGNALMENT_KEYS)
    blob = normalize_for_search(f"{name} {sig} {str(full_text)[:1300]}")
    dog = bool(re.search(r'\b(cane|cani|canina|canino|canine|dog|dogs)\b', blob))
    cat = bool(re.search(r'\b(gatto|gatti|felina|felino|feline|cat|cats)\b', blob))
    return {"dog": dog, "cat": cat}

def detect_age_profile(name, sections, full_text=""):
    sig = _get_first_section_value(sections, SIGNALMENT_KEYS)
    blob = normalize_for_search(f"{name} {sig} {str(full_text)[:1800]}")
    young = bool(re.search(r'\b(cucciol|gattin|puppy|kitten|juvenil|neonat|pediatric|pediatr|young|lattant)\b', blob))
    adult = bool(re.search(r'\b(adult|adulto|adulta|adulti)\b', blob))
    senior = bool(re.search(r'\b(senior|geriatr|anzian|old|aged|vecchi|vecchio|older)\b', blob))
    if not young and re.search(r'\b([1-9]|10|11)\s*(mese|mesi|month|months)\b', blob):
        young = True
    if not senior and re.search(r'\b(10|11|12|13|14|15|16|17|18|19|20)\s*(anni|anno|year|years)\b', blob):
        senior = True
    if not adult and re.search(r'\b([2-9])\s*(anni|anno|year|years)\b', blob) and not senior:
        adult = True
    return {"young": young, "adult": adult, "senior": senior}

def detect_sex_profile(name, sections, full_text=""):
    sig = _get_first_section_value(sections, SIGNALMENT_KEYS)
    blob = normalize_for_search(f"{name} {sig} {str(full_text)[:1700]}")
    male = bool(re.search(r'\b(maschio|maschi|male|males|stallion|stud|tom|castrato|neutered male)\b', blob))
    female = bool(re.search(r'\b(femmina|femmine|female|females|bitch|queen|dam|pregnan|gravid)\b', blob))
    return {"male": male, "female": female}

def species_match(species_dict, filter_val):
    if filter_val == "all":
        return True
    spec = species_dict or {"dog": False, "cat": False}
    unknown = not spec["dog"] and not spec["cat"]
    if filter_val == "dog":
        return spec["dog"] or unknown
    if filter_val == "cat":
        return spec["cat"] or unknown
    return True

def age_match(age_dict, filter_val):
    if filter_val == "all":
        return True
    age = age_dict or {"young": False, "adult": False, "senior": False}
    known = age["young"] or age["adult"] or age["senior"]
    if not known:
        return True
    # direct match
    if age.get(filter_val, False):
        return True
    # relaxed match (same as JS)
    return True  # JS ageMatch always returns true at the end

def sex_match(sex_dict, filter_val):
    if filter_val == "all":
        return True
    base = filter_val
    if base in ("male_intact", "male_neutered"):
        base = "male"
    elif base in ("female_intact", "female_spayed"):
        base = "female"
    sex = sex_dict or {"male": False, "female": False}
    known = sex["male"] or sex["female"]
    if base == "male":
        return sex["male"] or not known
    if base == "female":
        return sex["female"] or not known
    return True

# ─── Infer content type (da verifica_importazione_db.py) ───────────────────

DISEASE_SECTION_KEYS = {
    "SEGNI_CLINICI", "DIAGNOSI_DIFFERENZIALE", "FISIOPATOLOGIA",
    "FATTORI_RISCHIO", "INCIDENZA_PREVALENZA", "SEGNALAZIONE",
    "PROGNOSI", "FARMACI_SCELTA", "ASSISTENZA_SANITARIA",
    "EDUCAZIONE_PROPRIETARIO", "SISTEMI_COINVOLTI",
}
PROCEDURE_SECTION_KEYS = {
    "PROCEDURE_DIAGNOSTICHE", "FATTORI_INTERFERENZA",
    "VALORI_NORMALI", "RISULTATI_ANOMALI",
}
LAB_SECTION_KEYS = {
    "ESAMI_EMATOCHIMICI_URINE", "VALORI_NORMALI",
    "RISULTATI_ANOMALI", "FATTORI_INTERFERENZA",
}

def infer_content_type(entry):
    """Inferisce il tipo di contenuto basandosi sulle sezioni presenti."""
    sections = set(entry.get("sezioni", {}).keys())
    nome = str(entry.get("nome", "")).lower()
    testo = str(entry.get("testo_completo_originale", "") or
                entry.get("testo_completo", "") or "")[:2000].lower()

    disease_hits = len(sections & DISEASE_SECTION_KEYS)
    proc_hits = len(sections & PROCEDURE_SECTION_KEYS)
    lab_hits = len(sections & LAB_SECTION_KEYS)

    # Keyword hints
    lab_kw = any(k in nome for k in ["test", "esame", "analisi", "coltura", "profilo",
                                      "emocromo", "biopsia", "urinal", "lipasi", "sdma"])
    proc_kw = any(k in nome for k in ["procedura", "tecnica", "cateterizz", "toracocentesi",
                                       "cistocentesi", "lavaggio", "radiografia", "ecografia"])

    if lab_kw and lab_hits >= 1:
        return "lab_test"
    if proc_kw and proc_hits >= 1:
        return "procedure"
    if disease_hits >= 3:
        return "disease"
    if proc_hits >= 2 or ("type of procedure" in testo or "type of specimen" in testo):
        return "procedure"
    if lab_hits >= 2:
        return "lab_test"
    if disease_hits >= 1:
        return "disease"
    return entry.get("tipo_contenuto", "disease")

# ─── Fuzzy matching per checklist patologie ─────────────────────────────────

def jaccard_tokens(set_a, set_b):
    if not set_a or not set_b:
        return 0.0
    intersection = set_a & set_b
    union = set_a | set_b
    return len(intersection) / len(union)

def fuzzy_match_name(reference_name, entry_name, threshold=0.35):
    """Matching fuzzy tra nome di riferimento e nome voce DB."""
    ref_norm = normalize_for_search(reference_name)
    ent_norm = normalize_for_search(entry_name)
    # Exact substring
    if ref_norm in ent_norm or ent_norm in ref_norm:
        return True
    # Jaccard on tokens
    ref_tokens = set(ref_norm.split())
    ent_tokens = set(ent_norm.split())
    if jaccard_tokens(ref_tokens, ent_tokens) >= threshold:
        return True
    return False

# ─── Caricamento DB ────────────────────────────────────────────────────────

def load_master_db(path="dati_ottimizzati.json"):
    """Carica il DB master (dati_ottimizzati.json) e restituisce dict slug→entry."""
    db = safe_load_json(path)
    return db.get("voci", db)

def load_web_db(path=None):
    """Carica il web JSON e restituisce lista di entry."""
    if path is None:
        path = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
    db = safe_load_json(path)
    voci = db.get("voci", db)
    if isinstance(voci, dict):
        return list(voci.values())
    return voci

def load_triage_profiles(path="triage_profili_patologie_v7.json"):
    return safe_load_json(path)
