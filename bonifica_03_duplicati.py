#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 3 - Duplicati.
- Dedup testo ripetuto intra-sezione (frasi identiche ripetute).
- Merge voci duplicate per nome normalizzato (union sezioni + fonti_esterne).
Lavora in place sul dataset canonico.
"""
import json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
TIPO_RANK = {"disease": 4, "lab_test": 3, "procedure": 2, "farmaco": 1, "": 0, None: 0}


def norm_name(s):
    s = re.sub(r"^\[EM\]\s*", "", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def dedup_blocks(t):
    parts = re.split(r"(?<=[.•])\s+", t)
    seen, out = set(), []
    for p in parts:
        k = re.sub(r"\s+", " ", p).strip().lower()
        if len(k) >= 25 and k in seen:
            continue
        if k:
            seen.add(k)
        out.append(p)
    return re.sub(r"\s+", " ", " ".join(out)).strip()


def append_section(sez, key, text):
    text = (text or "").strip()
    if not text:
        return
    cur = sez.get(key, "")
    if text in cur:
        return
    sez[key] = (cur + ("\n" if cur else "") + text).strip()


def main():
    d = json.load(open(DB, encoding="utf-8"))
    voci = d["voci"]

    # 1) dedup intra-sezione
    intra = 0
    for v in voci:
        sez = v.get("sezioni") or {}
        for k, t in list(sez.items()):
            if isinstance(t, str) and len(t) > 60:
                nt = dedup_blocks(t)
                if nt != t:
                    sez[k] = nt
                    intra += 1
    print("sezioni dedup intra:", intra)

    # 2) merge duplicati inter-voce
    groups = {}
    order = []
    for v in voci:
        k = norm_name(v.get("nome"))
        if k not in groups:
            groups[k] = []
            order.append(k)
        groups[k].append(v)

    def score(v):
        page = v.get("numero_pagina") or 0
        return (
            0 if "[EM]" in (v.get("nome") or "") else 1,
            TIPO_RANK.get(v.get("tipo_contenuto"), 0),
            1 if (isinstance(page, int) and page > 0) else 0,
            len(json.dumps(v.get("sezioni") or {}, ensure_ascii=False)),
        )

    merged_voci = []
    n_merged = 0
    for k in order:
        grp = groups[k]
        if not k or len(grp) == 1:
            merged_voci.append(grp[0])
            continue
        grp_sorted = sorted(grp, key=score, reverse=True)
        primary = grp_sorted[0]
        psez = primary.get("sezioni") or {}
        pfonti = {f.get("fonte_id"): f for f in (primary.get("fonti_esterne") or []) if isinstance(f, dict)}
        for sec in grp_sorted[1:]:
            for kk, tt in (sec.get("sezioni") or {}).items():
                if isinstance(tt, str):
                    append_section(psez, kk, tt)
            for f in (sec.get("fonti_esterne") or []):
                if isinstance(f, dict) and f.get("fonte_id") and f["fonte_id"] not in pfonti:
                    pfonti[f["fonte_id"]] = f
            # eredita pagina valida se primary ne e privo
            if (not primary.get("numero_pagina")) and sec.get("numero_pagina"):
                primary["numero_pagina"] = sec["numero_pagina"]
            n_merged += 1
        # ri-dedup le sezioni del primary dopo il merge
        for kk in list(psez.keys()):
            if isinstance(psez[kk], str) and len(psez[kk]) > 60:
                psez[kk] = dedup_blocks(psez[kk])
        primary["sezioni"] = psez
        if pfonti:
            primary["fonti_esterne"] = list(pfonti.values())
        merged_voci.append(primary)

    d["voci"] = merged_voci
    print(f"voci: {len(voci)} -> {len(merged_voci)} (merge: {n_merged})")
    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)

    # verifica: nessun gruppo duplicato residuo
    import collections
    g = collections.Counter(norm_name(v.get("nome")) for v in merged_voci)
    resid = [(k, c) for k, c in g.items() if c > 1 and k]
    print("gruppi duplicati residui:", len(resid), resid[:5])
    print("FASE 3 completata.")


if __name__ == "__main__":
    main()
