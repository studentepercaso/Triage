#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifica finale bonifica - acceptance criteria."""
import json, re, sys, unicodedata, collections
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
MAN = "fonti_web_curate_manifest.json"
ok = True
def check(name, cond, detail=""):
    global ok
    ok = ok and cond
    print(("[ OK ] " if cond else "[FAIL] ") + name + ((" -> " + detail) if detail else ""))

d = json.load(open(DB, encoding="utf-8"))
man = json.load(open(MAN, encoding="utf-8"))
voci = d["voci"]

check("JSON dataset valido", True)
check("JSON manifest valido", True)
print("voci:", len(voci), "| catalogo:", len(d["fonti_catalogo"]), "| manifest:", len(man["sources"]))

# 1) fonte_id orfani
cat_ids = {c.get("id") for c in d["fonti_catalogo"]}
used = set()
for v in voci:
    for r in (v.get("fonti_esterne") or []):
        if isinstance(r, dict) and r.get("fonte_id"):
            used.add(r["fonte_id"])
check("0 fonte_id orfani", not (used - cat_ids), str(sorted(used - cat_ids)))

# 2) sezioni usate dichiarate
decl = set(d["sezioni_disponibili"]["italiano"])
usedsec = set()
for v in voci:
    usedsec |= set((v.get("sezioni") or {}).keys())
check("ogni sezione usata e dichiarata", not (usedsec - decl), str(sorted(usedsec - decl)))

# 3) duplicati
def norm(s):
    s = re.sub(r"^\[EM\]\s*", "", s or "")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
g = collections.Counter(norm(v.get("nome")) for v in voci)
dups = [(k, c) for k, c in g.items() if c > 1 and k]
check("0 gruppi nome duplicati", not dups, str(dups[:5]))

# 4) farmaci
nd = [v["nome"] for v in voci if re.search(r"-\s*Nd\s*$", v.get("nome", ""))]
check("0 nomi 'Farmaco - Nd'", not nd, str(nd[:3]))
farm = [v for v in voci if v.get("tipo_contenuto") == "farmaco"]
check("farmaci taggati + esclusi da triage", all(v.get("escludi_da_triage") for v in farm), f"{len(farm)} farmaci")

# 5) encoding
raw = open(DB, encoding="utf-8").read()
ctrl = sum(1 for c in raw if (0 <= ord(c) <= 8) or ord(c) in (0x0b, 0x0c) or (0x0e <= ord(c) <= 0x1f) or ord(c) == 0xAD)
check("0 caratteri controllo/soft-hyphen", ctrl == 0, str(ctrl))

# 6) heading EM bare
bare = [v["nome"] for v in voci if re.match(r"^\[EM\]\s*(CAPITOLO|PARTE|SEZIONE)\b", v.get("nome", ""), re.I) or v.get("nome", "").strip().upper() == "[EM] PUNTI CHIAVE"]
check("0 titoli [EM] heading nudi", not bare, str(bare[:5]))

# 7) english residue
EN = set("the and with of for is are be was were has have this that from which patients should may treatment blood disease following associated between".split())
IT = set("il lo la di che per con una uno del della nei alla sono essere come anche questo trattamento sangue malattia seguente associata tra".split())
def en_heavy(t):
    tk = re.findall(r"[a-zA-Z']+", (t or "").lower())
    if len(tk) < 15: return False
    en = sum(1 for w in tk if w in EN); it = sum(1 for w in tk if w in IT)
    return en >= 5 and en > it * 1.3
SKIP_EN = {"FONTI_ESTERNE"}  # titoli fonte in inglese: legittimi
res = sum(1 for v in voci for k, t in (v.get("sezioni") or {}).items() if k not in SKIP_EN and isinstance(t, str) and en_heavy(t))
check("0 sezioni english-heavy", res == 0, str(res))

# 8) manifest id unici
ids = [s.get("id") for s in man["sources"]]
check("manifest id univoci", len(ids) == len(set(ids)))

# 9) WSAVA Vaccination 2024 corretto + GI non vaccini
v2024 = [c for c in d["fonti_catalogo"] if c.get("id") == "wsava_vaccination_guidelines_2024"]
check("WSAVA Vaccination 2024 a catalogo", bool(v2024))
import os
check("file GI non piu come 'vaccination 2024'", not os.path.exists("WSAVA-Vaccination-guidelines-2024.json") and os.path.exists("ACVIM-GI-Endoscopic-Biopsy-Guidelines-2010.json"))

# 10) spot-check voci alto impatto
name_idx = {(v.get("nome") or "").lower(): v for v in voci}
def find(sub):
    sub = sub.lower()
    return [v for v in voci if sub in (v.get("nome") or "").lower()]
print("\n--- spot-check voci alto impatto ---")
for term in ["shock", "dispnea", "convulsioni", "pancreatite", "imha", "anemia emolitica", "renale cronica", "ipertensione", "diabete", "mitral"]:
    hits = find(term)
    ds = [h for h in hits if h.get("tipo_contenuto") == "disease"]
    print(f"  {term:18} -> {len(hits)} voci (disease: {len(ds)}) es: {hits[0]['nome'][:45] if hits else '-'}")

print("\nRISULTATO:", "TUTTO OK" if ok else "CI SONO FAIL")
sys.exit(0 if ok else 1)
