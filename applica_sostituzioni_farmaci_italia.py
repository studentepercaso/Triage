#!/usr/bin/env python3
"""
Applica sostituzioni farmaci nel DB usando la mappatura Italia generata da
verifica_mappa_farmaci_italia.py.

Regola principale:
- per ogni termine con status "mappato_da_nome_estero", sostituisce nel testo:
    TERMINE_ORIGINALE -> "principio_attivo_italiano (ex TERMINE_ORIGINALE)"

Produce:
- backup del DB di input
- nuovo DB con sostituzioni
- report markdown e log JSON delle sostituzioni applicate
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any


DEFAULT_SECTIONS = [
    "FARMACI_SCELTA",
    "FARMACI_ALTERNATIVI",
    "FARMACI",
    "POSSIBILI_INTERAZIONI",
    "TRATTAMENTO",
]

SALT_WORDS = {
    "sodio",
    "potassio",
    "triidrato",
    "tri idrato",
    "monoidrato",
    "idrato",
    "solfato",
    "cloridrato",
    "fosfato",
    "acetato",
    "meglumina",
    "maleato",
    "embonato",
    "besilato",
    "tartrato",
    "nitrato",
    "proprionato",
    "fumarato",
    "citrato",
    "benzoato",
}


def normalize(text: str) -> str:
    if not text:
        return ""
    text = text.lower().replace("’", "'")
    text = "".join(
        ch for ch in unicodedata.normalize("NFKD", text) if not unicodedata.combining(ch)
    )
    text = re.sub(r"[\u00ae\u2122]", "", text)
    text = re.sub(r"[^a-z0-9+/\- ]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip(" -_/")
    return text


def clean_display(text: str) -> str:
    text = re.sub(r"[\u00ae\u2122]", "", text or "")
    text = " ".join(text.split())
    return text.strip(" .,:;")


def normalize_principle_name(name: str) -> str:
    name = normalize(name)
    if not name:
        return ""
    for salt in sorted(SALT_WORDS, key=len, reverse=True):
        name = re.sub(rf"\b{re.escape(salt)}\b", " ", name)
    name = re.sub(r"\s+", " ", name).strip()
    # Canonicalizzazioni pratiche per ridurre duplicati semantici.
    if "clavulan" in name:
        return "acido clavulanico"
    if "amoxicill" in name:
        return "amoxicillina"
    if "cyclosporin" in name or "ciclosporin" in name:
        return "ciclosporina"
    if "deslorelin" in name or "deslorelina" in name:
        return "deslorelina"
    if "altrenogest" in name:
        return "altrenogest"
    if "pregabalin" in name:
        return "pregabalin"
    return name


def dedupe_preserve_order(values: list[str]) -> list[str]:
    seen = set()
    out = []
    for v in values:
        k = normalize(v)
        if not k or k in seen:
            continue
        seen.add(k)
        out.append(v)
    return out


def choose_replacement_label(row: dict[str, Any]) -> str:
    principles = row.get("italy_principi") or []
    normalized = []
    for p in principles:
        norm_p = normalize_principle_name(str(p))
        if norm_p:
            normalized.append(norm_p)
    normalized = dedupe_preserve_order(normalized)

    if not normalized:
        # fallback di sicurezza: non dovrebbe succedere per "mappato_da_nome_estero"
        normalized = [clean_display(str(row.get("term", "")))]

    # Evita etichette troppo lunghe con varianti saline ridondanti.
    if len(normalized) > 3:
        normalized = normalized[:3]

    return " + ".join(normalized)


def build_rules(mapping_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rules = []
    for row in mapping_rows:
        if row.get("status") != "mappato_da_nome_estero":
            continue
        term = clean_display(str(row.get("term") or ""))
        if not term:
            continue
        replacement_label = choose_replacement_label(row)
        replacement_text = f"{replacement_label} (ex {term})"
        escaped = re.escape(term)
        pattern = re.compile(rf"(?<![A-Za-z0-9]){escaped}(?![A-Za-z0-9])", re.IGNORECASE)
        rules.append(
            {
                "term": term,
                "replacement_label": replacement_label,
                "replacement_text": replacement_text,
                "pattern": pattern,
            }
        )
    # termini più lunghi prima, per ridurre collisioni
    rules.sort(key=lambda r: len(r["term"]), reverse=True)
    return rules


def iter_sections(db: dict[str, Any], wanted_sections: set[str]):
    if "voci" in db:
        for i, voce in enumerate(db.get("voci", [])):
            sezioni = voce.get("sezioni") or {}
            if not isinstance(sezioni, dict):
                continue
            name = str(voce.get("nome") or "")
            for section, text in sezioni.items():
                if section in wanted_sections and isinstance(text, str):
                    yield "voci", i, name, section, text
    elif "entries" in db:
        for i, entry in enumerate(db.get("entries", [])):
            sections = entry.get("sections") or {}
            if not isinstance(sections, dict):
                continue
            name = str(entry.get("name") or entry.get("nome") or "")
            for section, text in sections.items():
                if section in wanted_sections and isinstance(text, str):
                    yield "entries", i, name, section, text


def set_section_text(db: dict[str, Any], scope: str, idx: int, section: str, new_text: str) -> None:
    if scope == "voci":
        db["voci"][idx]["sezioni"][section] = new_text
    else:
        db["entries"][idx]["sections"][section] = new_text


def write_report(
    report_path: Path,
    summary: dict[str, Any],
    term_counter: Counter[str],
    entry_counter: Counter[str],
    db_input: Path,
    db_output: Path,
    backup_path: Path,
) -> None:
    lines: list[str] = []
    lines.append("# REPORT SOSTITUZIONI FARMACI ITALIA")
    lines.append("")
    lines.append(f"- Data: {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"- Input DB: `{db_input.name}`")
    lines.append(f"- Backup DB: `{backup_path.name}`")
    lines.append(f"- Output DB: `{db_output.name}`")
    lines.append("")
    lines.append("## Sintesi")
    lines.append(f"- Sezioni analizzate: {', '.join(summary['sections'])}")
    lines.append(f"- Regole di sostituzione attive: **{summary['rules_count']}**")
    lines.append(f"- Occorrenze sostituite: **{summary['total_replacements']}**")
    lines.append(f"- Sezioni modificate: **{summary['sections_modified']}**")
    lines.append(f"- Voci modificate: **{summary['entries_modified']}**")
    lines.append("")
    lines.append("## Sostituzioni Applicate (Top)")
    lines.append("")
    lines.append("| Termine origine | Numero sostituzioni |")
    lines.append("|---|---:|")
    for term, count in term_counter.most_common(120):
        lines.append(f"| {term} | {count} |")
    lines.append("")
    lines.append("## Voci Piu Modificate (Top)")
    lines.append("")
    lines.append("| Voce | Numero sostituzioni |")
    lines.append("|---|---:|")
    for entry_name, count in entry_counter.most_common(80):
        safe_name = entry_name.replace("|", "\\|")
        lines.append(f"| {safe_name} | {count} |")

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Applica sostituzioni farmaci italiane al DB.")
    p.add_argument(
        "--db",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline.json",
        help="Database input da modificare.",
    )
    p.add_argument(
        "--mapping",
        default="mappatura_farmaci_italia.json",
        help="Output JSON prodotto dalla verifica mappa farmaci.",
    )
    p.add_argument(
        "--out",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline_farmaci_it.json",
        help="Database output con sostituzioni.",
    )
    p.add_argument(
        "--backup",
        default="",
        help="Percorso backup; se omesso viene generato automaticamente.",
    )
    p.add_argument(
        "--report",
        default="REPORT_SOSTITUZIONI_FARMACI_ITALIA.md",
        help="Report markdown delle sostituzioni.",
    )
    p.add_argument(
        "--log-json",
        default="sostituzioni_farmaci_italia_log.json",
        help="Log JSON delle sostituzioni applicate.",
    )
    p.add_argument(
        "--sections",
        nargs="*",
        default=DEFAULT_SECTIONS,
        help="Sezioni su cui applicare le sostituzioni.",
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    db_path = Path(args.db)
    mapping_path = Path(args.mapping)
    out_path = Path(args.out)
    report_path = Path(args.report)
    log_path = Path(args.log_json)

    if not db_path.exists():
        raise SystemExit(f"DB input non trovato: {db_path}")
    if not mapping_path.exists():
        raise SystemExit(f"Mapping JSON non trovato: {mapping_path}")

    timestamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    if args.backup:
        backup_path = Path(args.backup)
    else:
        backup_path = db_path.with_name(f"{db_path.stem}.backup_farmaci_it_{timestamp}{db_path.suffix}")

    shutil.copy2(db_path, backup_path)

    with db_path.open("r", encoding="utf-8") as f:
        db = json.load(f)
    with mapping_path.open("r", encoding="utf-8") as f:
        mapping = json.load(f)

    mapping_rows = mapping.get("rows") or []
    rules = build_rules(mapping_rows)

    wanted_sections = set(args.sections)
    term_counter: Counter[str] = Counter()
    entry_counter: Counter[str] = Counter()
    sections_modified = 0
    entries_modified_set: set[str] = set()
    total_replacements = 0
    details: list[dict[str, Any]] = []

    for scope, idx, entry_name, section, text in iter_sections(db, wanted_sections):
        new_text = text
        local_replacements = []
        for rule in rules:
            matches = list(rule["pattern"].finditer(new_text))
            if not matches:
                continue
            n = len(matches)
            new_text = rule["pattern"].sub(rule["replacement_text"], new_text)
            term_counter[rule["term"]] += n
            entry_counter[entry_name] += n
            total_replacements += n
            local_replacements.append(
                {
                    "term": rule["term"],
                    "replacement": rule["replacement_text"],
                    "count": n,
                }
            )

        if local_replacements:
            set_section_text(db, scope, idx, section, new_text)
            sections_modified += 1
            if entry_name:
                entries_modified_set.add(entry_name)
            details.append(
                {
                    "entry": entry_name,
                    "section": section,
                    "replacements": local_replacements,
                }
            )

    # traccia metadati nel DB output
    meta = db.setdefault("metadata", {})
    if isinstance(meta, dict):
        meta["farmaci_it_sostituzioni"] = {
            "applied_at": dt.datetime.now().isoformat(timespec="seconds"),
            "mapping_file": str(mapping_path),
            "rules_count": len(rules),
            "total_replacements": total_replacements,
            "sections_modified": sections_modified,
            "entries_modified": len(entries_modified_set),
        }

    out_path.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")

    summary = {
        "sections": sorted(wanted_sections),
        "rules_count": len(rules),
        "total_replacements": total_replacements,
        "sections_modified": sections_modified,
        "entries_modified": len(entries_modified_set),
    }
    log_payload = {
        "generated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "input_db": str(db_path),
        "backup_db": str(backup_path),
        "output_db": str(out_path),
        "mapping_file": str(mapping_path),
        "summary": summary,
        "details": details,
    }
    log_path.write_text(json.dumps(log_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_report(report_path, summary, term_counter, entry_counter, db_path, out_path, backup_path)

    print("Sostituzioni completate.")
    print(f"- Backup creato: {backup_path}")
    print(f"- Output DB: {out_path}")
    print(f"- Regole applicate: {len(rules)}")
    print(f"- Occorrenze sostituite: {total_replacements}")
    print(f"- Sezioni modificate: {sections_modified}")
    print(f"- Voci modificate: {len(entries_modified_set)}")
    print(f"- Report: {report_path}")
    print(f"- Log: {log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
