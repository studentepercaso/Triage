#!/usr/bin/env python3
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


FIX_BY_PAGE: Dict[int, Tuple[str, str]] = {
    # Correzioni emerse dall'audit coerenza titolo ↔ testo (pagine con OCR "senza titolo")
    216: ("Dermatite atopica", "Atopic Dermatitis"),
    718: ("Epatomegalia", "Hepatomegaly"),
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
    ap = argparse.ArgumentParser(description="Corregge (per pagina) titoli EN/IT segnalati dall'audit di coerenza.")
    ap.add_argument("-i", "--input", default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v4.json")
    ap.add_argument("-o", "--output", default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v5.json")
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
        fix = FIX_BY_PAGE.get(page)
        if not fix:
            continue
        it, en = fix
        old_it = str(v.get("nome") or "")
        old_en = str(v.get("nome_originale") or "")
        if old_it != it or old_en != en:
            v["nome"] = it
            v["nome_originale"] = en
            changed += 1
            changes.append(
                {"pagina": page, "old_it": old_it, "new_it": it, "old_en": old_en, "new_en": en}
            )

    out = dict(db)
    out["voci"] = voci

    meta = dict(out.get("metadata") or {})
    meta["data_correzioni_titoli_audit"] = utc_now_iso()
    meta["correzioni_titoli_audit"] = {"changed": changed, "fixes": FIX_BY_PAGE, "changes": changes}
    out["metadata"] = meta

    safe_write_json(out_path, out)
    print(f"[OK] Output: {out_path} | titoli corretti: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

