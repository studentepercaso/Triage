#!/usr/bin/env python3
import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from bibliography_mapping import (
    mapping_policy_declared as shared_mapping_policy_declared,
    name_gate_ok as shared_name_gate_ok,
    score_target_sections as shared_score_target_sections,
    synchronize_entry_sources,
    validate_mapping_policy as shared_validate_mapping_policy,
    validate_unique_source_ids as shared_validate_unique_source_ids,
)


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


WORD_RE = re.compile(r"[a-z0-9àèéìòù]+", re.IGNORECASE)
NOISE_NAME_RE = re.compile(r"(blackwell|wiley|lippincott|library of congress|isbn|lccn|this edition|published|©)", re.IGNORECASE)


STOPWORDS_IT = {
    "a",
    "ad",
    "al",
    "alla",
    "allo",
    "ai",
    "agli",
    "alle",
    "anche",
    "ancora",
    "avere",
    "che",
    "chi",
    "ci",
    "coi",
    "come",
    "con",
    "cui",
    "da",
    "dal",
    "dalla",
    "dallo",
    "dai",
    "dagli",
    "dalle",
    "de",
    "dei",
    "del",
    "della",
    "dello",
    "dall",
    "dell",
    "nell",
    "sull",
    "dentro",
    "di",
    "dopo",
    "dove",
    "e",
    "ed",
    "era",
    "erano",
    "essere",
    "fa",
    "fai",
    "fanno",
    "fare",
    "fu",
    "gli",
    "ha",
    "hai",
    "hanno",
    "ho",
    "i",
    "il",
    "in",
    "io",
    "la",
    "le",
    "lei",
    "li",
    "lo",
    "loro",
    "lui",
    "ma",
    "mi",
    "mia",
    "mie",
    "miei",
    "mio",
    "ne",
    "nei",
    "nel",
    "nella",
    "nello",
    "no",
    "non",
    "noi",
    "nostra",
    "nostre",
    "nostri",
    "nostro",
    "o",
    "ogni",
    "per",
    "pero",
    "piu",
    "poi",
    "quale",
    "quali",
    "quando",
    "quanti",
    "quanto",
    "quasi",
    "quella",
    "quelle",
    "quelli",
    "quello",
    "questa",
    "queste",
    "questi",
    "questo",
    "qui",
    "quindi",
    "se",
    "sei",
    "si",
    "sia",
    "siamo",
    "siete",
    "solo",
    "sono",
    "su",
    "sul",
    "sulla",
    "sullo",
    "sui",
    "sugli",
    "sulle",
    "tra",
    "un",
    "una",
    "uno",
    "vi",
    "voi",
    # termini molto frequenti/rumorosi (specie e marker di impaginazione)
    "cane",
    "cani",
    "gatto",
    "gatti",
    "cucciolo",
    "cuccioli",
    "gattino",
    "gattini",
    "animale",
    "animali",
    "paziente",
    "pazienti",
    "continua",
    "online",
}

STOPWORDS_EN = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "but",
    "by",
    "for",
    "from",
    "has",
    "have",
    "he",
    "her",
    "his",
    "i",
    "in",
    "into",
    "is",
    "it",
    "its",
    "may",
    "more",
    "most",
    "no",
    "not",
    "of",
    "on",
    "or",
    "our",
    "out",
    "per",
    "s",
    "she",
    "should",
    "so",
    "such",
    "than",
    "that",
    "the",
    "their",
    "them",
    "then",
    "there",
    "these",
    "they",
    "this",
    "those",
    "to",
    "too",
    "under",
    "up",
    "use",
    "was",
    "we",
    "were",
    "what",
    "when",
    "which",
    "who",
    "will",
    "with",
    "you",
    "your",
    # very common/noisy domain terms
    "cat",
    "cats",
    "dog",
    "dogs",
    "canine",
    "feline",
    "continued",
    "online",
    "page",
    "pages",
}

STOPWORDS = STOPWORDS_IT | STOPWORDS_EN


# Ancora "clinica": per ridurre match rumorosi, richiediamo che il *titolo* della voce
# contenga almeno un termine coerente con la categoria della fonte.
# Nota: usiamo prefissi (stem semplici) per gestire plurali/suffissi e varianti.
CATEGORY_TITLE_PREFIXES: Dict[str, List[str]] = {
    "vaccinazioni": [
        "vaccin",
        "leptosp",
        "parvo",
        "cimur",
        "panleuco",
        "rabb",
        "herpes",
        "calic",
        "adenov",
        "felv",
        "fiv",
        "influenza",
        "coronav",
        "bordet",
    ],
    "odontoiatria": [
        "dent",
        "odont",
        "parodont",
        "periodont",
        "gengiv",
        "stomat",
        "orale",
        "mandib",
        "mascell",
        "malocclus",
        "tartar",
        "placc",
        "alitos",
        "riassorb",
    ],
    "nutrizione": [
        "nutriz",
        "obes",
        "dieta",
        "peso",
        "aliment",
        "anoress",
        "cache",
        "bcs",
        "mcs",
    ],
    "endoscopia/biopsia": [
        "endosc",
        "biops",
        "istopat",
        "gastro",
        "gast",
        "enter",
        "intestin",
        "colit",
        "diarr",
        "vomit",
        "reflus",
        "gastr",
    ],
    "laboratorio/diagnostica": [
        "biochim",
        "urina",
        "urin",
        "emato",
        "cbc",
        "laborator",
        "diagnost",
        "test",
        "sierolog",
    ],
}


def title_gate_ok(category: str, name_tokens: set[str]) -> bool:
    prefixes = CATEGORY_TITLE_PREFIXES.get(category) or []
    if not prefixes:
        return True
    for t in name_tokens:
        for p in prefixes:
            if t.startswith(p):
                return True
    return False


def tokenize(text: str) -> List[str]:
    return [m.group(0).lower() for m in WORD_RE.finditer(text or "")]


def tokenize_nostop(text: str, min_len: int = 4) -> List[str]:
    out: List[str] = []
    for t in tokenize(text):
        if len(t) < min_len:
            continue
        if t.isdigit():
            continue
        if t in STOPWORDS:
            continue
        out.append(t)
    return out


def md_cell(s: str, max_len: Optional[int] = None) -> str:
    s = (s or "").replace("\n", " ").replace("|", "\\|").strip()
    if max_len is not None and len(s) > max_len:
        return s[: max_len - 1] + "…"
    return s


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def base_name_from_chunk(filename: str) -> str:
    m = re.match(r"^(.*)_chunk_\d{3}_tradotto_it\.json$", filename)
    if m:
        return m.group(1)
    m = re.match(r"^(.*)_tradotto_it\.json$", filename)
    if m:
        return m.group(1)
    return filename


def classify_source(title: str, base: str) -> str:
    t = (title or "").lower()
    b = (base or "").lower()
    if "laboratory-tests-and-diagnostic-procedures" in b or "laboratory tests" in t:
        return "laboratorio/diagnostica"
    if "vaccination" in t or "vaccin" in t or "vaccin" in b:
        return "vaccinazioni"
    if "dental" in t or "odont" in t or "dent" in t or "dent" in b:
        return "odontoiatria"
    if "nutri" in t or "nutrition" in t or "nutri" in b:
        return "nutrizione"
    if "endosc" in t or "biopsy" in t or "gastro" in t or "endosc" in b or "biops" in b:
        return "endoscopia/biopsia"
    if "orthopa" in t or "orthoped" in t or "ortoped" in b:
        return "ortopedia"
    return "generico"


@dataclass
class SourceDoc:
    source_id: str
    title: str
    category: str
    files: List[str]
    pages_total: int
    # top terms weights
    weights: Dict[str, float]
    # term -> set(pageNumber)
    term_pages: Dict[str, set[int]]
    url: str = ""
    canonical_url: str = ""
    doi: str = ""
    pmid: str = ""
    pmcid: str = ""
    isbn: str = ""
    year: Optional[int] = None
    source_kind: str = "file"
    title_prefixes: List[str] = field(default_factory=list)
    exclude_title_prefixes: List[str] = field(default_factory=list)
    exclude_name_patterns: List[str] = field(default_factory=list)
    exclude_name_prefixes_any: List[str] = field(default_factory=list)
    require_name_patterns_any: List[str] = field(default_factory=list)
    require_name_prefixes_any: List[str] = field(default_factory=list)
    per_source_top: Optional[int] = None
    min_score: Optional[float] = None
    target_sections: List[str] = field(default_factory=list)
    keywords: List[str] = field(default_factory=list)
    weighted_terms: Dict[str, float] = field(default_factory=dict)
    mapping_allowlist_entry_ids: List[str] = field(default_factory=list)
    candidate_entry_ids: List[str] = field(default_factory=list)
    allow_zero_mapping: bool = False
    mapping_policy_declared: bool = False
    integration_status: str = ""
    mapping_status: str = ""
    mapping_scope: str = ""
    superseded_by_source_id: str = ""
    supersedes_source_ids: List[str] = field(default_factory=list)
    supersession_scope: str = ""
    notes: str = ""
    priority: str = ""


def slugify(s: str) -> str:
    s = (s or "").strip().lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s[:80] or "fonte"


def parse_optional_int(value: Any) -> Optional[int]:
    try:
        if value is None or value == "":
            return None
        return int(value)
    except Exception:
        return None


def parse_optional_float(value: Any) -> Optional[float]:
    try:
        if value is None or value == "":
            return None
        return float(value)
    except Exception:
        return None


def unique_strings(values: List[str]) -> List[str]:
    out: List[str] = []
    seen: set[str] = set()
    for value in values:
        v = str(value or "").strip()
        if not v or v in seen:
            continue
        out.append(v)
        seen.add(v)
    return out


def title_gate_ok_for_doc(doc: "SourceDoc", raw_name: str, name_tokens: set[str]) -> bool:
    if doc.source_kind == "web":
        return shared_name_gate_ok(
            {
                "require_name_patterns_any": doc.require_name_patterns_any,
                "require_name_prefixes_any": doc.require_name_prefixes_any,
                "exclude_name_patterns": doc.exclude_name_patterns,
                "exclude_name_prefixes_any": doc.exclude_name_prefixes_any,
                "title_prefixes": doc.title_prefixes,
            },
            raw_name,
        )
    raw_name_norm = (raw_name or "").strip().lower()
    for pattern in (doc.exclude_name_patterns or []):
        if pattern and pattern in raw_name_norm:
            return False
    if doc.require_name_patterns_any and not any(
        pattern and pattern in raw_name_norm for pattern in doc.require_name_patterns_any
    ):
        return False
    for t in name_tokens:
        for p in (doc.exclude_title_prefixes or []):
            if t.startswith(p):
                return False
    prefixes = doc.title_prefixes or CATEGORY_TITLE_PREFIXES.get(doc.category) or []
    if not prefixes:
        return True
    for t in name_tokens:
        for p in prefixes:
            if t.startswith(p):
                return True
    return False


def score_web_entry(doc: "SourceDoc", entry: Dict[str, Any]) -> Tuple[float, List[str]]:
    """Usa esattamente lo scorer condiviso dalla bonifica Wave 1."""
    if doc.source_kind != "web":
        raise ValueError("score_web_entry accetta soltanto fonti web")
    source = {
        "target_sections": doc.target_sections,
        "weighted_terms": doc.weighted_terms,
        "keywords": doc.keywords,
    }
    return shared_score_target_sections(source, entry)


def build_source_doc(
    base: str,
    paths: List[Path],
    *,
    top_terms: int = 220,
    idf: Optional[Dict[str, float]] = None,
    df: Optional[Dict[str, int]] = None,
    n_entries: int = 0,
    max_df_ratio: float = 0.35,
) -> SourceDoc:
    paths_sorted = sorted(paths)
    first = safe_load_json(paths_sorted[0])
    meta = dict(first.get("metadata", {}) or {}) if isinstance(first, dict) else {}
    title = str(meta.get("title") or meta.get("titolo") or "").strip() or base
    category = classify_source(title, base)

    # Correzione: alcuni PDF hanno metadati errati. Usiamo il nome file come fallback più affidabile.
    if "laboratory-tests-and-diagnostic-procedures" in base.lower():
        category = "laboratorio/diagnostica"
        if "orthopaedic surgery" in title.lower():
            title = "Blackwell's Five-Minute Veterinary Consult: Laboratory Tests and Diagnostic Procedures"

    source_id = slugify(title) if title else slugify(base)

    term_pages: Dict[str, set[int]] = defaultdict(set)
    counts: Counter = Counter()
    pages_total = 0

    for p in paths_sorted:
        d = safe_load_json(p)
        pages = d.get("pages", []) or []
        pages_total += len(pages)
        for page in pages:
            page_num = page.get("pageNumber")
            if not isinstance(page_num, int):
                continue
            txt = str(page.get("text") or "")
            toks = tokenize_nostop(txt)
            if not toks:
                continue
            counts.update(toks)
            for t in set(toks):
                term_pages[t].add(page_num)

    # Pesatura stile TF-IDF per evitare match su termini troppo generici.
    weights_all: Dict[str, float] = {}
    for t, tf in counts.items():
        if df is not None and n_entries > 0:
            ratio = float(df.get(t, 0)) / float(n_entries)
            if ratio > max_df_ratio:
                continue
        local_idf = idf.get(t, 1.0) if idf is not None else 1.0
        weights_all[t] = math.log1p(tf) * local_idf

    top = sorted(weights_all.items(), key=lambda kv: kv[1], reverse=True)[:top_terms]
    weights = {t: w for t, w in top}

    return SourceDoc(
        source_id=source_id,
        title=title,
        category=category,
        files=[p.name for p in paths_sorted],
        pages_total=pages_total,
        weights=weights,
        term_pages=term_pages,
        source_kind="file",
    )


def build_web_source_docs(manifest_path: Path) -> List[SourceDoc]:
    data = safe_load_json(manifest_path)
    if isinstance(data, dict):
        items = data.get("sources") or []
    elif isinstance(data, list):
        items = data
    else:
        items = []

    shared_validate_unique_source_ids(items, context=f"manifest web {manifest_path}")
    docs: List[SourceDoc] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or item.get("titolo") or "").strip()
        if not title:
            continue

        category = str(item.get("category") or item.get("categoria") or "generico").strip() or "generico"
        source_id = str(item.get("id") or "").strip() or slugify(title)
        mapping_policy_declared = shared_mapping_policy_declared(item)
        if mapping_policy_declared:
            # Anche il generatore generale deve rifiutare manifest contraddittori:
            # un'allowlist non e autorizzata se status/scope/zero policy non concordano.
            shared_validate_mapping_policy(item)
        url = str(item.get("url") or "").strip()
        canonical_url = str(item.get("canonical_url") or "").strip()
        doi = str(item.get("doi") or "").strip()
        pmid = str(item.get("pmid") or "").strip()
        pmcid = str(item.get("pmcid") or "").strip()
        isbn = str(item.get("isbn") or "").strip()
        year = parse_optional_int(item.get("year") or item.get("anno"))
        default_weight = parse_optional_float(item.get("default_weight")) or 7.0
        per_source_top = parse_optional_int(item.get("per_source_top"))
        min_score = parse_optional_float(item.get("min_score"))
        title_prefixes = [
            str(x).strip().lower()
            for x in (item.get("title_prefixes") or [])
            if str(x or "").strip()
        ]
        exclude_title_prefixes = [
            str(x).strip().lower()
            for x in (item.get("exclude_title_prefixes") or [])
            if str(x or "").strip()
        ]
        exclude_name_patterns = [
            str(x).strip().lower()
            for x in (item.get("exclude_name_patterns") or [])
            if str(x or "").strip()
        ]
        exclude_name_prefixes_any = [
            str(x).strip().lower()
            for x in (item.get("exclude_name_prefixes_any") or [])
            if str(x or "").strip()
        ]
        require_name_patterns_any = [
            str(x).strip().lower()
            for x in (item.get("require_name_patterns_any") or item.get("include_name_patterns") or [])
            if str(x or "").strip()
        ]
        require_name_prefixes_any = [
            str(x).strip().lower()
            for x in (item.get("require_name_prefixes_any") or [])
            if str(x or "").strip()
        ]
        target_sections = [
            str(x).strip()
            for x in (item.get("target_sections") or item.get("sezioni_target") or [])
            if str(x or "").strip()
        ]
        notes = str(item.get("notes") or item.get("note") or "").strip()
        priority = str(item.get("priority") or item.get("priorita") or "").strip()
        mapping_allowlist_entry_ids = unique_strings(item.get("mapping_allowlist_entry_ids") or [])
        candidate_entry_ids = unique_strings(item.get("candidate_entry_ids") or [])
        allow_zero_mapping = bool(item.get("allow_zero_mapping"))
        integration_status = str(item.get("integration_status") or "").strip()
        mapping_status = str(item.get("mapping_status") or "").strip()
        mapping_scope = str(item.get("mapping_scope") or "").strip()
        superseded_by_source_id = str(item.get("superseded_by_source_id") or "").strip()
        supersedes_source_ids = unique_strings(item.get("supersedes_source_ids") or [])
        supersession_scope = str(item.get("supersession_scope") or "").strip()

        weights: Dict[str, float] = {}
        raw_keywords = [
            str(raw).strip()
            for raw in (item.get("keywords") or item.get("parole_chiave") or [])
            if str(raw or "").strip()
        ]
        for raw in raw_keywords:
            for term in tokenize_nostop(str(raw), min_len=3):
                weights[term] = max(weights.get(term, 0.0), default_weight)

        raw_weighted_terms = item.get("weighted_terms") or item.get("termini_pesati") or {}
        exact_weighted_terms: Dict[str, float] = {}
        if isinstance(raw_weighted_terms, dict):
            for raw_term, raw_weight in raw_weighted_terms.items():
                term = str(raw_term or "").strip().lower()
                if not term:
                    continue
                weight = parse_optional_float(raw_weight) or default_weight
                exact_weighted_terms[term] = weight
                weights[term] = max(weights.get(term, 0.0), weight)

        if not weights:
            continue

        docs.append(
            SourceDoc(
                source_id=source_id,
                title=title,
                category=category,
                files=[],
                pages_total=0,
                weights=weights,
                term_pages=defaultdict(set),
                url=url,
                canonical_url=canonical_url,
                doi=doi,
                pmid=pmid,
                pmcid=pmcid,
                isbn=isbn,
                year=year,
                source_kind="web",
                title_prefixes=title_prefixes,
                exclude_title_prefixes=exclude_title_prefixes,
                exclude_name_patterns=exclude_name_patterns,
                exclude_name_prefixes_any=exclude_name_prefixes_any,
                require_name_patterns_any=require_name_patterns_any,
                require_name_prefixes_any=require_name_prefixes_any,
                per_source_top=per_source_top,
                min_score=min_score,
                target_sections=target_sections,
                keywords=raw_keywords,
                weighted_terms=exact_weighted_terms,
                mapping_allowlist_entry_ids=mapping_allowlist_entry_ids,
                candidate_entry_ids=candidate_entry_ids,
                allow_zero_mapping=allow_zero_mapping,
                mapping_policy_declared=mapping_policy_declared,
                integration_status=integration_status,
                mapping_status=mapping_status,
                mapping_scope=mapping_scope,
                superseded_by_source_id=superseded_by_source_id,
                supersedes_source_ids=supersedes_source_ids,
                supersession_scope=supersession_scope,
                notes=notes,
                priority=priority,
            )
        )

    return docs


def merge_ref_lists(existing_refs: List[Dict[str, Any]], new_refs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Unisce per fonte senza perdere provenance, locator o metadati futuri.

    Le ref esistenti sono copiate integralmente. Una ref appena generata può
    aggiornare i campi autorevoli della fonte, ma l'assenza di un campo nuovo
    non cancella mai informazioni già presenti.
    """
    merged: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []

    for is_new, refs in ((False, existing_refs or []), (True, new_refs or [])):
        for ref in refs:
            if not isinstance(ref, dict):
                continue
            source_id = str(ref.get("fonte_id") or "").strip()
            if not source_id:
                continue
            if source_id not in merged:
                merged[source_id] = deepcopy(ref)
                merged[source_id]["fonte_id"] = source_id
                order.append(source_id)
                continue

            dst = merged[source_id]
            # Campi arbitrari (claim_id, locator, strutture nested, ecc.) vengono
            # preservati e acquisiti se mancanti, senza ricostruire una shape chiusa.
            for key, value in ref.items():
                if key == "fonte_id" or value in (None, "", []):
                    continue
                if key not in dst or dst.get(key) in (None, "", []):
                    dst[key] = deepcopy(value)

            # Una ref nuova è autorevole per URL, identificatori e provenance del
            # mapping; aggiorna solo i valori forniti, senza cancellare gli altri.
            if is_new:
                for key in ("url", "doi", "pmid", "pmcid", "isbn", "mapping_basis", "mapping_scope"):
                    if ref.get(key) not in (None, "", []):
                        dst[key] = deepcopy(ref[key])

            score = parse_optional_float(ref.get("score")) or 0.0
            if score > (parse_optional_float(dst.get("score")) or 0.0):
                dst["score"] = round(score, 1)

            pages = [p for p in (ref.get("pagine") or []) if isinstance(p, int)]
            if pages:
                prev_pages = [p for p in (dst.get("pagine") or []) if isinstance(p, int)]
                dst["pagine"] = sorted(set(prev_pages) | set(pages))

            terms = unique_strings(
                [str(x) for x in (dst.get("termini") or [])]
                + [str(x) for x in (ref.get("termini") or [])]
            )
            if terms:
                dst["termini"] = terms

    return [merged[source_id] for source_id in order]


def select_entry_refs(
    existing_refs: List[Dict[str, Any]],
    new_refs: List[Dict[str, Any]],
    *,
    replace_existing_refs: bool,
) -> List[Dict[str, Any]]:
    """Applica esplicitamente la semantica merge/replace della pipeline generale."""
    if replace_existing_refs:
        return [deepcopy(ref) for ref in (new_refs or []) if isinstance(ref, dict)]
    return merge_ref_lists(existing_refs, new_refs)


def build_catalog_item(doc: SourceDoc) -> Dict[str, Any]:
    item: Dict[str, Any] = {
        "id": doc.source_id,
        "titolo": doc.title,
        "categoria": doc.category,
        "files": doc.files,
        "pagine_totali": doc.pages_total,
    }
    if doc.url:
        item["url"] = doc.url
    if doc.canonical_url:
        item["canonical_url"] = doc.canonical_url
    for identifier in ("doi", "pmid", "pmcid", "isbn"):
        value = getattr(doc, identifier)
        if value:
            item[identifier] = value
    if doc.year is not None:
        item["anno"] = doc.year
    if doc.source_kind:
        item["source_kind"] = doc.source_kind
    if doc.title_prefixes:
        item["title_prefixes"] = doc.title_prefixes
    if doc.exclude_title_prefixes:
        item["exclude_title_prefixes"] = doc.exclude_title_prefixes
    if doc.exclude_name_patterns:
        item["exclude_name_patterns"] = doc.exclude_name_patterns
    if doc.exclude_name_prefixes_any:
        item["exclude_name_prefixes_any"] = doc.exclude_name_prefixes_any
    if doc.require_name_patterns_any:
        item["require_name_patterns_any"] = doc.require_name_patterns_any
    if doc.require_name_prefixes_any:
        item["require_name_prefixes_any"] = doc.require_name_prefixes_any
    if doc.target_sections:
        item["sezioni_target"] = doc.target_sections
    if doc.source_kind == "web" and doc.mapping_policy_declared:
        item["mapping_allowlist_entry_ids"] = doc.mapping_allowlist_entry_ids
        item["candidate_entry_ids"] = doc.candidate_entry_ids
        item["allow_zero_mapping"] = doc.allow_zero_mapping
    if doc.integration_status:
        item["integration_status"] = doc.integration_status
    if doc.mapping_status:
        item["mapping_status"] = doc.mapping_status
    if doc.mapping_scope:
        item["mapping_scope"] = doc.mapping_scope
    if doc.superseded_by_source_id:
        item["superseded_by_source_id"] = doc.superseded_by_source_id
    if doc.supersedes_source_ids:
        item["supersedes_source_ids"] = doc.supersedes_source_ids
    if doc.supersession_scope:
        item["supersession_scope"] = doc.supersession_scope
    if doc.notes:
        item["note"] = doc.notes
    if doc.priority:
        item["priorita"] = doc.priority
    return item


def merge_catalog(existing_catalog: Any, new_docs: List[SourceDoc]) -> List[Dict[str, Any]]:
    merged: Dict[str, Dict[str, Any]] = {}
    order: List[str] = []

    for item in existing_catalog or []:
        if not isinstance(item, dict):
            continue
        source_id = str(item.get("id") or "").strip()
        if not source_id:
            continue
        merged[source_id] = dict(item)
        order.append(source_id)

    for doc in new_docs:
        item = build_catalog_item(doc)
        source_id = doc.source_id
        if source_id not in merged:
            merged[source_id] = item
            order.append(source_id)
            continue

        dst = merged[source_id]
        for key, value in item.items():
            if value in (None, "", []):
                continue
            if key == "files":
                current = [str(x) for x in (dst.get("files") or []) if x]
                dst["files"] = unique_strings(current + [str(x) for x in value if x])
            else:
                dst[key] = value

    return [merged[sid] for sid in order]


def build_ref_line(ref: Dict[str, Any], catalog_by_id: Dict[str, Dict[str, Any]]) -> str:
    source_id = str(ref.get("fonte_id") or "").strip()
    catalog_item = catalog_by_id.get(source_id, {})
    title = str(ref.get("titolo") or catalog_item.get("titolo") or source_id).strip()
    pages = [p for p in (ref.get("pagine") or []) if isinstance(p, int)]
    url = str(ref.get("url") or catalog_item.get("url") or "").strip()
    terms = unique_strings([str(x) for x in (ref.get("termini") or []) if str(x or "").strip()])

    location = f"pag. {', '.join(str(p) for p in pages[:6])}" if pages else ("web" if url else "-")
    parts = [f"- {title}", location]
    if terms:
        parts.append(f"termini: {', '.join(terms[:6])}")
    if url:
        parts.append(url)
    return " - ".join(parts)


def apply_entry_refs(
    entry: Dict[str, Any],
    refs: List[Dict[str, Any]],
    catalog_by_id: Dict[str, Dict[str, Any]],
    section_name: str = "FONTI_ESTERNE",
) -> None:
    """Applica refs anche se vuote e sincronizza tutte le viste bibliografiche."""
    lines = [
        build_ref_line(ref, catalog_by_id)
        for ref in sorted(refs, key=lambda item: item.get("score", 0), reverse=True)
    ]
    synchronize_entry_sources(entry, refs, "\n".join(lines).strip(), section_name)


def score_entry(entry_tokens: set[str], weights: Dict[str, float]) -> float:
    s = 0.0
    for t in entry_tokens:
        w = weights.get(t)
        if w:
            s += w
    return s


def name_anchor_terms(name_tokens: set[str], weights: Dict[str, float], prefix_len: int) -> set[str]:
    if not name_tokens or not weights:
        return set()
    if prefix_len <= 0:
        return {t for t in name_tokens if t in weights}

    best_by_prefix: Dict[str, str] = {}
    for term, w in weights.items():
        if len(term) < prefix_len:
            continue
        pref = term[:prefix_len]
        current = best_by_prefix.get(pref)
        if current is None or w > weights.get(current, 0.0):
            best_by_prefix[pref] = term

    anchors: set[str] = set()
    for t in name_tokens:
        if t in weights:
            anchors.add(t)
            continue
        if len(t) >= prefix_len:
            pref = t[:prefix_len]
            mapped = best_by_prefix.get(pref)
            if mapped:
                anchors.add(mapped)
    return anchors


def pick_pages_for_entry(
    entry_tokens: set[str], weights: Dict[str, float], term_pages: Dict[str, set[int]], max_terms: int = 10, max_pages: int = 5
) -> Tuple[List[int], List[str]]:
    matched_terms = [t for t in entry_tokens if t in weights]
    matched_terms.sort(key=lambda t: weights.get(t, 0.0), reverse=True)
    key_terms = matched_terms[:max_terms]

    page_scores: Counter = Counter()
    for t in key_terms:
        w = weights.get(t, 0.0)
        for p in term_pages.get(t, set()):
            page_scores[p] += w

    pages = [p for p, _ in page_scores.most_common(max_pages)]
    return pages, key_terms[:6]


def main():
    parser = argparse.ArgumentParser(
        description="Aggiorna il database aggiungendo riferimenti/citazioni a nuove fonti (senza sovrascrivere i testi)."
    )
    parser.add_argument(
        "--baseline",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json",
        help="File DB di partenza (default: %(default)s).",
    )
    parser.add_argument("--output", default="veterinary_database_tradotto_con_fonti.json")
    parser.add_argument("--sources", nargs="*", default=None, help="File *_tradotto_it.json (default: tutti).")
    parser.add_argument(
        "--web-sources-manifest",
        default=None,
        help="Manifest JSON di fonti web curate (metadati + keywords) da aggiungere come riferimenti strutturati.",
    )
    parser.add_argument(
        "--no-local-sources",
        action="store_true",
        help="Non carica le fonti *_tradotto_it.json; usa solo le fonti definite nel manifest web.",
    )
    parser.add_argument("--per-source-top", type=int, default=60, help="Quante voci (top) collegare per ciascuna fonte.")
    parser.add_argument("--min-score", type=float, default=25.0, help="Soglia minima score per collegare una fonte a una voce.")
    parser.add_argument("--section-name", default="FONTI_ESTERNE", help="Nome sezione da aggiungere alle voci collegate.")
    parser.add_argument("--top-terms", type=int, default=220, help="Numero termini usati per lo scoring per fonte.")
    parser.add_argument(
        "--min-name-match",
        type=int,
        default=1,
        help="Richiede almeno N termini in comune tra 'nome' della voce e la fonte (riduce match rumorosi).",
    )
    parser.add_argument(
        "--name-prefix",
        type=int,
        default=7,
        help="Lunghezza prefisso per match approssimato tra termini (es. leptospirosi~leptospira).",
    )
    parser.add_argument(
        "--max-df-ratio",
        type=float,
        default=0.35,
        help="Esclude termini troppo comuni nel DB (df/N oltre soglia), per ridurre match rumorosi.",
    )
    parser.add_argument(
        "--replace-existing-refs",
        action="store_true",
        help="Sostituisce i riferimenti gia presenti nelle voci invece di fonderli con quelli nuovi.",
    )
    parser.add_argument("--report", default="REPORT_MAPPING_FONTI.md", help="Report tabellare del mapping generato.")
    args = parser.parse_args()

    baseline_path = Path(args.baseline)
    output_path = Path(args.output)
    report_path = Path(args.report)

    if not baseline_path.is_file():
        print(f"[FAIL] baseline non trovata: {baseline_path} (specifica il file con --baseline)", file=sys.stderr)
        sys.exit(2)

    db = safe_load_json(baseline_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Baseline non supportato: atteso dict con campo 'voci'.")

    voci: List[Dict[str, Any]] = db.get("voci", [])

    # Snapshot degli orfani PRE-ESISTENTI nella baseline (fonte_id usati ma non a catalogo):
    # in modalita merge i ref della baseline vengono conservati, quindi questi orfani non
    # sono colpa di questa run e non devono bloccarla (l'invariante bloccante vale solo
    # per gli orfani INTRODOTTI qui; il gate finale resta validate.py).
    _baseline_catalog_ids = {str(it.get("id") or "").strip() for it in (db.get("fonti_catalogo") or []) if isinstance(it, dict)}
    _baseline_used_ids = set()
    for _v in voci:
        for _ref in (_v.get("fonti_esterne") or []):
            if isinstance(_ref, dict) and _ref.get("fonte_id"):
                _baseline_used_ids.add(str(_ref["fonte_id"]))
    baseline_orphan_ids = _baseline_used_ids - _baseline_catalog_ids

    # prepara token set per voce.
    # NB: chiave = id voce (univoco) o, in mancanza, l'indice; NON numero_pagina
    # (molte voci hanno pagina 0 -> collisione che assegnerebbe le stesse fonti a tutte).
    entry_tokens_by_page: Dict[Any, set[str]] = {}
    entry_sections_by_page: Dict[Any, Dict[str, str]] = {}
    name_tokens_by_page: Dict[Any, set[str]] = {}
    raw_name_by_page: Dict[Any, str] = {}
    entry_type_by_page: Dict[Any, str] = {}
    noise_pages: set[Any] = set()
    voce_key_by_index: Dict[int, Any] = {}
    for i, v in enumerate(voci):
        page = v.get("id") or i
        voce_key_by_index[i] = page
        name = str(v.get("nome") or "")
        raw_name_by_page[page] = name
        full = str(v.get("testo_completo") or "")
        entry_type_by_page[page] = str(v.get("tipo_contenuto") or "")
        if NOISE_NAME_RE.search(name):
            noise_pages.add(page)
        name_tokens = set(tokenize_nostop(name))
        name_tokens_by_page[page] = name_tokens
        entry_tokens_by_page[page] = set(tokenize_nostop(name + "\n" + full))
        sections = v.get("sezioni") if isinstance(v.get("sezioni"), dict) else {}
        entry_sections_by_page[page] = {
            str(key): str(value)
            for key, value in sections.items()
            if isinstance(value, str) and value.strip()
        }

    # DF/IDF sul DB baseline (per filtrare termini troppo generici)
    df: Counter = Counter()
    for toks in entry_tokens_by_page.values():
        for t in toks:
            df[t] += 1
    n_entries = max(1, len(entry_tokens_by_page))
    idf: Dict[str, float] = {t: (math.log((n_entries + 1.0) / (df_t + 1.0)) + 1.0) for t, df_t in df.items()}

    docs: List[SourceDoc] = []
    if not args.no_local_sources:
        if args.sources:
            src_paths = [Path(p) for p in args.sources]
        else:
            src_paths = sorted(Path(".").glob("*_tradotto_it.json"))

        groups: Dict[str, List[Path]] = defaultdict(list)
        for p in src_paths:
            if not p.exists() or p.is_dir():
                continue
            groups[base_name_from_chunk(p.name)].append(p)

        for base, paths in sorted(groups.items()):
            docs.append(
                build_source_doc(
                    base,
                    paths,
                    top_terms=args.top_terms,
                    idf=idf,
                    df=df,
                    n_entries=n_entries,
                    max_df_ratio=args.max_df_ratio,
                )
            )

    if args.web_sources_manifest:
        docs.extend(build_web_source_docs(Path(args.web_sources_manifest)))

    if not docs:
        raise SystemExit("Nessuna fonte trovata: usa *_tradotto_it.json e/o --web-sources-manifest.")

    # per fonte: calcola score su tutte le voci, poi seleziona top N sopra soglia
    links_by_page: Dict[Any, List[Dict[str, Any]]] = defaultdict(list)
    for doc in docs:
        scored: List[Tuple[float, Any]] = []
        eligible_by_page: Dict[Any, Tuple[float, set[str], List[str]]] = {}
        for page, all_entry_tokens in entry_tokens_by_page.items():
            if page in noise_pages and doc.category != "laboratorio/diagnostica":
                continue
            if entry_type_by_page.get(page) == "lab_test" and doc.category != "laboratorio/diagnostica":
                continue
            name_toks = name_tokens_by_page.get(page, set())
            if not title_gate_ok_for_doc(doc, raw_name_by_page.get(page, ""), name_toks):
                continue
            if doc.source_kind == "web":
                # Per fonti web target_sections è un confine semantico, non un metadato
                # descrittivo: nessun fallback a testo_completo o ad altre sezioni.
                if not doc.target_sections:
                    continue
                sections = entry_sections_by_page.get(page, {})
                target_text = "\n".join(
                    sections.get(section, "") for section in doc.target_sections if sections.get(section)
                )
                if not target_text.strip():
                    continue
                # Il nome è solo un gate; non contribuisce allo score delle claim-section.
                toks = set(tokenize_nostop(target_text))
                s, matched_terms = score_web_entry(doc, {"sezioni": sections})
            else:
                toks = all_entry_tokens
                s = score_entry(toks, doc.weights)
                matched_terms = []
            if doc.source_kind != "web" and args.min_name_match > 0:
                anchors = name_anchor_terms(name_toks, doc.weights, args.name_prefix)
                if len(anchors) < args.min_name_match:
                    continue
            eligible_by_page[page] = (s, toks, matched_terms)
            if s > 0:
                scored.append((s, page))
        scored.sort(reverse=True, key=lambda x: x[0])

        if doc.source_kind == "web":
            # Lo scoring web produce candidati soltanto. Nessuna associazione viene
            # scritta senza un ID presente nell'allowlist esplicita del manifest.
            for page in doc.mapping_allowlist_entry_ids:
                if page not in entry_tokens_by_page:
                    raise SystemExit(f"[FAIL] {doc.source_id}: entry allowlist inesistente {page}")
                if page not in eligible_by_page:
                    raise SystemExit(f"[FAIL] {doc.source_id}: entry allowlist non supera gate/target_sections {page}")
                s, _target_tokens, key_terms = eligible_by_page[page]
                pages: List[int] = []
                links_by_page[page].append(
                    {
                        "fonte_id": doc.source_id,
                        "titolo": doc.title,
                        "categoria": doc.category,
                        "score": round(s, 1),
                        "pagine": pages,
                        "termini": key_terms,
                        "source_kind": doc.source_kind,
                        "url": doc.url,
                        "anno": doc.year,
                        "mapping_basis": "explicit-entry-allowlist",
                        "mapping_scope": doc.mapping_scope,
                        **({"doi": doc.doi} if doc.doi else {}),
                        **({"pmid": doc.pmid} if doc.pmid else {}),
                        **({"pmcid": doc.pmcid} if doc.pmcid else {}),
                        **({"isbn": doc.isbn} if doc.isbn else {}),
                    }
                )
            continue

        kept = 0
        per_source_top = doc.per_source_top or args.per_source_top
        min_score = doc.min_score if doc.min_score is not None else args.min_score
        for s, page in scored:
            if kept >= per_source_top:
                break
            if s < min_score:
                break
            anchors = name_anchor_terms(name_tokens_by_page.get(page, set()), doc.weights, args.name_prefix)
            pages, key_terms = pick_pages_for_entry(
                entry_tokens=anchors or name_tokens_by_page.get(page, set()) or entry_tokens_by_page[page],
                weights=doc.weights,
                term_pages=doc.term_pages,
            )
            links_by_page[page].append(
                {
                    "fonte_id": doc.source_id,
                    "titolo": doc.title,
                    "categoria": doc.category,
                    "score": round(s, 1),
                    "pagine": pages,
                    "termini": key_terms,
                    "source_kind": doc.source_kind,
                    "url": doc.url,
                    "anno": doc.year,
                    **({"doi": doc.doi} if doc.doi else {}),
                    **({"pmid": doc.pmid} if doc.pmid else {}),
                    **({"pmcid": doc.pmcid} if doc.pmcid else {}),
                    **({"isbn": doc.isbn} if doc.isbn else {}),
                }
            )
            kept += 1

    # aggiorna db (nuovo file)
    section_name = args.section_name
    merged_catalog = merge_catalog(db.get("fonti_catalogo"), docs)
    catalog_by_id = {
        str(item.get("id") or ""): item
        for item in merged_catalog
        if isinstance(item, dict) and str(item.get("id") or "").strip()
    }
    for i, v in enumerate(voci):
        page = v.get("id") or i
        new_refs = links_by_page.get(page, [])
        existing_refs = v.get("fonti_esterne") if isinstance(v.get("fonti_esterne"), list) else []
        refs = select_entry_refs(
            existing_refs,
            new_refs,
            replace_existing_refs=args.replace_existing_refs,
        )
        apply_entry_refs(v, refs, catalog_by_id, section_name)

    # aggiorna catalogo fonti
    db["fonti_catalogo"] = merged_catalog

    # invariante: ogni fonte_id usato nelle voci deve esistere a catalogo
    catalog_ids = {str(it.get("id") or "").strip() for it in merged_catalog if isinstance(it, dict)}
    used_ids = set()
    for v in voci:
        for ref in (v.get("fonti_esterne") or []):
            if isinstance(ref, dict) and ref.get("fonte_id"):
                used_ids.add(str(ref["fonte_id"]))
    orphan_ids = set(used_ids - catalog_ids)
    new_orphan_ids = sorted(orphan_ids - baseline_orphan_ids)
    if new_orphan_ids:
        # invariante bloccante (come validate.py): non scrivere un dataset con riferimenti
        # rotti INTRODOTTI da questa run
        print(f"[FAIL] fonte_id orfani introdotti da questa run: {new_orphan_ids}", file=sys.stderr)
        sys.exit(1)
    if orphan_ids:
        # orfani gia presenti nella baseline: non bloccano la run (validate.py resta il gate finale)
        print(f"[WARN] fonte_id orfani pre-esistenti nella baseline: {sorted(orphan_ids)}", file=sys.stderr)

    # aggiorna lista sezioni disponibili per UI (se esiste)
    sez_disp = db.get("sezioni_disponibili")
    if isinstance(sez_disp, dict):
        it_list = sez_disp.get("italiano")
        if isinstance(it_list, list) and section_name not in it_list:
            it_list.append(section_name)
            sez_disp["italiano"] = it_list
            db["sezioni_disponibili"] = sez_disp

    safe_write_json(output_path, db)

    # report markdown
    rlines: List[str] = []
    rlines.append("# Mapping fonti → voci del database")
    rlines.append("")
    rlines.append(f"- Baseline: `{baseline_path.name}`")
    rlines.append(f"- Output: `{output_path.name}`")
    rlines.append(f"- Fonti: **{len(docs)}**")
    rlines.append("")
    rlines.append("| Fonte | Categoria | Voci collegate | Esempi (top 5) |")
    rlines.append("|---|---:|---:|---|")
    for d in docs:
        attached = []
        for page, refs in links_by_page.items():
            for r in refs:
                if r.get("fonte_id") == d.source_id:
                    attached.append((r.get("score", 0), page))
        attached.sort(reverse=True)
        example = []
        for _, page in attached[:5]:
            name = ""
            for vi, v in enumerate(voci):
                if (v.get("id") or vi) == page:
                    name = str(v.get("nome") or "")
                    break
            example.append(f"p.{page}: {md_cell(name, 50)}")
        rlines.append(
            f"| {md_cell(d.title)} | {md_cell(d.category)} | {len(attached)} | {'; '.join(example) if example else '—'} |"
        )

    report_path.write_text("\n".join(rlines), encoding="utf-8")
    print(f"[OK] DB aggiornato (nuovo file): {output_path}")
    print(f"[OK] Report mapping: {report_path}")


if __name__ == "__main__":
    main()
