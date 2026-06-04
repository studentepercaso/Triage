#!/usr/bin/env python3
import argparse
import json
import random
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


WORD_RE = re.compile(r"[a-z0-9]+", re.IGNORECASE)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def clamp_one_line(s: str, max_len: int = 120) -> str:
    s = re.sub(r"\s+", " ", (s or "")).strip()
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def token_set(s: str) -> set:
    return set(WORD_RE.findall((s or "").lower()))


def infer_content_type(text: str) -> Tuple[str, List[str]]:
    t = (text or "").upper()
    hits: List[str] = []

    # Procedure pages typically include these dedicated headings; avoid generic "DIAGNOSTIC PROCEDURES"
    if "TYPE OF PROCEDURE" in t or "PROCEDURE EXPLANATION" in t or "PROCEDURE EXPLANATION AND PHYSIOLOGY" in t:
        hits.append("TYPE_OF_PROCEDURE/PROCEDURE_EXPLANATION")
        return "procedure", hits

    # Lab test pages typically include these headings
    if "TYPE OF SPECIMEN" in t or "TEST EXPLANATION" in t or "TEST EXPLANATION AND PHYSIOLOGY" in t:
        hits.append("TYPE_OF_SPECIMEN/TEST_EXPLANATION")
        return "lab_test", hits

    return "disease", hits


@dataclass
class SampleRow:
    page: int
    name: str
    content_type: str
    inferred_type: str
    inferred_hits: List[str]
    sections_count: int
    sections_headings_ok: bool
    token_set_equal: bool


def headings_present(full_text: str, section_keys: List[str], *, ita_to_en: Optional[Dict[str, str]] = None) -> bool:
    if not section_keys:
        return True
    up = (full_text or "").upper()
    # full_text can be cleaned with spaces; headings should still be present as tokens
    for k in section_keys:
        if k in {"full_text", "TESTO_COMPLETO"}:
            continue
        kk = k
        if ita_to_en and kk in ita_to_en:
            kk = ita_to_en[kk]
        if kk.upper() not in up:
            return False
    return True


def load_db_entries(db: Dict[str, Any]) -> Tuple[str, List[Dict[str, Any]]]:
    if isinstance(db, dict) and isinstance(db.get("entries"), list):
        return "en", db["entries"]
    if isinstance(db, dict) and isinstance(db.get("voci"), list):
        return "it", db["voci"]
    raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'entries' oppure 'voci'.")


def get_entry_fields(entry: Dict[str, Any]) -> Tuple[int, str, str, str, Dict[str, Any]]:
    # Supports both EN and IT DB formats.
    page = entry.get("page_number")
    if page is None:
        page = entry.get("numero_pagina")
    if page is None:
        page = entry.get("pageNumber")
    try:
        page_i = int(page)
    except Exception:
        page_i = -1

    name = entry.get("name") or entry.get("nome") or entry.get("nome_italiano") or ""
    name_original = entry.get("nome_originale") or entry.get("name") or ""
    content_type = entry.get("content_type") or entry.get("tipo_contenuto") or ""
    # Prefer original (EN) full text if available, so we can compare against the PDF extraction.
    full_text = (
        entry.get("full_text")
        or entry.get("testo_completo_originale")
        or entry.get("testo_completo")
        or entry.get("fullText")
        or ""
    )
    sections = entry.get("sections") or entry.get("sezioni") or {}
    if not isinstance(sections, dict):
        sections = {}

    # Keep both IT and original title in the name field for diagnostics
    merged_name = str(name) if str(name).strip() else str(name_original)
    if str(name_original).strip() and str(name_original).strip() != str(merged_name).strip():
        merged_name = f"{merged_name} | orig: {name_original}"

    return page_i, merged_name, str(content_type), str(full_text), sections


def parse_page(value: Any) -> Optional[int]:
    try:
        return int(value)
    except Exception:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Verifica (a campione) che l'importazione PDF->DB sia coerente (pagine, testo, sezioni, tipi)."
    )
    ap.add_argument("--pdf-pages", default="Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json")
    ap.add_argument("--db", default="veterinary_database.json", help="DB da verificare (default: veterinary_database.json)")
    ap.add_argument("--sample", type=int, default=12, help="Numero di voci campione (default: 12)")
    ap.add_argument("--seed", type=int, default=7, help="Seed RNG (default: 7)")
    ap.add_argument("--out", default="REPORT_VERIFICA_IMPORTAZIONE_CAMPIONE.md")
    args = ap.parse_args()

    pdf_path = Path(args.pdf_pages)
    db_path = Path(args.db)
    out_path = Path(args.out)

    pdf = safe_load_json(pdf_path)
    pages = pdf.get("pages") or []
    page_by_num: Dict[int, Any] = {}
    for p in pages:
        if not isinstance(p, dict):
            continue
        page_num = parse_page(p.get("pageNumber"))
        if page_num is None:
            continue
        page_by_num[page_num] = p

    db = safe_load_json(db_path)
    fmt, entries = load_db_entries(db)
    ita_to_en: Dict[str, str] = {}
    if fmt == "it":
        mapping = (db.get("sezioni_disponibili") or {}).get("mappatura") or {}
        if isinstance(mapping, dict) and mapping:
            ita_to_en = {str(v): str(k) for k, v in mapping.items()}

    nums = []
    missing = 0
    empty_pdf_text = 0
    token_diff = 0
    sections_only_full = 0
    names_suspicious = 0
    content_types = Counter()
    inferred_types = Counter()
    inferred_mismatches: List[Tuple[int, str, str, List[str], str]] = []
    entries_by_page: Dict[int, Dict[str, Any]] = {}

    for e in entries:
        page, name, kind, full_text, sections = get_entry_fields(e)
        if page < 0:
            continue

        nums.append(page)
        content_types[(kind or "").lower() or ""] += 1

        p = page_by_num.get(page)
        if not p:
            missing += 1
            continue

        if page not in entries_by_page:
            entries_by_page[page] = e

        pdf_text = (p.get("text") or "").strip()
        if not pdf_text:
            empty_pdf_text += 1

        if token_set(pdf_text) != token_set(full_text):
            token_diff += 1

        s_keys = list((sections or {}).keys())
        if s_keys == ["full_text"] or s_keys == ["TESTO_COMPLETO"]:
            sections_only_full += 1

        if re.search(r"(five[- ]minute|blackwell|veterinary consult)", name, re.IGNORECASE):
            names_suspicious += 1

        inferred, hits = infer_content_type(pdf_text)
        inferred_types[inferred] += 1
        if (kind or "").lower() and (kind or "").lower() != inferred:
            inferred_mismatches.append((page, kind, inferred, hits, clamp_one_line(name, 90)))

    dup_pages = len(nums) - len(set(nums))

    rng = random.Random(int(args.seed))
    candidate_sample_pages = sorted(set(entries_by_page.keys()))
    sample_count = min(int(args.sample), len(candidate_sample_pages))
    sample_pages = rng.sample(candidate_sample_pages, k=sample_count)
    sample_pages = sorted(set(sample_pages))

    sample_rows: List[SampleRow] = []
    for page in sample_pages:
        entry = entries_by_page.get(page)
        if not entry:
            continue
        page_i, name, kind, full_text, sections = get_entry_fields(entry)
        pdf_text = (page_by_num.get(page_i, {}) or {}).get("text") or ""
        inferred, hits = infer_content_type(pdf_text)
        s_keys = list((sections or {}).keys())
        sample_rows.append(
            SampleRow(
                page=page_i,
                name=clamp_one_line(name, 80),
                content_type=(kind or "").lower(),
                inferred_type=inferred,
                inferred_hits=hits,
                sections_count=len(s_keys),
                sections_headings_ok=headings_present(pdf_text, s_keys, ita_to_en=ita_to_en if fmt == "it" else None),
                token_set_equal=token_set(pdf_text) == token_set(full_text),
            )
        )

    # pick a few inferred mismatches for display
    mismatches_show = inferred_mismatches[:]
    mismatches_show.sort(key=lambda x: (x[1], x[2], x[0]))
    mismatches_show = mismatches_show[:20]

    lines: List[str] = []
    lines.append("# Verifica importazione (campione)\n")
    lines.append(f"- Data: {utc_now_iso()}")
    lines.append(f"- PDF pages: `{pdf_path.name}` (pagine: **{len(pages)}**)")
    lines.append(f"- DB: `{db_path.name}` (formato: **{fmt}**) (voci: **{len(entries)}**)\n")

    lines.append("## Integrità\n")
    lines.append(f"- PageNumber mancanti nel PDF: **{missing}**")
    lines.append(f"- Duplicati page_number nel DB: **{dup_pages}**")
    lines.append(f"- Pagine con testo vuoto (tra le voci): **{empty_pdf_text}**")
    lines.append(f"- Full_text ≠ PDF text (token-set): **{token_diff}**\n")

    lines.append("## Sezioni (estrazione)\n")
    lines.append(f"- Voci con solo TESTO_COMPLETO/full_text: **{sections_only_full}**\n")

    lines.append("## Titoli / tipo contenuto\n")
    lines.append(f"- Titoli sospetti (contengono 'Blackwell/Five-Minute/Consult'): **{names_suspicious}**")
    lines.append(
        "- Nota: questi titoli possono derivare da front-matter/appendici oppure da regex di estrazione titolo non robusta."
    )
    lines.append("")
    lines.append("- content_type nel DB:")
    for k, v in content_types.most_common():
        kk = k or "(vuoto)"
        lines.append(f"  - {kk}: {v}")
    lines.append("")
    lines.append("- content_type inferito dal testo (euristica):")
    for k, v in inferred_types.most_common():
        lines.append(f"  - {k}: {v}")
    lines.append("")
    lines.append(f"- Mismatch DB vs inferito (campione, max 20): **{len(inferred_mismatches)}**\n")
    if mismatches_show:
        lines.append("| Pag. | DB | Inferito | Trigger | Titolo (clamp) |")
        lines.append("|---:|---|---|---|---|")
        for page, db_t, inf_t, hits, title in mismatches_show:
            trig = ", ".join(hits) if hits else "—"
            lines.append(f"| {page} | {db_t} | {inf_t} | {trig} | {title} |")
        lines.append("")

    lines.append("## Campione voci\n")
    lines.append("| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |")
    lines.append("|---:|---|---|---:|---:|---:|")
    for r in sample_rows:
        lines.append(
            f"| {r.page} | {r.name} | {r.content_type or '—'} | {'✅' if r.sections_headings_ok else '❌'} | {'✅' if r.token_set_equal else '❌'} | {r.sections_count} |"
        )

    lines.append("")
    lines.append("---")
    lines.append(
        "Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati."
    )

    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"[OK] Report creato: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
