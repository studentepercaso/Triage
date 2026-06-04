#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


FIX_BY_PAGE: Dict[int, str] = {
    742: "Sporcare la casa: gatti (continua)",
    744: "Sporcare la casa: cani (continua)",
    954: "Comportamento di marcatura, vagabondaggio e monta: cani",
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def main() -> int:
    ap = argparse.ArgumentParser(description="Correzioni puntuali di alcuni titoli rimasti in EN/ibridi.")
    ap.add_argument("-i", "--input", default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v3.json")
    ap.add_argument("-o", "--output", default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v4.json")
    args = ap.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)

    db = safe_load_json(in_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'voci' (lista).")

    voci: List[Dict[str, Any]] = db.get("voci") or []
    changed = 0
    changes: List[Dict[str, Any]] = []

    for v in voci:
        try:
            page = int(v.get("numero_pagina") or 0)
        except Exception:
            continue
        new_title = FIX_BY_PAGE.get(page)
        if not new_title:
            continue
        old = str(v.get("nome") or "")
        if old != new_title:
            v["nome"] = new_title
            changed += 1
            changes.append({"pagina": page, "old": old, "new": new_title})

    out = dict(db)
    out["voci"] = voci

    meta = dict(out.get("metadata") or {})
    meta["data_correzioni_titoli_minori"] = utc_now_iso()
    meta["correzioni_titoli_minori"] = {"changed": changed, "fixes": FIX_BY_PAGE, "changes": changes}
    out["metadata"] = meta

    safe_write_json(out_path, out)
    print(f"[OK] Output: {out_path} | titoli corretti: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

