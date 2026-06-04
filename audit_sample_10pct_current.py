#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

from audit_coerenza_db import audit_db, render_markdown, safe_write_json


CURRENT_DB = Path("veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json")
SAMPLE_DB_OUT = Path("tmp_sample10_current_db_20260313.json")
JSON_OUT = Path("tmp_audit_sample10_current_20260313.json")
REPORT_OUT = Path("REPORT_AUDIT_SAMPLE10_CURRENT_20260313.md")
SEED = 20260313
SAMPLE_RATIO = 0.10


def find_structural_incomplete_issues(sampled_entries: list[dict]) -> list[dict]:
    issues: list[dict] = []
    for idx, entry in enumerate(sampled_entries):
        if str(entry.get("tipo_contenuto") or "").lower() != "disease":
            continue
        sections = entry.get("sezioni") or {}
        keys = [str(k).strip() for k in sections.keys() if str(k).strip()]
        if len(keys) != 1:
            continue
        only = keys[0]
        if only != "MISCELLANEA":
            continue
        issues.append(
            {
                "idx": idx,
                "pagina": entry.get("numero_pagina"),
                "tipo": entry.get("tipo_contenuto"),
                "nome": entry.get("nome"),
                "nome_originale": entry.get("nome_originale"),
                "livello": "strong",
                "metriche": {
                    "section_count": 1,
                },
                "motivi": ["voce_strutturalmente_incompleta (solo sezione MISCELLANEA)"],
                "suggerimenti": [],
            }
        )
    return issues


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="Audit di coerenza su un campione del 10% del dataset attuale.")
    ap.add_argument("--db", default=str(CURRENT_DB))
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--sample-ratio", type=float, default=SAMPLE_RATIO)
    ap.add_argument("--sample-db-out", default=str(SAMPLE_DB_OUT))
    ap.add_argument("--json-out", default=str(JSON_OUT))
    ap.add_argument("--report-out", default=str(REPORT_OUT))
    ap.add_argument("--max-rows", type=int, default=200)
    return ap.parse_args()


def main() -> int:
    args = parse_args()
    db_path = Path(args.db)
    sample_db_out = Path(args.sample_db_out)
    json_out = Path(args.json_out)
    report_out = Path(args.report_out)

    db = json.loads(db_path.read_text(encoding="utf-8"))
    entries = db.get("voci") or []
    if not isinstance(entries, list) or not entries:
        raise SystemExit("Dataset non valido o privo di 'voci'.")

    sample_size = max(1, round(len(entries) * float(args.sample_ratio)))
    rnd = random.Random(int(args.seed))
    sampled_entries = rnd.sample(entries, sample_size)

    sample_db = dict(db)
    sample_db["voci"] = sampled_entries
    sample_db_out.write_text(json.dumps(sample_db, ensure_ascii=False, indent=2), encoding="utf-8")

    summary, issues = audit_db(sample_db_out)
    structural_issues = find_structural_incomplete_issues(sampled_entries)
    if structural_issues:
        issues.extend(structural_issues)
        counts = summary.get("conteggi") or {}
        counts["mismatch_strong"] = int(counts.get("mismatch_strong", 0)) + len(structural_issues)
        counts["structural_incomplete"] = len(structural_issues)
        summary["conteggi"] = counts
    summary["input"] = db_path.name
    summary["sample_db"] = sample_db_out.name
    summary["sample_ratio"] = float(args.sample_ratio)
    summary["sample_size"] = sample_size
    summary["sample_seed"] = int(args.seed)
    summary["totale_voci_dataset"] = len(entries)

    safe_write_json(json_out, {"summary": summary, "issues": issues})

    md = render_markdown(summary, issues, max_rows=int(args.max_rows))
    header = [
        "# Audit campionario 10% dataset attuale",
        "",
        f"- Dataset corrente: `{db_path.name}`",
        f"- Campione: **{sample_size}** voci su **{len(entries)}**",
        f"- Seed: `{int(args.seed)}`",
        f"- Sample DB temporaneo: `{sample_db_out.name}`",
        f"- Incomplete strutturali rilevate: **{len(structural_issues)}**",
        "",
    ]
    report_out.write_text("\n".join(header) + md, encoding="utf-8")

    counts = (summary.get("conteggi") or {})
    print(
        "[sample10] "
        f"sample={sample_size}/{len(entries)} "
        f"strong={counts.get('mismatch_strong', 0)} "
        f"medium={counts.get('mismatch_medium', 0)} "
        f"placeholders={counts.get('placeholders', 0)} "
        f"english={counts.get('english_heavy', 0)}"
    )
    print(f"[sample10] report={report_out}")
    print(f"[sample10] json={json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
