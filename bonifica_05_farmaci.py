#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 5 - Voci farmaco.
- tipo_contenuto='farmaco' + escludi_da_triage=True (il triage gia filtra kind!='disease').
- Rimuove suffisso '- Nd'; pulizia nome; campo origine.
Lavora in place sul dataset canonico.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
ORIGINE = "Banca dati medicinali veterinari IT"

stats = {"tagged": 0, "nd_removed": 0, "name_cleaned": 0}


def main():
    d = json.load(open(DB, encoding="utf-8"))
    for v in d["voci"]:
        name = v.get("nome") or ""
        if not name.startswith("Farmaco:"):
            continue
        v["tipo_contenuto"] = "farmaco"
        v["escludi_da_triage"] = True
        v["origine"] = ORIGINE
        stats["tagged"] += 1

        new = name
        new2 = re.sub(r"\s*-\s*Nd\s*$", "", new)
        if new2 != new:
            stats["nd_removed"] += 1
            new = new2
        new2 = re.sub(r"\s{2,}", " ", new).strip(" -–—:;,")
        # ripristina prefisso se la pulizia lo ha intaccato
        if not new2.startswith("Farmaco:"):
            body = re.sub(r"^Farmaco\s*:?\s*", "", new2).strip()
            new2 = f"Farmaco: {body}"
        if new2 != name:
            stats["name_cleaned"] += 1
        v["nome"] = new2

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 5:", stats)
    # verifica
    nd = [v["nome"] for v in d["voci"] if re.search(r"-\s*Nd\s*$", v.get("nome", ""))]
    farm = [v for v in d["voci"] if v.get("tipo_contenuto") == "farmaco"]
    print("farmaci taggati:", len(farm), "| residui '- Nd':", len(nd))
    print("FASE 5 completata.")


if __name__ == "__main__":
    main()
