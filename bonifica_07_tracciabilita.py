#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 7 - Tracciabilita + pulizia code bibliografiche.
- Aggiunge campo 'origine' (provenienza) a ogni voce che ne e priva.
- Rimuove code bibliografiche / autori / 'Letture consigliate' in coda alle sezioni cliniche.
Lavora in place sul dataset canonico.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

BIBLIO_HDR = re.compile(
    r"(Letture\s+consigliate|Letture\s+raccomandate|Suggested\s+Reading|Further\s+Reading|References|Bibliografia|REFERENCES|Riferimenti\s+bibliografici)\b.*$",
    re.I | re.S,
)
AUTHOR_TAIL = re.compile(r"\s*(?:Autor[ei]|Author[s]?)\s*:?.{0,120}$", re.I)
SKIP_SECTIONS = {"FONTI_ESTERNE", "MISCELLANEA", "VEDERE_ANCHE", "ABBREVIAZIONI", "TESTO_COMPLETO", "BIBLIOGRAFIA"}

stats = {"origine_added": 0, "biblio_stripped": 0, "author_stripped": 0}


def provenienza(v):
    if v.get("origine"):
        return v["origine"]
    nome = v.get("nome") or ""
    page = v.get("numero_pagina")
    if "[EM]" in nome:
        return "Testi di supporto: medicina d'urgenza e terapia intensiva (libri locali)"
    if isinstance(page, int) and page > 0:
        return "Blackwell's Five-Minute Veterinary Consult: Canine & Feline (7th ed.)"
    return "Integrazione fonti esterne (linee guida / PubMed)"


def main():
    d = json.load(open(DB, encoding="utf-8"))
    for v in d["voci"]:
        if not v.get("origine"):
            v["origine"] = provenienza(v)
            stats["origine_added"] += 1
        sez = v.get("sezioni") or {}
        for k, t in list(sez.items()):
            if k in SKIP_SECTIONS or not isinstance(t, str):
                continue
            new = t
            m = BIBLIO_HDR.search(new)
            if m and m.start() > 100:  # mantieni il contenuto clinico prima della coda
                new = new[: m.start()].strip()
                stats["biblio_stripped"] += 1
            new2 = AUTHOR_TAIL.sub("", new).strip()
            if new2 != new:
                stats["author_stripped"] += 1
                new = new2
            sez[k] = new
        v["sezioni"] = sez

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 7:", stats)
    miss = sum(1 for v in d["voci"] if not v.get("origine"))
    print("voci senza origine:", miss)
    print("FASE 7 completata.")


if __name__ == "__main__":
    main()
