#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 0 - Pulizia encoding (NON mojibake: i dati sono UTF-8 corretti).
Rimuove caratteri di controllo, soft hyphen e normalizza spazi speciali.
Lavora in place sul dataset canonico (backup .backup_prebonifica.json gia creato).
"""
import json, re, sys, io
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

# caratteri di controllo da rimuovere (mantieni \n=0x0a). \t e \r -> spazio
CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
SPECIAL_SPACE = dict.fromkeys([0xA0, 0x2002, 0x2003, 0x2009, 0x09, 0x0D], " ")
SOFT_HYPHEN = "­"

stats = {"ctrl": 0, "soft_hyphen": 0, "special_space": 0, "fields": 0, "collapsed": 0}


def clean(s):
    if not isinstance(s, str) or not s:
        return s
    orig = s
    stats["ctrl"] += len(CTRL.findall(s))
    s = CTRL.sub(" ", s)
    n_sh = s.count(SOFT_HYPHEN)
    if n_sh:
        stats["soft_hyphen"] += n_sh
        s = s.replace(SOFT_HYPHEN, "")
    for cp, repl in SPECIAL_SPACE.items():
        ch = chr(cp)
        c = s.count(ch)
        if c:
            stats["special_space"] += c
            s = s.replace(ch, repl)
    # collassa run di spazi/tab (NON newline) preservando le righe
    s2 = re.sub(r"[ \t]{2,}", " ", s)
    s2 = re.sub(r" *\n *", "\n", s2)
    if s2 != s:
        stats["collapsed"] += 1
    s = s2.strip()
    if s != orig:
        stats["fields"] += 1
    return s


def walk(obj):
    if isinstance(obj, dict):
        return {k: walk(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [walk(v) for v in obj]
    if isinstance(obj, str):
        return clean(obj)
    return obj


def main():
    d = json.load(open(DB, encoding="utf-8"))
    d = walk(d)
    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 0 completata. Statistiche:")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    # verifica residui
    raw = open(DB, encoding="utf-8").read()
    import collections
    res = collections.Counter()
    for c in raw:
        o = ord(c)
        if (0 <= o <= 8) or o in (0x0b, 0x0c) or (0x0e <= o <= 0x1f) or o == 0xAD:
            res[hex(o)] += 1
    print("  residui control/soft-hyphen:", dict(res) or "0 (pulito)")


if __name__ == "__main__":
    main()
