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


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


PROCEDURE_KEYS = {
    "TIPO_PROCEDURA",
    "SPIEGAZIONE_PROCEDURA_FISIOLOGIA",
    "TYPE OF PROCEDURE",
    "PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY",
}

LAB_TEST_KEYS = {
    "TIPO_CAMPIONE",
    "SPIEGAZIONE_TEST_FISIOLOGIA",
    "TYPE OF SPECIMEN",
    "TEST EXPLANATION AND RELATED PHYSIOLOGY",
}


def infer_kind(sezioni: Dict[str, Any]) -> str:
    keys = set((sezioni or {}).keys())
    if keys & PROCEDURE_KEYS:
        return "procedure"
    if keys & LAB_TEST_KEYS:
        return "lab_test"
    return "disease"


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Riclassifica `tipo_contenuto` usando la presenza di sezioni tipiche (procedure / lab_test) anziché substring rumorose."
    )
    ap.add_argument("-i", "--input", default="veterinary_database_tradotto_aggiornato_pulito_rimappato.json")
    ap.add_argument("-o", "--output", default="veterinary_database_tradotto_aggiornato_pulito_rimappato_riclassificato.json")
    args = ap.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)

    db = safe_load_json(in_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'voci' (lista).")

    voci: List[Dict[str, Any]] = db.get("voci") or []
    counts_before: Dict[str, int] = {}
    counts_after: Dict[str, int] = {}

    for v in voci:
        before = str(v.get("tipo_contenuto") or "").lower() or "—"
        counts_before[before] = counts_before.get(before, 0) + 1

        sez = v.get("sezioni") or {}
        kind = infer_kind(sez)
        v["tipo_contenuto"] = kind
        counts_after[kind] = counts_after.get(kind, 0) + 1

    out = dict(db)
    out["voci"] = voci

    meta = dict(out.get("metadata") or {})
    meta["data_riclassifica_tipo"] = utc_now_iso()
    meta["riclassifica_tipo_note"] = {
        "metodo": "sezioni_tipiche",
        "procedure_keys": sorted(PROCEDURE_KEYS),
        "lab_test_keys": sorted(LAB_TEST_KEYS),
        "conteggi_prima": dict(sorted(counts_before.items(), key=lambda x: (-x[1], x[0]))),
        "conteggi_dopo": dict(sorted(counts_after.items(), key=lambda x: (-x[1], x[0]))),
    }
    out["metadata"] = meta

    safe_write_json(out_path, out)
    print(f"[OK] Output: {out_path}")
    print(f"[OK] Conteggi prima: {counts_before}")
    print(f"[OK] Conteggi dopo:  {counts_after}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

