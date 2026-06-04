#!/usr/bin/env python3
"""
Unisce in un unico database veterinario tutti i JSON compatibili presenti
nella cartella corrente, usando la struttura corrente basata su "voci" (o
"entries" convertito in modo compatibile).

Input principali:
- Base di riferimento: database in formato italiano corrente.
- Database supplementari: tutti i JSON con struttura {"voci": [...]} oppure
  {"entries": [...]}.

Output:
- Un file JSON unificato (default: veterinary_database_unificato.json)
- Un report JSON con statistiche di fusione (default: unifica_tutti_report.json)
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple


SECTION_TEXT_FIELDS = {"testo_completo", "testo_completo_originale"}
STRING_FIELDS = {
    "nome",
    "nome_originale",
    "nome_italiano",
    "nome_originale_inglese",
    "tipo_contenuto",
    "content_type",
    "fonte",
}
KEEP_FIELD_SCORES = {
    "numero_pagina": 1,
    "page_number": 1,
}
HEADER_SIGNATURE_TOKENS_IT = ["classe", "principio", "genere", "specie", "nomi", "comuni", "clinico", "panoramica", "trattamento", "segni"]
HEADER_SIGNATURE_TOKENS_EN = ["class", "toxic", "principle", "genus", "species", "common", "clinical", "overview", "treatment", "signs"]
ITALIAN_WORD_HINTS = {
    "il", "la", "lo", "gli", "le", "un", "una", "del", "della", "dei", "delle", "degli", "di", "per", "con", "sono",
    "anche", "quando", "prima", "dopo", "nessun", "nessuna", "pressione", "valore", "terapia", "trattamento", "diagnosi",
    "sintomo", "cane", "cani", "gatto", "gatti", "esame", "farmaco", "farmaci",
}
ENGLISH_WORD_HINTS = {
    "the", "and", "with", "from", "that", "this", "which", "patients", "clinical", "treatment", "diagnosis", "signs",
    "should", "when", "between", "underlying", "may", "also", "have", "cases", "possible",
}

_SECTION_NOISE_VALUES = {"&", "/", "N/A", "N / A", ""}
_INLINE_SECTION_HEADER_HINTS = [
    "associated conditions",
    "age-related factors",
    "conditions associated",
    "condizioni associate",
    "possible complications",
    "possibili complicazioni",
    "pregnancy/fertility/breeding",
    "synonyms",
    "expected course",
    "course prev",
    "causes",
    "possible interactions",
    "contraindications",
    "activity",
    "monitoring",
    "follow up",
]
_INLINE_SECTION_SPLIT_RE = re.compile(
    r"(?:(?<=^)|(?<=[\n\.;:\)])\s*)(" + "|".join(map(re.escape, _INLINE_SECTION_HEADER_HINTS)) + r")\s+",
    re.IGNORECASE,
)

# Mappatura sezioni usata per pulizia/normalizzazione in merge:
# - unifica duplicati/frammentazioni (es. CAUSE / CONTROINDICAZIONI / POSSIBLE INTERACTIONS)
# - ricompone sezione con marker contaminati dentro un valore esistente
SECTION_KEY_CANONICAL_MAP: dict[str, str] = {
    "CAUSA": "CAUSA",
    "CAUSE": "CAUSA",
    "CAUSES": "CAUSA",
    "CONTRAINDICAZIONI": "CONTROINDICAZIONI",
    "CONTRAINDICATIONS": "CONTROINDICAZIONI",
    "POSSIBILI_INTERAZIONI": "POSSIBILI_INTERAZIONI",
    "POSSIBLE_INTERACTIONS": "POSSIBILI_INTERAZIONI",
    "FOLLOW_UP": "FOLLOW_UP",
    "SEGUI_UP": "FOLLOW_UP",
    "FOLLOWUP": "FOLLOW_UP",
    "ABBREVIAZIONI": "ABBREVIAZIONI",
    "ABBREVIATIONS": "ABBREVIAZIONI",
    "CARATTERISTICHE_ECG": "CARATTERISTICHE_ECG",
    "ECG_FEATURES": "CARATTERISTICHE_ECG",
    "SEGNI_CLINICI": "SEGNI_CLINICI",
    "SIGNS": "SEGNI_CLINICI",
    "PANORAMICA": "PANORAMICA",
    "DEFINITION": "DEFINIZIONE",
    "FISIOPATOLOGIA": "FISIOPATOLOGIA",
    "PATHOPHYSIOLOGY": "FISIOPATOLOGIA",
    "DIAGNOSI": "DIAGNOSI",
    "DIAGNOSIS": "DIAGNOSI",
    "DIAGNOSI_DIFFERENZIALE": "DIAGNOSI_DIFFERENZIALE",
    "DIFFERENTIAL_DIAGNOSIS": "DIAGNOSI_DIFFERENZIALE",
    "SEGNALAZIONE": "SEGNALAZIONE",
    "SIGNALMENT": "SEGNALAZIONE",
    "DIAGNOSTICA_IMMAGINI": "DIAGNOSTICA_IMMAGINI",
    "IMAGING": "DIAGNOSTICA_IMMAGINI",
    "PROCEDURE_DIAGNOSTICHE": "PROCEDURE_DIAGNOSTICHE",
    "DIAGNOSTIC_PROCEDURES": "PROCEDURE_DIAGNOSTICHE",
    "ALTRI_TEST_LABORATORIO": "ALTRI_TEST_LABORATORIO",
    "OTHER_LABORATORY_TESTS": "ALTRI_TEST_LABORATORIO",
    "ESAMI_EMATOCHIMICI_URINE": "ESAMI_EMATOCHIMICI_URINE",
    "CBC_BIOCHEMISTRY_URINALYSIS": "ESAMI_EMATOCHIMICI_URINE",
    "FARMACI_SCELTA": "FARMACI_SCELTA",
    "DRUGS_OF_CHOICE": "FARMACI_SCELTA",
    "TRATTAMENTO": "TRATTAMENTO",
    "TREATMENT": "TRATTAMENTO",
    "TRATTAMENTO": "TRATTAMENTO",
    "FOLLOW_UP": "FOLLOW_UP",
    "CONTINUA": "CONTINUO",
    "CONTINUO": "CONTINUO",
    "CONTINUOUS": "CONTINUO",
    "MONITORAGGIO_PAZIENTE": "MONITORAGGIO_PAZIENTE",
    "MONITORING": "MONITORAGGIO_PAZIENTE",
    "PRECAUZIONI": "PRECAUZIONI",
    "PRECAUTIONS": "PRECAUZIONI",
    "SINONIMI": "SINONIMI",
    "SYNONYMS": "SINONIMI",
    "POSSIBLE_INTERACTION": "POSSIBILI_INTERAZIONI",
    "POSSIBLE_COMPLICATIONS": "POSSIBILI_COMPLICAZIONI",
    "ASSOCIATED_CONDITIONS": "VARIE",
    "AGE_RELATED_FACTORS": "VARIE",
    "AGE-RELATED_FACTORS": "VARIE",
    "CONDITIONS_ASSOCIATED": "VARIE",
    "CONDIZIONI_ASSOCIATE": "VARIE",
    "CORSO_PREVISTO": "PROGNOSI",
    "EXPECTED_COURSE": "PROGNOSI",
    "PREGNANCY_FERTILITY_BREEDING": "VARIE",
    "POSSIBLE_COMPLICATIONS": "POSSIBILI_COMPLICAZIONI",
    "FOLLOW_UPS": "FOLLOW_UP",
    "POSSIBILI_COMPLICAZIONI": "POSSIBILI_COMPLICAZIONI",
    "MISCELLANEA": "MISCELLANEA",
    "MISCELLANEOUS": "MISCELLANEA",
    "ACTIVITY": "ATTIVITA",
    "ATTIVITA": "ATTIVITA",
}

_SECTION_KEY_CANONICALS = set(SECTION_KEY_CANONICAL_MAP.values())
_SECTION_KEY_RECOGNIZED = set(SECTION_KEY_CANONICAL_MAP.keys()) | _SECTION_KEY_CANONICALS
_SECTION_SPLIT_RE = re.compile(r"\[([^\]\n]{2,120})\]")

def normalize_section_token(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    token = normalize_key(value)
    if not token:
        return ""
    return token.replace(" ", "_").upper()


def canonicalize_section_key(value: Any) -> str:
    token = normalize_section_token(value)
    if not token:
        return ""
    return SECTION_KEY_CANONICAL_MAP.get(token, token)


def looks_like_section_marker_token(token: str) -> bool:
    if not token:
        return False
    if len(token) < 3 or len(token) > 80:
        return False
    if token.isdigit():
        return False
    if not re.fullmatch(r"[A-Z][A-Z0-9_]+", token):
        return False
    return True


def extract_species_hint(text: str) -> set[str]:
    if not isinstance(text, str):
        return set()
    value = normalize_text(text).lower()
    hints = set()
    if "cani" in value or " dog" in value or " dogs" in value:
        hints.add("cani")
    if "gatti" in value or " cat" in value or " cats" in value:
        hints.add("gatti")
    return hints


def species_compatible(species_a: set[str], species_b: set[str]) -> bool:
    if not species_a or not species_b:
        return True
    return bool(species_a.intersection(species_b))


def is_section_marker_token(value: str) -> str:
    canonical = canonicalize_section_key(value)
    if not canonical:
        return ""
    if canonical in _SECTION_KEY_RECOGNIZED:
        return canonical
    if looks_like_section_marker_token(canonical):
        return canonical
    return ""


def _clean_section_noise(value: str) -> str:
    if not value:
        return ""
    value = re.sub(r"^[\s/&|]+", "", value)
    value = re.sub(r"[\s/&|]+$", "", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value


def _section_value_is_noise(value: str) -> bool:
    if not value:
        return True
    return _clean_section_noise(value).upper() in _SECTION_NOISE_VALUES


def _section_text_language(text: str) -> str:
    tokens = re.findall(r"[a-zÃ Ã¨Ã©Ã¬Ã²Ã¹]+", normalize_text(text).lower())
    if not tokens:
        return ""
    it_hits = sum(1 for token in tokens if token in ITALIAN_WORD_HINTS)
    en_hits = sum(1 for token in tokens if token in ENGLISH_WORD_HINTS)
    if it_hits >= en_hits * 2:
        return "it"
    if en_hits >= it_hits * 2:
        return "en"
    return ""


def _merge_section_fragment(existing: str, incoming: str) -> str:
    if not existing:
        return incoming
    if not incoming:
        return existing
    existing_lang = _section_text_language(existing)
    incoming_lang = _section_text_language(incoming)
    if existing_lang == "it" and incoming_lang == "en":
        return existing
    if existing_lang == "en" and incoming_lang == "it":
        return incoming
    return _clean_section_noise(existing + " " + incoming).strip()


def _split_section_markers(raw: str, canonical_key: str) -> list[tuple[int, int, str]]:
    boundaries: list[tuple[int, int, str]] = []

    for match in _SECTION_SPLIT_RE.finditer(raw):
        next_key = is_section_marker_token(match.group(1))
        if not next_key:
            continue
        boundaries.append((match.start(), match.end(), next_key))

    for match in _INLINE_SECTION_SPLIT_RE.finditer(raw):
        next_key = canonicalize_section_key(match.group(1))
        if not next_key:
            continue
        canonical = SECTION_KEY_CANONICAL_MAP.get(next_key, next_key)
        boundaries.append((match.start(1), match.end(1), canonical))

    return sorted(boundaries, key=lambda item: item[0])


def split_section_value(section_key: str, section_value: Any) -> list[tuple[str, str]]:
    canonical_key = canonicalize_section_key(section_key)
    if not canonical_key:
        return []

    raw = normalize_text(section_value)
    if not raw:
        return []

    markers = _split_section_markers(raw, canonical_key)
    if not markers:
        if _section_value_is_noise(raw):
            return []
        return [(canonical_key, raw)]

    out: list[tuple[str, str]] = []
    active_key = canonical_key
    start = 0
    last_pos = 0
    for start_pos, end_pos, next_key in markers:
        if start_pos < last_pos:
            continue
        chunk = _clean_section_noise(raw[start:start_pos])
        if not _section_value_is_noise(chunk):
            out.append((active_key, chunk))
        active_key = next_key
        start = end_pos
        last_pos = end_pos

    tail = _clean_section_noise(raw[start:])
    if not _section_value_is_noise(tail):
        out.append((active_key, tail))

    if not out:
        return []
    return out


def build_full_text_from_sections(sezioni: Dict[str, str]) -> str:
    if not isinstance(sezioni, dict):
        return ""

    parts: list[str] = []
    for section_key, section_value in sezioni.items():
        text = normalize_text(section_value)
        if not text:
            continue
        parts.append(f"[{section_key}]\n{text}")
    return "\n\n".join(parts)


@dataclass
class FieldScore:
    value: Any
    score: int
    weight: int
    source_file: str


@dataclass
class EntryRecord:
    entry: Dict[str, Any]
    source_weight: int
    species: set[str] = field(default_factory=set)
    field_scores: Dict[str, FieldScore] = field(default_factory=dict)
    section_scores: Dict[str, FieldScore] = field(default_factory=dict)
    sources: List[str] = field(default_factory=list)
    aliases: set[str] = field(default_factory=set)


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    if not isinstance(value, str):
        value = str(value)
    value = value.strip()
    value = re.sub(r"\s+", " ", value)
    return value


def normalize_entry_name(value: Any) -> str:
    if value is None:
        return ""
    text = normalize_text(value)
    if not text:
        return ""

    text = text.strip()
    text = re.sub(r"\r?\n+", " ", text)
    text = re.sub(r"\bonline\b\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^dispensa[^\n]*?\s+online\s+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^dispensa[^\n]*\s+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^(?:index|indice|basi|basic|basics|table of contents)\b.*$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^(?:page|pagina)\s*:\s*\d+.*\|.*$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^e\s+(?=[A-Za-zÀ-ÖØ-öø-ÿ])", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*(?:[:\-.–—]\s*)?(?:continua|continued)\b.*$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\(\s*(?:continua|continued|online)\s*\)", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\[\s*(?:continua|continued|online)\s*\]", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^[\s\(\[\]–—,:-]+|[\s\(\[\]–—,:-]+$", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s+", " ", text)
    text = text.strip(" -â€“â—")
    return text


def normalize_entry_name_key(value: Any) -> str:
    return normalize_key(normalize_entry_name(value))

def normalize_key(value: str) -> str:
    if not isinstance(value, str):
        value = str(value or "")
    value = value.strip().lower()
    value = value.replace("â€™", "'")
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r"[^a-z0-9]+", " ", value)
    value = value.strip()
    return value


def normalize_name_signature(value: Any) -> str:
    text = normalize_text(value)
    if not text:
        return ""

    text = normalize_entry_name(text)
    text = re.sub(r"\([^)]*\)", " ", text.lower())
    text = re.sub(r"\b(?:cio[eÃ¨]|ovvero)\b.*$", "", text)
    text = re.sub(r"\b(?:index|indice|bas[ei]?|basi)\b.*$", "", text)
    text = re.sub(r"\b(?:unisci|merge)\b", "", text)

    return normalize_key(text).strip()


def is_likely_header_entry_name(name: Any) -> bool:
    text = normalize_text(name)
    if not text:
        return False
    normalized = text.lower().strip()
    if normalized in {"basi", "basics", "index", "indice", "table of contents", "contents", "indice analitico"}:
        return True
    if re.search(r"\b(?:pagina|page)\s*:\s*\d+.*\b(?:tipo|type)\s*:", normalized):
        return True
    if re.search(r"\b(?:class|classe)\b.*\b(?:principio|principle)\b.*\b(?:genere|genus)\b.*\b(?:specie|species)\b.*\b(?:nomi|common)\b", normalized):
        return True
    if re.search(r"\b(?:class|classe)\b.*\b(?:principio|principle)\b.*\b(?:clinico|clinical)\b.*\b(?:trattamento|treatment)\b", normalized):
        return True
    if normalized.startswith("and ") and " contents" in normalized:
        return True
    n = normalize_key(text)
    if not n:
        return False
    if " " not in n:
        return False
    if len(n.split()) < 6:
        return False

    it_hits = sum(1 for token in HEADER_SIGNATURE_TOKENS_IT if f" {token} " in f" {n} ")
    en_hits = sum(1 for token in HEADER_SIGNATURE_TOKENS_EN if f" {token} " in f" {n} ")
    if it_hits >= 5 or en_hits >= 5:
        return True

    has_italian_combo = ("classe" in n or "class" in n) and ("principio" in n or "principle" in n) and ("specie" in n or "species" in n) and ("nomi" in n or "common" in n)
    has_clinical_combo = ("classe" in n or "class" in n or "principio" in n) and ("clinico" in n or "clinical" in n or "segni" in n) and ("trattamento" in n or "treatment" in n)
    return has_italian_combo or has_clinical_combo


def normalize_source(source: str) -> str:
    if not source:
        return ""
    return normalize_key(source)


def parse_page(value: Any) -> int | None:
    if isinstance(value, int):
        return value
    if value is None:
        return None
    s = normalize_text(value)
    if not s:
        return None
    m = re.search(r"\d+", s)
    if not m:
        return None
    try:
        return int(m.group())
    except ValueError:
        return None


def value_score(value: Any) -> int:
    if value is None:
        return 0
    if isinstance(value, dict):
        return sum(value_score(v) for v in value.values()) + len(value)
    if isinstance(value, (list, tuple)):
        return sum(value_score(v) for v in value) + len(value)
    text = normalize_text(value)
    if not text:
        return 0
    return len(text)


def infer_file_weight(stem: str) -> int:
    name = stem.lower()
    weight = 20

    # PrioritÃ  per iterazioni piÃ¹ recenti
    if "v7" in name:
        weight += 90
    elif "v6" in name:
        weight += 75
    elif "v5" in name:
        weight += 60
    elif "v4" in name:
        weight += 50
    elif "v3" in name:
        weight += 40
    elif "v2" in name:
        weight += 35

    if "italiano" in name:
        weight += 25
    if "tradotto" in name:
        weight += 12
    if "tradu" in name:
        weight += 8
    if "aggiornato" in name:
        weight += 15
    if "pulito" in name:
        weight += 12
    if "rimappato" in name:
        weight += 8
    if "con_fonti" in name:
        weight += 6
    if "inline" in name:
        weight += 4
    if "farmaci" in name:
        weight += 8

    # PenalitÃ  per file palesemente non autoritativi
    if any(token in name for token in ["backup", "before", "_test", "auto", "issues"]):
        weight -= 15
    return max(weight, 1)


def detect_language(name: str, sections: Dict[str, str], text: str | None) -> str:
    # euristica molto semplice
    sample = f"{name} {text or ''}"
    sample = normalize_text(sample).lower()
    if re.search(r"[Ã Ã¨Ã©Ã¬Ã²Ã¹Ã©Ã§]", sample):
        return "it"
    if any(token in sample for token in ("the ", "and ", " of ", " with ", " to ")):
        return "en"
    if sections:
        sample_sections = " ".join(normalize_text(k) + " " + normalize_text(v) for k, v in sections.items() if isinstance(k, str))
        sample_sections = sample_sections.lower()
        if re.search(r"[Ã Ã¨Ã©Ã¬Ã²Ã¹Ã©Ã§]", sample_sections):
            return "it"
        if any(token in sample_sections for token in ("the ", " and ", " with ")):
            return "en"
    return "it"


def normalize_sections(raw_sections: Any) -> Dict[str, str]:
    if not isinstance(raw_sections, dict):
        return {}
    out: Dict[str, str] = {}
    for key, value in raw_sections.items():
        if not isinstance(key, str):
            continue
        if value is None:
            continue
        for canon_key, piece in split_section_value(key, value):
            if not piece:
                continue
            merged = _merge_section_fragment(out.get(canon_key, ""), piece)
            out[canon_key] = merged
    return out


def first_non_empty(*values: Any) -> str:
    for value in values:
        if value is None:
            continue
        if isinstance(value, str):
            text = value.strip()
        else:
            text = str(value).strip()
        if text:
            return text
    return ""


def normalize_source_candidates(metadata: Dict[str, Any] | None, item_source: Any, path: Path) -> str:
    candidates = [item_source]
    if isinstance(metadata, dict):
        candidates.extend(
            [
                metadata.get("fonte"),
                metadata.get("source"),
                metadata.get("title"),
                metadata.get("titolo_italiano"),
                metadata.get("publisher"),
            ]
        )
    for value in candidates:
        source_name = first_non_empty(value)
        if source_name:
            return source_name
    return path.stem


def collect_record_aliases(record: Dict[str, Any]) -> set[str]:
    aliases: set[str] = set()
    for key in (
        "nome",
        "name",
        "nome_italiano",
        "title",
        "nome_canonico",
        "name_originale",
    ):
        value = record.get(key)
        if value is None:
            continue
        if not isinstance(value, str):
            value = str(value)
        alias = normalize_key(value)
        if alias:
            aliases.add(alias)
    return aliases


def entry_group_key(source_key: str, page: int | None, name_key: str) -> str:
    if page is None:
        return f"{source_key}||{name_key}"
    return f"{source_key}|{page}|{name_key}"


def extract_records_from_db(
    path: Path,
    content: Dict[str, Any],
    file_weight: int,
    is_base: bool,
) -> tuple[list[Dict[str, Any]], Dict[str, Any], bool]:
    records: list[Dict[str, Any]] = []
    use_entries = False
    if isinstance(content.get("voci"), list):
        raw = content.get("voci") or []
        kind = "voci"
    elif isinstance(content.get("entries"), list):
        raw = content.get("entries") or []
        kind = "entries"
        use_entries = True
    else:
        return records, {}, False

    metadata = content.get("metadata")
    source_default = None
    if isinstance(metadata, dict):
        source_default = metadata.get("fonte") or metadata.get("source") or metadata.get("title") or metadata.get("titolo_italiano")

    for item in raw:
        if not isinstance(item, dict):
            continue

        if use_entries:
            source_name = item.get("source") or source_default or ""
            page = parse_page(item.get("page_number"))
            name = normalize_entry_name(item.get("name", ""))
            sections = normalize_sections(item.get("sections", {}))
            text = item.get("full_text")
            text_original = item.get("full_text_originale")
            item_type = item.get("content_type")
        else:
            source_name = item.get("fonte") or source_default or ""
            page = parse_page(item.get("numero_pagina"))
            name = normalize_entry_name(item.get("nome", ""))
            sections = normalize_sections(item.get("sezioni", {}))
            text = item.get("testo_completo")
            text_original = item.get("testo_completo_originale")
            item_type = item.get("tipo_contenuto")

        source_name = normalize_source_candidates(metadata if isinstance(metadata, dict) else None, source_name, path)
        lang = detect_language(normalize_text(name), sections, normalize_text(text or text_original))
        if use_entries and lang == "it":
            lang = "en"
        source_key = normalize_source(source_name)
        name_key = normalize_entry_name_key(name) if isinstance(name, str) else ""

        rec: Dict[str, Any] = {
            "numero_pagina": page if page is not None else None,
            "nome": normalize_text(name),
            "tipo_contenuto": item_type if item_type is not None else None,
            "testo_completo": normalize_text(text),
            "sezioni": sections,
            "source_file": str(path),
            "fonte": source_name,
            "sorgente_chiave": source_key,
            "nome_originale": item.get("nome_originale") if not use_entries else None,
            "nome_originale_inglese": item.get("name") if use_entries else None,
            "testo_completo_originale": text_original,
            "id": item.get("id"),
            "pagina_originale": item.get("pagina_originale"),
            "page_number": page if use_entries else item.get("page_number"),
            "source_file_name": path.name,
            "source_weight": file_weight,
            "source_language": lang,
        }

        if use_entries and rec.get("nome") and "nome_originale" not in item:
            rec["nome_originale"] = item.get("name")
        if use_entries:
            rec["nome_originale"] = normalize_text(item.get("name"))
            rec["numero_pagina"] = page
            rec["testo_completo"] = normalize_text(item.get("full_text"))
            rec["tipo_contenuto"] = item.get("content_type")
            rec["sezioni"] = sections
            if item_type is None:
                rec["tipo_contenuto"] = item.get("content_type")

        # Normalizza campi nulli
        rec = {k: v for k, v in rec.items() if v not in (None, "", [])}
        if is_likely_header_entry_name(rec.get("nome")):
            continue
        if not rec.get("nome"):
            continue
        rec["sorgente_chiave"] = source_key
        rec["nome_chiave"] = name_key

        if "numero_pagina" not in rec:
            continue

        if not is_base and not use_entries and "nome" not in rec:
            continue

        if isinstance(sections, dict):
            records.append(rec)

    return records, metadata if isinstance(metadata, dict) else {}, True


def source_key_for_group(record: Dict[str, Any]) -> str:
    return f"{record.get('sorgente_chiave')}|{record.get('numero_pagina')}"


def merge_field(
    entry_record: EntryRecord,
    field_name: str,
    value: Any,
    source_weight: int,
    source_file: str,
) -> bool:
    score = value_score(value)
    if score <= 0:
        return False

    current = entry_record.field_scores.get(field_name)
    if current is None or score > current.score or (score == current.score and source_weight > current.weight):
        entry_record.entry[field_name] = value
        entry_record.field_scores[field_name] = FieldScore(value=value, score=score, weight=source_weight, source_file=source_file)
        return True
    return False


def merge_sections(
    entry_record: EntryRecord,
    sections: Dict[str, str],
    source_weight: int,
    source_file: str,
) -> int:
    if not sections:
        return 0
    changed = 0
    entry_sections = entry_record.entry.setdefault("sezioni", {})
    if not isinstance(entry_sections, dict):
        entry_sections = {}
        entry_record.entry["sezioni"] = entry_sections

    for section, value in list(sections.items()):
        section = canonicalize_section_key(section)
        if not section:
            continue
        score = value_score(value)
        if score <= 0:
            continue
        if _section_value_is_noise(value):
            continue
        current = entry_record.section_scores.get(section)
        current_value = entry_sections.get(section, "")
        current_lang = _section_text_language(current_value)
        incoming_lang = _section_text_language(value)
        if current is not None:
            if current_lang == "it" and incoming_lang == "en":
                continue

        replace_by_language = current is not None and current_lang == "en" and incoming_lang == "it"
        if (
            current is None
            or replace_by_language
            or score > current.score
            or (score == current.score and source_weight > current.weight)
        ):
            if replace_by_language:
                entry_sections[section] = _merge_section_fragment(current_value, value)
                changed += 1 if entry_sections[section] != current_value else 0
            elif entry_sections.get(section) != value:
                entry_sections[section] = value
                changed += 1
            entry_record.section_scores[section] = FieldScore(
                value=value,
                score=score,
                weight=source_weight,
                source_file=source_file,
            )
    return changed


def merge_record(
    entry_map: Dict[str, EntryRecord],
    rec: Dict[str, Any],
    source_weight: int,
) -> tuple[bool, bool]:
    source_key = rec.get("sorgente_chiave") or ""
    page = rec.get("numero_pagina")
    if not isinstance(page, int):
        page = None
    name = rec.get("nome", "")
    if not isinstance(name, str):
        name = ""
    name_key = normalize_entry_name_key(name)
    name_signature = normalize_name_signature(name)
    rec_species = extract_species_hint(rec.get("nome", ""))
    rec_aliases = collect_record_aliases(rec)
    key = entry_group_key(source_key, page, name_key)

    updated = False
    added = False

    if key not in entry_map:
        # prova a riusare una chiave con alias simili (lingua diversa / sinonimi)
        fallback = None
        for existing_key, existing in entry_map.items():
            existing_species = existing.species
            if not species_compatible(existing_species, rec_species):
                continue

            existing_page = existing.entry.get("numero_pagina")
            if not isinstance(existing_page, int):
                continue

            existing_name = existing_key.rsplit("|", 1)[-1]
            existing_signature = normalize_name_signature(existing_name)
            if existing_signature and name_signature and existing_signature == name_signature and existing.entry.get("sorgente_chiave") == source_key:
                fallback = existing_key
                break

            if page is None:
                continue
            if abs(existing_page - page) > 6:
                continue

            same_source = existing.entry.get("sorgente_chiave") == source_key
            if not same_source and abs(existing_page - page) > 6:
                continue

            existing_aliases = existing.aliases
            if rec_aliases and existing_aliases.intersection(rec_aliases):
                fallback = existing_key
                break

            existing_signature = normalize_name_signature(existing_name)
            if existing_signature and name_signature and existing_signature == name_signature:
                fallback = existing_key
                break

            ratio_sig = SequenceMatcher(None, existing_signature, name_signature).ratio() if existing_signature and name_signature else 0.0
            if ratio_sig >= 0.90 and (not rec_aliases or abs(existing_page - page) <= 6):
                fallback = existing_key
                break

            ratio = SequenceMatcher(None, existing_name, name).ratio() if existing_name and name else 0.0
            if ratio >= 0.94 and (not rec_aliases or abs(existing_page - page) <= 6):
                fallback = existing_key
                break

            # fallback conservativo: match "near duplicate" con stesso prefisso source+pagina
            if same_source and ratio_sig >= 0.88:
                fallback = existing_key
                break

        if fallback is not None:
            key = fallback
        else:
            if isinstance(rec, dict):
                entry = {k: v for k, v in rec.items() if k != "nome_chiave"}
                entry_map[key] = EntryRecord(
                    entry=entry,
                    species=set(rec_species),
                    source_weight=source_weight,
                    field_scores={},
                    section_scores={},
                    sources=[str(rec.get("source_file_name") or rec.get("source_file"))],
                    aliases=set(rec_aliases),
                )
                added = True
                # inizializza punteggi
                for fname in STRING_FIELDS | SECTION_TEXT_FIELDS | {"id", "page_number", "content_type"}:
                    if fname in entry:
                        merge_field(entry_map[key], fname, entry.get(fname), source_weight, str(rec.get("source_file_name") or rec.get("source_file")))
                merge_sections(
                    entry_map[key],
                    entry.get("sezioni", {}),
                    source_weight,
                    str(rec.get("source_file_name") or rec.get("source_file")),
                )
                return added, updated
            return added, updated

    existing = entry_map[key]
    existing.species.update(rec_species)
    if rec_aliases:
        existing.aliases.update(rec_aliases)
    existing.sources.append(str(rec.get("source_file_name") or rec.get("source_file")))
    src_file = str(rec.get("source_file_name") or rec.get("source_file"))

    for field_name, value in rec.items():
        if field_name in {"source_file", "nome_chiave", "sorgente_chiave", "source_file_name", "source_weight"}:
            continue
        if field_name == "sezioni":
            continue
        if field_name in STRING_FIELDS or field_name.startswith("testo_") or field_name in KEEP_FIELD_SCORES:
            changed = merge_field(existing, field_name, value, source_weight, src_file)
            updated = updated or changed
        else:
            if field_name not in existing.entry or existing.entry[field_name] in (None, "", []):
                existing.entry[field_name] = value
                existing.field_scores[field_name] = FieldScore(
                    value=value,
                    score=value_score(value),
                    weight=source_weight,
                    source_file=src_file,
                )
                updated = True
            elif field_name == "nome" and isinstance(value, str):
                # in caso di migliorie sul nome, valuta anche confronto per lunghezza
                changed = merge_field(existing, field_name, value, source_weight, src_file)
                updated = updated or changed

    sections = rec.get("sezioni")
    if isinstance(sections, dict):
        updated = updated or bool(merge_sections(existing, sections, source_weight, src_file))

    # aggiorna punteggi base (source)
    if source_weight > existing.source_weight:
        existing.source_weight = source_weight
    return added, updated


def update_sections_map(metadata: Dict[str, Any], all_sections: Iterable[str], added_sections: Iterable[str]) -> Dict[str, Any]:
    if not isinstance(metadata, dict):
        metadata = {}
    sezioni = metadata.get("sezioni_disponibili")
    if not isinstance(sezioni, dict):
        sezioni = {"italiano": [], "inglese": [], "mappatura": {}}

    mapping = sezioni.get("mappatura")
    if not isinstance(mapping, dict):
        mapping = {}

    italian = set()
    english = set()
    for key in mapping:
        if isinstance(mapping[key], str):
            italian.add(mapping[key])
        if isinstance(key, str):
            english.add(key)

    for sec in all_sections:
        if not sec:
            continue
        sec = normalize_text(sec)
        if sec not in mapping and sec not in english and sec not in italian:
            mapping[sec] = sec

    sezioni["mappatura"] = dict(sorted(mapping.items(), key=lambda kv: kv[0]))
    sezioni["italiano"] = sorted(set(italian) | {k for k in mapping.values() if k and k not in english})
    sezioni["inglese"] = sorted(set(english) | set(mapping.keys()))
    metadata["sezioni_disponibili"] = sezioni
    return metadata


def merge_all_databases(root: Path, base_path: Path, output_path: Path, report_path: Path) -> dict[str, Any]:
    files = sorted(root.glob("*.json"))
    stats: Dict[str, Any] = {
        "start": utc_now(),
        "base": str(base_path),
        "files_totali": len(files),
        "files_processati": 0,
        "files_saltati_parse_error": 0,
        "files_non_db_like": 0,
        "voci_trovate": 0,
        "entries_trovate": 0,
        "entry_aggiunte": 0,
        "entry_aggiornate": 0,
        "entry_da_base": 0,
        "file_righe": [],
        "fonti": {},
    }

    # carica base
    if not base_path.exists():
        raise SystemExit(f"Base non trovata: {base_path}")
    base_content = json.loads(base_path.read_text(encoding="utf-8"))
    if not isinstance(base_content, dict):
        raise SystemExit("Base non nel formato atteso dict.")
    base_list = base_content.get("voci")
    if not isinstance(base_list, list):
        raise SystemExit("Base non contiene 'voci'.")

    entry_map: Dict[str, EntryRecord] = {}
    base_metadata = base_content.get("metadata")
    base_source = None
    if isinstance(base_metadata, dict):
        base_source = (
            base_metadata.get("fonte")
            or base_metadata.get("source")
            or base_metadata.get("title")
            or base_metadata.get("titolo_italiano")
            or None
        )
    for rec in base_list:
        if not isinstance(rec, dict):
            continue
        base_name = normalize_entry_name(rec.get("nome", ""))
        if base_name:
            rec["nome"] = base_name
        rec = {k: v for k, v in rec.items() if v not in (None, "", [])}
        rec["sorgente_chiave"] = normalize_source(
            normalize_source_candidates(base_metadata if isinstance(base_metadata, dict) else None, rec.get("fonte"), base_path)
        )
        source_name = rec.get("sorgente_chiave")
        if not source_name and base_source:
            source_name = normalize_source(base_source)
            rec["sorgente_chiave"] = source_name
        if not source_name and base_path:
            rec["sorgente_chiave"] = normalize_source(base_path.stem)

        rec["source_file"] = str(base_path)
        rec["source_file_name"] = base_path.name
        rec["source_weight"] = 180
        rec["source_language"] = "it"
        rec["nome_chiave"] = normalize_entry_name_key(rec.get("nome", ""))
        page = parse_page(rec.get("numero_pagina"))
        if page is None:
            continue
        if is_likely_header_entry_name(rec.get("nome")):
            continue
        rec["numero_pagina"] = page
        rec.setdefault("sezioni", normalize_sections(rec.get("sezioni")))
        rec.setdefault("fonte", rec.get("fonte") or "Blackwell")
        if not rec.get("nome"):
            continue
        merge_record(entry_map, rec, 180)
        stats["entry_da_base"] += 1

    # Elabora tutti i file JSON
    file_infos: List[Tuple[int, Path, str]] = []
    for f in files:
        if f == base_path:
            priority = 180
        else:
            priority = infer_file_weight(f.stem)
        file_infos.append((priority, f, "base" if f == base_path else "altro"))

    file_infos.sort(key=lambda item: item[0], reverse=True)

    for priority, path, _ in file_infos:
        if path.name == base_path.name:
            continue

        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            stats["files_saltati_parse_error"] += 1
            continue

        if not isinstance(raw, dict):
            stats["files_non_db_like"] += 1
            continue

        recs, meta, is_db_like = extract_records_from_db(path, raw, priority, is_base=False)
        if not is_db_like:
            stats["files_non_db_like"] += 1
            continue

        if not isinstance(meta, dict):
            meta = {}
        src = meta.get("fonte") or meta.get("source") or meta.get("title") or meta.get("titolo_italiano") or path.stem
        stats["files_processati"] += 1
        stats["file_righe"].append(
            {
                "file": path.name,
                "peso": priority,
                "voci": len(recs),
                "source": src,
            }
        )
        stats["fonti"][path.name] = {
            "peso": priority,
            "source": src,
            "entries": len(recs),
        }

        if path.name.endswith("veterinary_database.json"):
            stats["entries_trovate"] += len(recs)
        else:
            stats["voci_trovate"] += len(recs)

        for rec in recs:
            added, updated = merge_record(entry_map, rec, priority)
            if added:
                stats["entry_aggiunte"] += 1
            if updated:
                stats["entry_aggiornate"] += 1

    merged_sections = set()
    for record in entry_map.values():
        merged_sections.update((record.entry.get("sezioni") or {}).keys())

    # Output finale
    merged_entries = []
    for rec in entry_map.values():
        entry = rec.entry
        if not isinstance(entry.get("sezioni"), dict):
            entry["sezioni"] = {}
        else:
            entry["sezioni"] = normalize_sections(entry.get("sezioni"))
        if isinstance(entry.get("sezioni"), dict):
            rebuilt_full_text = build_full_text_from_sections(entry["sezioni"])
            if rebuilt_full_text:
                entry["testo_completo"] = rebuilt_full_text
        sources = list(rec.sources)
        source_file = entry.get("source_file")
        source_name = entry.get("source_file_name")
        if isinstance(source_file, str) and source_file:
            sources.append(source_file)
        if isinstance(source_name, str) and source_name:
            sources.append(source_name)
        sources = sorted(set(sources))
        if not sources:
            sources = [Path("unknown").name]
        entry["__fonte_merge"] = sources
        entry["__peso_merge"] = rec.source_weight
        merged_entries.append(entry)

    merged_entries.sort(
        key=lambda e: (
            int(e.get("numero_pagina") or 0),
            str(e.get("fonte", "")),
            str(e.get("nome", "")),
        )
    )

    out_metadata = dict(base_content.get("metadata", {}) or {})
    out_metadata["versione"] = "unificato"
    out_metadata["unione_data"] = utc_now()
    out_metadata["unione_file_base"] = str(base_path)
    out_metadata["unione_totale_voci"] = len(merged_entries)
    out_metadata["unione_file_input"] = len(stats["file_righe"])
    out_metadata["unione_fonti"] = len(stats["fonti"])

    out_metadata = update_sections_map(out_metadata, merged_sections, merged_sections)

    output = {
        "metadata": out_metadata,
        "sezioni_disponibili": out_metadata.get("sezioni_disponibili", {}),
        "voci": merged_entries,
    }
    output["metadata"]["totale_voci"] = len(merged_entries)

    output_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")

    stats["files_processati"] = len(stats["file_righe"])
    stats["end"] = utc_now()
    report = {
        "stats": stats,
        "output": str(output_path),
        "output_entries": len(merged_entries),
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Unisce tutti i database JSON compatibili.")
    ap.add_argument(
        "-b",
        "--base",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json",
        help="Database base da cui mantenere la struttura.",
    )
    ap.add_argument(
        "-o",
        "--output",
        default="veterinary_database_unificato.json",
        help="File JSON unificato.",
    )
    ap.add_argument(
        "-r",
        "--report",
        default="unifica_tutti_report.json",
        help="Report JSON dell'unione.",
    )
    ap.add_argument(
        "--root",
        default=".",
        help="Percorso radice dove leggere i .json.",
    )
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    base_path = (root / args.base).resolve()
    output_path = (root / args.output).resolve()
    report_path = (root / args.report).resolve()
    merge_all_databases(root, base_path, output_path, report_path)
    print(f"[OK] Generato: {output_path}")
    print(f"[OK] Report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

