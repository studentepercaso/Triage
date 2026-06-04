#!/usr/bin/env python3
import argparse
import json
import math
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


WORD_RE = re.compile(r"[a-z0-9àèéìòù]+", re.IGNORECASE)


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
}

STOPWORDS = STOPWORDS_IT | STOPWORDS_EN


TERMS_BY_CLASS: Dict[str, List[str]] = {
    "vaccinazioni": [
        "vaccin",
        "core",
        "non core",
        "richiamo",
        "booster",
        "cucciol",
        "gattin",
        "trienn",
        "titol",
        "anticorp",
        "rabbia",
        "leptos",
        "parvo",
        "cimur",
        "panleuco",
    ],
    "odontoiatria": [
        "dent",
        "periodont",
        "parodont",
        "placc",
        "tartar",
        "gengiv",
        "estraz",
        "radiograf",
        "anest",
        "stadio",
        "grado",
        "resorb",
    ],
    "nutrizione": [
        "nutriz",
        "body condition",
        "condizione corporea",
        "bcs",
        "muscle condition",
        "mcs",
        "peso",
        "obes",
        "screen",
        "dieta",
    ],
    "endoscopia/biopsia": [
        "endosc",
        "biops",
        "istopat",
        "campion",
        "duoden",
        "ileo",
        "colon",
        "gastr",
        "infiammaz",
        "enterit",
    ],
    "ortopedia": [
        "ortoped",
        "frattur",
        "osteosint",
        "tibia",
        "femor",
        "placc",
        "vite",
        "chiod",
        "legament",
        "crociat",
        "lussaz",
        "artros",
    ],
    "generico": ["linee guida", "raccomand", "protocol", "diagnos", "treatment"],
}


@dataclass
class BaselineEntry:
    page: Any
    name: str
    tokens: set[str]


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


def per_100k(count: int, words: int) -> float:
    if words <= 0:
        return 0.0
    return (count / words) * 100_000.0


def count_term_occurrences(text_lower: str, term_lower: str) -> int:
    if not term_lower:
        return 0
    return text_lower.count(term_lower)


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def base_name_from_chunk(filename: str) -> str:
    m = re.match(r"^(.*)_chunk_\d{3}_tradotto_it\.json$", filename)
    if m:
        return m.group(1)
    return filename


def classify_source(title: str, base: str) -> str:
    t = (title or "").lower()
    b = (base or "").lower()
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


def build_baseline(baseline_path: Path) -> Tuple[str, int, Counter, List[BaselineEntry]]:
    data = safe_load_json(baseline_path)
    if not isinstance(data, dict) or not isinstance(data.get("voci"), list):
        raise ValueError(f"Baseline non supportato: atteso dict con campo 'voci'. File={baseline_path}")

    entries: List[BaselineEntry] = []
    global_counts: Counter = Counter()
    parts: List[str] = []

    for v in data.get("voci", []):
        name = str(v.get("nome") or "")
        full = str(v.get("testo_completo") or "")
        parts.append(name)
        parts.append(full)

        toks = set(tokenize_nostop(name + "\n" + full))
        entries.append(BaselineEntry(page=v.get("numero_pagina"), name=name, tokens=toks))
        global_counts.update(toks)

    full_text = "\n".join(parts)
    return full_text.lower(), len(tokenize(full_text)), global_counts, entries


def load_source_group(paths: List[Path]) -> Tuple[Dict[str, Any], str, int]:
    paths_sorted = sorted(paths)
    first = safe_load_json(paths_sorted[0])
    if not isinstance(first, dict) or not isinstance(first.get("pages"), list):
        raise ValueError(f"Sorgente non supportata: atteso dict con 'pages'. File={paths_sorted[0]}")

    meta = dict(first.get("metadata", {}) or {})

    texts: List[str] = []
    pages_total = 0
    for p in paths_sorted:
        d = safe_load_json(p)
        pages = d.get("pages", []) or []
        pages_total += len(pages)
        for page in pages:
            texts.append(str(page.get("text") or ""))

    return meta, "\n".join(texts), pages_total


def top_matches_for_doc(
    doc_counts: Counter, baseline_entries: List[BaselineEntry], top_n: int
) -> List[Tuple[float, BaselineEntry]]:
    top_terms = [t for t, _ in doc_counts.most_common(120)]
    weights = {t: math.log1p(doc_counts[t]) for t in top_terms}

    scored: List[Tuple[float, BaselineEntry]] = []
    for e in baseline_entries:
        s = 0.0
        etoks = e.tokens
        for t in top_terms:
            if t in etoks:
                s += weights[t]
        if s > 0:
            scored.append((s, e))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_n]


def distinctive_terms(
    doc_counts: Counter, baseline_counts: Counter, max_n: int = 8, min_count: int = 10
) -> List[Tuple[str, int, int, float]]:
    scored: List[Tuple[str, int, int, float]] = []
    for t, dc in doc_counts.items():
        if dc < min_count:
            continue
        bc = int(baseline_counts.get(t, 0))
        score = dc / (bc + 1)
        scored.append((t, dc, bc, score))
    scored.sort(key=lambda x: (x[3], x[1]), reverse=True)
    return scored[:max_n]


def md_cell(s: str, max_len: Optional[int] = None) -> str:
    s = (s or "").replace("\n", " ").replace("|", "\\|").strip()
    if max_len is not None and len(s) > max_len:
        return s[: max_len - 1] + "…"
    return s


def main():
    parser = argparse.ArgumentParser(
        description="Confronta fonti (PDF->JSON tradotti) con il database Blackwell esistente."
    )
    parser.add_argument("--baseline", default="veterinary_database_tradotto.json")
    parser.add_argument("--output", default="REPORT_CONFRONTO_FONTI.md")
    parser.add_argument("--sources", nargs="*", default=None, help="File *_tradotto_it.json (default: tutti).")
    parser.add_argument("--top-matches", type=int, default=8)
    args = parser.parse_args()

    baseline_path = Path(args.baseline)
    output_path = Path(args.output)

    baseline_text_lower, baseline_words, baseline_counts, baseline_entries = build_baseline(baseline_path)

    if args.sources:
        src_paths = [Path(p) for p in args.sources]
    else:
        src_paths = sorted(Path(".").glob("*_tradotto_it.json"))

    groups: Dict[str, List[Path]] = defaultdict(list)
    for p in src_paths:
        if not p.exists() or p.is_dir():
            continue
        groups[base_name_from_chunk(p.name)].append(p)

    if not groups:
        raise SystemExit("Nessuna sorgente trovata (*_tradotto_it.json).")

    lines: List[str] = []
    lines.append("# Confronto fonti vs database esistente")
    lines.append("")
    lines.append(f"- Baseline: `{baseline_path.name}`")
    lines.append(f"- Baseline parole (stima): **{baseline_words:,}**")
    lines.append(f"- Fonti analizzate: **{len(groups)}**")
    lines.append("")
    lines.append("## Tabella riepilogo")
    lines.append("")
    lines.append("| Fonte | Categoria | Pagine | Match DB (top 3) | Termini distintivi (campione) |")
    lines.append("|---|---:|---:|---|---|")

    # Summary rows
    for base, paths in sorted(groups.items()):
        meta, doc_text, pages_total = load_source_group(paths)
        title = str(meta.get("title") or meta.get("titolo") or "").strip() or base
        categoria = classify_source(title, base)

        doc_words = len(tokenize(doc_text))
        doc_text_lower = doc_text.lower()
        doc_counts = Counter(tokenize_nostop(doc_text))

        matches = top_matches_for_doc(doc_counts, baseline_entries, top_n=args.top_matches)
        top3 = "; ".join([f"p.{m[1].page}: {md_cell(m[1].name, 48)}" for m in matches[:3]]) or "—"

        distinct = distinctive_terms(doc_counts, baseline_counts, max_n=8, min_count=10)
        distinct_str = ", ".join([t for t, _, _, _ in distinct]) or "—"

        lines.append(
            f"| {md_cell(title)} | {md_cell(categoria)} | {pages_total} | {md_cell(top3)} | {md_cell(distinct_str)} |"
        )

    # Details
    for base, paths in sorted(groups.items()):
        meta, doc_text, pages_total = load_source_group(paths)
        title = str(meta.get("title") or meta.get("titolo") or "").strip() or base
        categoria = classify_source(title, base)

        doc_words = len(tokenize(doc_text))
        doc_text_lower = doc_text.lower()
        doc_counts = Counter(tokenize_nostop(doc_text))

        matches = top_matches_for_doc(doc_counts, baseline_entries, top_n=args.top_matches)
        distinct = distinctive_terms(doc_counts, baseline_counts, max_n=12, min_count=10)

        lines.append("")
        lines.append(f"## {md_cell(title)}")
        lines.append("")
        lines.append(f"- Base: `{base}`")
        lines.append("- File: " + ", ".join([f"`{p.name}`" for p in sorted(paths)]))
        lines.append(f"- Categoria: **{categoria}**")
        lines.append(f"- Pagine: **{pages_total}**")
        lines.append(f"- Parole (stima): **{doc_words:,}**")

        md_keys = [k for k in ("author", "creationDate", "modificationDate", "producer") if k in meta]
        if md_keys:
            lines.append("- Metadata: " + ", ".join([f"{k}={md_cell(str(meta.get(k)), 80)}" for k in md_keys]))

        lines.append("")
        lines.append("**Match più vicini nel DB esistente (top 8)**")
        if matches:
            for score, e in matches:
                lines.append(f"- score={score:.1f} | pagina {e.page} | {md_cell(e.name)}")
        else:
            lines.append("- (nessun match significativo)")

        lines.append("")
        lines.append("**Termini distintivi (campione)**")
        if distinct:
            for t, dc, bc, sc in distinct:
                lines.append(f"- `{t}`: doc={dc} | baseline={bc} | rapporto~{sc:.1f}")
        else:
            lines.append("- (nessun termine distintivo sopra soglia)")

        terms = TERMS_BY_CLASS.get(categoria, TERMS_BY_CLASS["generico"])
        lines.append("")
        lines.append("**Frequenze termini chiave (per 100k parole)**")
        lines.append("")
        lines.append("| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for term in terms:
            term_l = term.lower()
            doc_c = count_term_occurrences(doc_text_lower, term_l)
            base_c = count_term_occurrences(baseline_text_lower, term_l)
            doc_f = per_100k(doc_c, doc_words)
            base_f = per_100k(base_c, baseline_words)
            ratio = (doc_f / base_f) if base_f > 0 else (float("inf") if doc_f > 0 else 0.0)
            ratio_s = "∞" if math.isinf(ratio) else f"{ratio:.1f}"
            lines.append(f"| `{term}` | {doc_c} | {doc_f:.1f} | {base_c} | {base_f:.1f} | {ratio_s} |")

    lines.append("")
    lines.append("---")
    lines.append(
        "Nota: questo report confronta *frequenze e overlap testuale*; non è un'analisi clinica né valida la correttezza delle raccomandazioni."
    )

    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[OK] Report creato: {output_path}")


if __name__ == "__main__":
    main()

