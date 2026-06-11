#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate.py - Validatore di invarianti del dataset (gate bloccante).
Promuove bonifica_99_verifica.py a tool stabile e parametrizzato.

Uso:
    python validate.py [--db PATH] [--manifest PATH]
Exit code 0 se tutte le invarianti passano, 1 altrimenti.
"""
import json, re, sys, argparse, unicodedata, collections

CANONICAL_DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
MANIFEST = "fonti_web_curate_manifest.json"
SKIP_EN_SECTIONS = {"FONTI_ESTERNE"}  # titoli fonte in inglese: legittimi

EN = set("the and with of for is are be was were has have this that from which patients should may treatment blood disease following associated between".split())
IT = set("il lo la di che per con una uno del della nei alla sono essere come anche questo trattamento sangue malattia seguente associata tra".split())


def norm(s):
    s = re.sub(r"^\[EM\]\s*", "", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def en_heavy(t):
    tk = re.findall(r"[a-zA-Z']+", (t or "").lower())
    if len(tk) < 15:
        return False
    en = sum(1 for w in tk if w in EN)
    it = sum(1 for w in tk if w in IT)
    return en >= 5 and en > it * 1.3


def main():
    ap = argparse.ArgumentParser(description="Valida le invarianti del dataset veterinario.")
    ap.add_argument("--db", default=CANONICAL_DB)
    ap.add_argument("--manifest", default=MANIFEST)
    args = ap.parse_args()

    fails = []

    def chk(name, cond, detail=""):
        print(("[ OK ] " if cond else "[FAIL] ") + name + ((" -> " + detail) if detail else ""))
        if not cond:
            fails.append(name)

    try:
        d = json.load(open(args.db, encoding="utf-8"))
    except Exception as e:
        print("[FAIL] JSON dataset non caricabile:", e)
        sys.exit(1)
    voci = d.get("voci", [])
    print(f"dataset: {args.db}\nvoci: {len(voci)} | catalogo: {len(d.get('fonti_catalogo', []))}")

    # id univoci e presenti
    ids = [v.get("id") for v in voci]
    chk("ogni voce ha un id", all(ids), f"{sum(1 for x in ids if not x)} senza id")
    chk("id univoci", len(set(ids)) == len(ids), f"{len(ids)-len(set(ids))} duplicati")

    # integrita referenziale fonti (BLOCCANTE)
    cat_ids = {c.get("id") for c in d.get("fonti_catalogo", [])}
    used = set()
    for v in voci:
        for r in (v.get("fonti_esterne") or []):
            if isinstance(r, dict) and r.get("fonte_id"):
                used.add(r["fonte_id"])
    chk("0 fonte_id orfani (referenziale)", not (used - cat_ids), str(sorted(used - cat_ids)[:5]))

    # sezioni usate dichiarate
    decl = set((d.get("sezioni_disponibili", {}) or {}).get("italiano", []))
    usedsec = set()
    for v in voci:
        usedsec |= set((v.get("sezioni") or {}).keys())
    chk("ogni sezione usata e dichiarata", not (usedsec - decl), str(sorted(usedsec - decl)))

    # metadata.totale_voci
    tv = (d.get("metadata", {}) or {}).get("totale_voci")
    chk("metadata.totale_voci coerente", tv == len(voci), f"{tv} != {len(voci)}")

    # duplicati nome
    g = collections.Counter(norm(v.get("nome")) for v in voci)
    dups = [(k, c) for k, c in g.items() if c > 1 and k]
    chk("0 gruppi nome duplicati", not dups, str(dups[:3]))

    # farmaci puliti
    nd = [v.get("nome") for v in voci if re.search(r"-\s*Nd\s*$", v.get("nome") or "")]
    chk("0 nomi 'Farmaco - Nd'", not nd, str(nd[:3]))

    # encoding
    raw = open(args.db, encoding="utf-8").read()
    ctrl = sum(1 for c in raw if (0 <= ord(c) <= 8) or ord(c) in (0x0b, 0x0c) or (0x0e <= ord(c) <= 0x1f) or ord(c) == 0xAD)
    chk("0 caratteri controllo/soft-hyphen", ctrl == 0, str(ctrl))

    # residui inglese (corpo, esclusi titoli fonte)
    res = sum(1 for v in voci for k, t in (v.get("sezioni") or {}).items()
              if k not in SKIP_EN_SECTIONS and isinstance(t, str) and en_heavy(t))
    chk("0 sezioni english-heavy (corpo)", res == 0, str(res))

    # manifest id univoci
    try:
        man = json.load(open(args.manifest, encoding="utf-8"))
        mids = [s.get("id") for s in man.get("sources", [])]
        chk("manifest id univoci", len(mids) == len(set(mids)))
    except Exception as e:
        chk("manifest caricabile", False, str(e))

    print("\nRISULTATO:", "TUTTE LE INVARIANTI OK" if not fails else f"{len(fails)} FAIL -> {fails}")
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
