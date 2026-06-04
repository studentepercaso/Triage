#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 6 - Traduzione residui inglese (sezioni english-heavy, EM e non-EM).
Strategia: GoogleTranslator(source='en', target='it') sulle sezioni miste (l'auto-detect
lascia i frammenti inglesi). Pre-pulizia sillabazione PDF. Resumable via progress file.
Lavora in place sul dataset canonico.
"""
import json, re, sys, time
sys.stdout.reconfigure(encoding="utf-8")
from deep_translator import GoogleTranslator

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
PROG = "bonifica_traduzione_progress.json"
MAXLEN = 4500

EN = set("the and with of for is are be was were has have this that from which patients should may increased decreased treatment blood heart disease cause clinical signs therapy management acute chronic following associated between within their there when while because animals dogs cats".split())
IT = set("il lo la di che per con una uno del della nei alla sono essere stato non come anche piu questa questo dei alle agli trattamento sangue cuore malattia causa segni terapia gestione acuta cronica seguente associata tra entro loro quando mentre perche animali cani gatti".split())


def en_heavy(t):
    toks = re.findall(r"[a-zA-Z']+", (t or "").lower())
    if len(toks) < 15:
        return False
    en = sum(1 for w in toks if w in EN)
    it = sum(1 for w in toks if w in IT)
    return en >= 5 and en > it * 1.3


def preclean(t):
    # unisci sillabazione PDF "assess- ment" -> "assessment"
    return re.sub(r"(\w)-\s+(\w)", r"\1\2", t)


def chunks(t, n=MAXLEN):
    parts = re.split(r"(?<=[.!?])\s+", t)
    buf, out = "", []
    for p in parts:
        if len(buf) + len(p) + 1 > n:
            if buf:
                out.append(buf)
            if len(p) > n:
                for i in range(0, len(p), n):
                    out.append(p[i:i + n])
                buf = ""
            else:
                buf = p
        else:
            buf = (buf + " " + p).strip()
    if buf:
        out.append(buf)
    return out


def main():
    d = json.load(open(DB, encoding="utf-8"))
    try:
        prog = json.load(open(PROG, encoding="utf-8"))
    except Exception:
        prog = {}

    tr = GoogleTranslator(source="en", target="it")
    SKIP = {"FONTI_ESTERNE"}  # titoli fonte in inglese: legittimi, NON tradurre
    targets = []
    for vi, v in enumerate(d["voci"]):
        for k, t in (v.get("sezioni") or {}).items():
            if k in SKIP:
                continue
            if isinstance(t, str) and en_heavy(t):
                targets.append((vi, k))
    print(f"sezioni da tradurre: {len(targets)}", flush=True)

    done = 0
    for n, (vi, k) in enumerate(targets, 1):
        v = d["voci"][vi]
        key = f"{v.get('nome')}||{k}"
        if key in prog:
            v["sezioni"][k] = prog[key]
            continue
        src = preclean(v["sezioni"][k])
        try:
            out = []
            for ch in chunks(src):
                if ch.strip():
                    out.append(tr.translate(ch) or ch)
                time.sleep(0.25)
            res = re.sub(r"\s{2,}", " ", " ".join(out)).strip()
            v["sezioni"][k] = res
            prog[key] = res
            done += 1
        except Exception as e:
            print(f"  [WARN] fail {key[:50]}: {type(e).__name__} {str(e)[:80]}", flush=True)
        if n % 10 == 0:
            json.dump(prog, open(PROG, "w", encoding="utf-8"), ensure_ascii=False)
            json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
            print(f"  ...{n}/{len(targets)} (tradotte {done})", flush=True)

    json.dump(prog, open(PROG, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    # ricontrollo residui
    rem = sum(1 for v in d["voci"] for t in (v.get("sezioni") or {}).values() if isinstance(t, str) and en_heavy(t))
    print(f"FASE 6 completata. tradotte ora: {done}. Sezioni english-heavy residue: {rem}", flush=True)


if __name__ == "__main__":
    main()
