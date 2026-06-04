#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Refactor T3 - Aggiunge un id univoco e stabile a ogni voce + aggiorna metadata.totale_voci.
id = "v-" + md5(nome_normalizzato)[:12], deterministico e indipendente dall'ordine.
Lavora in place sul dataset canonico.
"""
import json, re, sys, hashlib, unicodedata
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"


def norm(s):
    s = re.sub(r"^\[EM\]\s*", "", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def main():
    d = json.load(open(DB, encoding="utf-8"))
    voci = d["voci"]
    seen = {}
    added = 0
    for v in voci:
        base = "v-" + hashlib.md5(norm(v.get("nome")).encode("utf-8")).hexdigest()[:12]
        vid = base
        n = 1
        while vid in seen:
            n += 1
            vid = f"{base}-{n}"
        seen[vid] = True
        if v.get("id") != vid:
            v["id"] = vid
            added += 1
    # riordina: id come prima chiave (cosmetico, opzionale) -> lasciamo dove sta per non riscrivere tutto
    d.setdefault("metadata", {})
    d["metadata"]["totale_voci"] = len(voci)
    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    ids = [v["id"] for v in voci]
    print(f"id assegnati/aggiornati: {added} | voci: {len(voci)} | id univoci: {len(set(ids))==len(ids)}")
    print(f"metadata.totale_voci = {d['metadata']['totale_voci']}")
    assert len(set(ids)) == len(ids), "id NON univoci!"
    print("OK.")


if __name__ == "__main__":
    main()
