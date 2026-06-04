#!/usr/bin/env python3
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


BULLET = "\u2022"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def clamp_one_line(s: str, max_len: int = 140) -> str:
    s = re.sub(r"\s+", " ", (s or "")).strip()
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def classify_entry(
    entry: Dict[str, Any],
    *,
    min_page: int,
    max_page_exclusive: int,
    max_name_len: int,
    drop_bullet_titles: bool,
) -> Optional[str]:
    page = entry.get("numero_pagina")
    name = str(entry.get("nome") or "")
    name_strip = name.strip()
    low = name_strip.lower()

    if isinstance(page, int):
        if page < min_page:
            return "front_matter"
        if page >= max_page_exclusive:
            return "appendici_indice"

    if low.startswith(("index", "indice")):
        return "indice"

    if drop_bullet_titles and name_strip.startswith(BULLET):
        return "titolo_corrotto_bullet"

    if max_name_len > 0 and len(name_strip) > max_name_len:
        return "titolo_corrotto_lungo"

    return None


def write_report(
    path: Path,
    *,
    input_path: Path,
    output_path: Path,
    kept_count: int,
    removed_count: int,
    removed_by_reason: Dict[str, int],
    examples_by_reason: Dict[str, List[Tuple[int, str]]],
    min_page: int,
    max_page_exclusive: int,
    max_name_len: int,
    drop_bullet_titles: bool,
):
    lines: List[str] = []
    lines.append("# Report pulizia database\n")
    lines.append(f"- Data: {utc_now_iso()}")
    lines.append(f"- Input: `{input_path}`")
    lines.append(f"- Output: `{output_path}`")
    lines.append(f"- Tenute: **{kept_count}**")
    lines.append(f"- Rimosse: **{removed_count}**\n")

    lines.append("## Regole\n")
    lines.append(f"- Rimuovi pagine `< {min_page}` (front‑matter)")
    lines.append(f"- Rimuovi pagine `>= {max_page_exclusive}` (appendici + indice)")
    if drop_bullet_titles:
        lines.append(f"- Rimuovi titoli che iniziano con `{BULLET}` (titolo corrotto)")
    if max_name_len > 0:
        lines.append(f"- Rimuovi titoli con lunghezza `> {max_name_len}`\n")

    lines.append("## Conteggi\n")
    lines.append("| Motivo | # |\n|---|---:|")
    for reason, count in sorted(removed_by_reason.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"| {reason} | {count} |")
    lines.append("")

    lines.append("## Esempi (prima riga del titolo)\n")
    for reason, examples in sorted(examples_by_reason.items(), key=lambda x: x[0]):
        if not examples:
            continue
        lines.append(f"### {reason}\n")
        for page, title in examples[:8]:
            lines.append(f"- Pagina {page}: {title}")
        lines.append("")

    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Crea una versione 'pulita' del database (rimuove front‑matter/appendici/indice e titoli corrotti)."
    )
    ap.add_argument(
        "-i",
        "--input",
        default="veterinary_database_tradotto_aggiornato.json",
        help="Path del DB di input (default: veterinary_database_tradotto_aggiornato.json)",
    )
    ap.add_argument(
        "-o",
        "--output",
        default="veterinary_database_tradotto_aggiornato_pulito.json",
        help="Path del DB di output (default: veterinary_database_tradotto_aggiornato_pulito.json)",
    )
    ap.add_argument("--min-page", type=int, default=84, help="Rimuove voci con numero_pagina < N (default: 84)")
    ap.add_argument(
        "--max-page-exclusive",
        type=int,
        default=1521,
        help="Rimuove voci con numero_pagina >= N (default: 1521)",
    )
    ap.add_argument("--max-name-len", type=int, default=160, help="Rimuove voci con titolo troppo lungo (default: 160)")
    ap.add_argument(
        "--keep-bullet-titles",
        action="store_true",
        help="Non rimuove voci il cui titolo inizia con un bullet (utile per debugging).",
    )
    ap.add_argument(
        "--report",
        default="REPORT_PULIZIA_DB.md",
        help="Path del report Markdown (default: REPORT_PULIZIA_DB.md)",
    )
    args = ap.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    report_path = Path(args.report)

    db = safe_load_json(input_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'voci' (lista).")

    removed_by_reason: Dict[str, int] = {}
    examples_by_reason: Dict[str, List[Tuple[int, str]]] = {}

    kept: List[Dict[str, Any]] = []
    removed_count = 0

    for entry in db.get("voci") or []:
        reason = classify_entry(
            entry,
            min_page=int(args.min_page),
            max_page_exclusive=int(args.max_page_exclusive),
            max_name_len=int(args.max_name_len),
            drop_bullet_titles=not bool(args.keep_bullet_titles),
        )
        if reason:
            removed_count += 1
            removed_by_reason[reason] = removed_by_reason.get(reason, 0) + 1
            examples_by_reason.setdefault(reason, []).append(
                (int(entry.get("numero_pagina") or 0), clamp_one_line(str(entry.get("nome") or "")))
            )
            continue
        kept.append(entry)

    out = dict(db)
    out["voci"] = kept

    meta = dict(out.get("metadata") or {})
    version = str(meta.get("versione") or "").strip()
    meta["versione"] = (version + "-pulito").strip("-") if version else "pulito"
    meta["totale_voci"] = len(kept)
    meta["data_pulizia"] = utc_now_iso()
    meta["pulizia_regole"] = {
        "min_page": int(args.min_page),
        "max_page_exclusive": int(args.max_page_exclusive),
        "max_name_len": int(args.max_name_len),
        "drop_bullet_titles": not bool(args.keep_bullet_titles),
    }
    meta["pulizia_rimosse_totale"] = removed_count
    meta["pulizia_rimosse_dettaglio"] = dict(sorted(removed_by_reason.items(), key=lambda x: (-x[1], x[0])))
    out["metadata"] = meta

    safe_write_json(output_path, out)

    write_report(
        report_path,
        input_path=input_path,
        output_path=output_path,
        kept_count=len(kept),
        removed_count=removed_count,
        removed_by_reason=removed_by_reason,
        examples_by_reason=examples_by_reason,
        min_page=int(args.min_page),
        max_page_exclusive=int(args.max_page_exclusive),
        max_name_len=int(args.max_name_len),
        drop_bullet_titles=not bool(args.keep_bullet_titles),
    )

    print(f"OK: scritto {output_path} ({len(kept)} voci). Rimosse: {removed_count}. Report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
