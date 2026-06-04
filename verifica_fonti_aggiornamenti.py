#!/usr/bin/env python3
import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_page(value: Any) -> Optional[int]:
    try:
        return int(value)
    except Exception:
        return None


def as_sections(value: Any) -> Dict[str, str]:
    if isinstance(value, dict):
        return value
    return {}


def clamp_one_line(s: str, max_len: int = 120) -> str:
    s = re.sub(r"\s+", " ", (s or "")).strip()
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "")).strip()


CAT_HEADER_RE = re.compile(r"(?m)^\s*-\s*([A-Z0-9À-Ü_\/]+)\s*:")


CATEGORY_PATTERNS: Dict[str, re.Pattern] = {
    "VACCINAZIONI": re.compile(
        r"\b(vaccin\w*|richiam\w*|booster\w*|titol\w*|anticorp\w*|mda\b|leptosp\w*|parvo\w*|cimur\w*|panleuco\w*|rabbia\w*|herpes\w*|calic\w*|adenovirus\w*|cpv\b|cdv\b|fpv\b|fcv\b|fhv\b|cav\b|coronavirus\w*)\b",
        re.IGNORECASE,
    ),
    "ODONTOIATRIA": re.compile(
        r"\b(dent\w*|odont\w*|parodont\w*|periodont\w*|gengiv\w*|stomat\w*|mandib\w*|resorb\w*|carie\w*|malocclus\w*|tartar\w*|placc\w*)\b",
        re.IGNORECASE,
    ),
    "NUTRIZIONE": re.compile(
        r"\b(nutriz\w*|dieta\w*|obes\w*|sovrappes\w*|peso\b|bcs\b|mcs\b|condizione\s+corporea|muscle\s+condition)\b",
        re.IGNORECASE,
    ),
    "ENDOSCOPIA/BIOPSIA": re.compile(
        r"\b(endoscop\w*|biops\w*|istopat\w*|enterop\w*|diarr\w*|vomit\w*|gastroint\w*|colit\w*|duoden\w*|ileo\b|colon\b|gastroenter\w*)\b",
        re.IGNORECASE,
    ),
    "LABORATORIO/DIAGNOSTICA": re.compile(
        r"\b(laborator\w*|biochim\w*|urin\w*|emato\w*|cbc\b|chimic\w*|diagnostic\w*|test\w*)\b",
        re.IGNORECASE,
    ),
}


def extract_categories(update_text: str) -> List[str]:
    if not update_text:
        return []
    cats = [m.group(1).strip() for m in CAT_HEADER_RE.finditer(update_text)]
    # normalize common variants
    normed = []
    for c in cats:
        c2 = c.replace("\\", "/")
        normed.append(c2)
    # unique but keep order
    out: List[str] = []
    seen: Set[str] = set()
    for c in normed:
        if c not in seen:
            out.append(c)
            seen.add(c)
    return out


def looks_relevant(title: str, categories: Iterable[str]) -> bool:
    t = title or ""
    for c in categories:
        pat = CATEGORY_PATTERNS.get(c)
        if pat and pat.search(t):
            return True
    return False


@dataclass
class SourceStat:
    source_id: str
    title: str
    category: str
    files: List[str]
    pages_total: int
    pages_with_text: int


def load_sources(db: Dict[str, Any]) -> List[SourceStat]:
    out: List[SourceStat] = []
    catalog = db.get("fonti_catalogo") or []
    for item in catalog:
        sid = str(item.get("id") or "")
        if not sid:
            continue
        title = str(item.get("titolo") or item.get("title") or sid)
        category = str(item.get("categoria") or "generico")
        files = [str(x) for x in (item.get("files") or []) if x]

        pages_total = 0
        pages_with_text = 0
        for fn in files:
            p = Path(fn)
            if not p.exists() or p.is_dir():
                continue
            d = safe_load_json(p)
            pages = d.get("pages") or []
            if not isinstance(pages, list):
                continue
            pages_total += len(pages)
            pages_with_text += sum(1 for pg in pages if (pg.get("text") or "").strip())

        out.append(
            SourceStat(
                source_id=sid,
                title=title,
                category=category,
                files=files,
                pages_total=pages_total,
                pages_with_text=pages_with_text,
            )
        )
    return out


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Verifica che gli aggiornamenti da fonti (nuovi JSON) siano presenti e coerenti (senza modificare i DB)."
    )
    ap.add_argument("--baseline", default="veterinary_database_tradotto.json")
    ap.add_argument("--updated", default="veterinary_database_tradotto_aggiornato_pulito_rimappato.json")
    ap.add_argument("--out", default="REPORT_VERIFICA_FONTI_AGGIORNAMENTI.md")
    ap.add_argument("--sample", type=int, default=12)
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()

    baseline_path = Path(args.baseline)
    updated_path = Path(args.updated)
    out_path = Path(args.out)

    base = safe_load_json(baseline_path)
    upd = safe_load_json(updated_path)

    base_entries = base.get("voci") or []
    upd_entries = upd.get("voci") or []
    base_by_page: Dict[int, Dict[str, Any]] = {}
    for e in base_entries:
        if not isinstance(e, dict):
            continue
        page = parse_page(e.get("numero_pagina"))
        if page is None:
            continue
        base_by_page[page] = e

    # Pre-filtra solo voci con pagina valida e indicizza per pageNumber per evitare conversioni ripetute
    upd_entries_by_page: Dict[int, Dict[str, Any]] = {}
    for e in upd_entries:
        if not isinstance(e, dict):
            continue
        page = parse_page(e.get("numero_pagina"))
        if page is None:
            continue
        upd_entries_by_page.setdefault(page, e)

    # Integrity between baseline and updated
    missing_in_base = [page for page in upd_entries_by_page.keys() if page not in base_by_page]

    # Check that existing sections were not modified (only added)
    changed_existing_sections = 0
    changed_examples: List[Tuple[int, str]] = []
    for page, e in upd_entries_by_page.items():
        be = base_by_page.get(page)
        if not be:
            continue
        bs = as_sections(be.get("sezioni"))
        us = as_sections(e.get("sezioni"))
        for k in set(bs.keys()) & set(us.keys()):
            if k in {"AGGIORNAMENTI_UE", "FONTI_ESTERNE"}:
                continue
            if norm_ws(str(bs.get(k) or "")) != norm_ws(str(us.get(k) or "")):
                changed_existing_sections += 1
                if len(changed_examples) < 12:
                    changed_examples.append((page, clamp_one_line(str(e.get("nome") or ""), 80)))
                break

    # Update coverage
    with_sources = [e for e in upd_entries_by_page.values() if as_sections(e.get("sezioni")).get("FONTI_ESTERNE")]
    with_updates = [e for e in upd_entries_by_page.values() if as_sections(e.get("sezioni")).get("AGGIORNAMENTI_UE")]

    # Parse categories and relevance
    cats_count = Counter()
    cats_relevant = Counter()
    mismatch_titles: List[Tuple[int, str, str]] = []

    for e in with_updates:
        page = parse_page(e.get("numero_pagina"))
        if page is None:
            continue
        title = str(e.get("nome") or "")
        orig = str(e.get("nome_originale") or "")
        update_text = str(as_sections(e.get("sezioni")).get("AGGIORNAMENTI_UE") or "")
        cats = extract_categories(update_text)
        for c in cats:
            cats_count[c] += 1
        if cats:
            title_blob = f"{title} {orig}".strip()
            rel = looks_relevant(title_blob, cats)
            if rel:
                for c in cats:
                    cats_relevant[c] += 1
            else:
                mismatch_titles.append((page, clamp_one_line(title, 80), ", ".join(cats)))

    rng = random.Random(int(args.seed))
    sample_entries = rng.sample(with_updates, k=min(int(args.sample), len(with_updates))) if with_updates else []
    sample_entries = sorted(sample_entries, key=lambda x: parse_page(x.get("numero_pagina")) or 0)

    # Source stats
    sources = load_sources(upd)

    lines: List[str] = []
    lines.append("# Verifica aggiornamenti da nuove fonti JSON\n")
    lines.append(f"- Data: {utc_now_iso()}")
    lines.append(f"- Baseline: `{baseline_path.name}` (voci: **{len(base_entries)}**)")
    lines.append(f"- Updated: `{updated_path.name}` (voci: **{len(upd_entries)}**)\n")

    lines.append("## Integrità / differenze strutturali\n")
    lines.append(f"- Voci updated non presenti in baseline (per pagina): **{len(missing_in_base)}**")
    lines.append(f"- Voci con sezioni pre-esistenti modificate (dovrebbe essere 0): **{changed_existing_sections}**")
    if changed_examples:
        lines.append("  - Esempi:")
        for page, title in changed_examples:
            lines.append(f"    - Pagina {page}: {title}")
    lines.append("")

    lines.append("## Copertura aggiornamenti\n")
    lines.append(f"- Voci con `FONTI_ESTERNE`: **{len(with_sources)}**")
    lines.append(f"- Voci con `AGGIORNAMENTI_UE`: **{len(with_updates)}**\n")

    lines.append("## Fonti caricate (sanity check)\n")
    lines.append("| Fonte | Categoria | File | Pagine | Pagine con testo |")
    lines.append("|---|---|---:|---:|---:|")
    for s in sorted(sources, key=lambda x: (x.category, x.title)):
        lines.append(
            f"| {clamp_one_line(s.title, 70)} | {s.category} | {len(s.files)} | {s.pages_total} | {s.pages_with_text} |"
        )
    lines.append("")

    lines.append("## Categorie in `AGGIORNAMENTI_UE` + pertinenza titoli (euristica)\n")
    if not cats_count:
        lines.append("- Nessuna categoria trovata (nessuna voce aggiornata?).\n")
    else:
        lines.append("| Categoria | Voci | Titolo coerente* | % |")
        lines.append("|---|---:|---:|---:|")
        for c, n in cats_count.most_common():
            rel = int(cats_relevant.get(c, 0))
            pct = (rel / n * 100.0) if n else 0.0
            lines.append(f"| {c} | {n} | {rel} | {pct:.1f}% |")
        lines.append("")
        lines.append("*Coerenza titolo: match di parole chiave nel titolo IT/EN (euristica semplice).")
        lines.append("")

    mismatch_titles.sort(key=lambda x: x[0])
    lines.append("## Possibili mismatch (categoria presente ma titolo non 'coerente')\n")
    lines.append(f"- Totale: **{len(mismatch_titles)}** (euristica, non è un giudizio clinico)\n")
    if mismatch_titles:
        lines.append("| Pag. | Voce (titolo clamp) | Categorie |")
        lines.append("|---:|---|---|")
        for page, title, cats in mismatch_titles[:40]:
            lines.append(f"| {page} | {title} | {cats} |")
        lines.append("")

    lines.append("## Campione (voci aggiornate)\n")
    lines.append("| Pag. | Titolo | Categorie | FONTI_ESTERNE (prima riga) |")
    lines.append("|---:|---|---|---|")
    for e in sample_entries:
        page = int(e.get("numero_pagina"))
        page = parse_page(e.get("numero_pagina"))
        if page is None:
            continue
        title = clamp_one_line(str(e.get("nome") or ""), 70)
        src = str(as_sections(e.get("sezioni")).get("FONTI_ESTERNE") or "")
        src_first = clamp_one_line(src.splitlines()[0] if src else "—", 90)
        cats = extract_categories(str((e.get("sezioni") or {}).get("AGGIORNAMENTI_UE") or ""))
        cats_s = ", ".join(cats) if cats else "—"
        lines.append(f"| {page} | {title} | {cats_s} | {src_first} |")

    lines.append("")
    lines.append("---")
    lines.append(
        "Nota: questo report verifica *presenza e coerenza strutturale* degli aggiornamenti. Non valida la correttezza clinica delle raccomandazioni."
    )

    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"[OK] Report creato: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
