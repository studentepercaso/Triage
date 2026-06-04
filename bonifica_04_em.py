#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 4 - Normalizzazione voci [EM].
- Pulisce titoli heading-capitolo ([EM] CAPITOLO/PARTE/... -> topic).
- Deriva titolo breve dalle frasi-in-titolo (preservando il testo nella sezione).
- Riclassifica tipo_contenuto: procedure -> disease, salvo procedure reali (euristica).
Lavora in place. Dopo questo script, rieseguire bonifica_03_duplicati.py per fondere i topic ora collidenti.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

HEAD_RE = re.compile(r"^\s*(?:CAPITOLO|CAP\.?|PARTE|SEZIONE|APPENDICE)\s+[0-9IVXLC]*\s*", re.I)
ART_RE = re.compile(r"^(l['’]|lo |la |il |le |gli |i |un |una |uno |gli |dell['’])", re.I)
VERB_SPLIT = re.compile(r"\s+(?:è|e'|sono|viene|vengono|rappresenta|rappresentano|pu[oò]|comporta|consiste|indica|si\s|definit\w*|costituisc\w*)\b", re.I)
PROC_KW = re.compile(r"ventilaz|rianimaz|cardiopolmonar|\brcp\b|ossigeno|fluidoterap|monitoraggio|trasfusion|analges|sedaz|anestes|intubaz|cateter|accesso vascolare|drenagg|toracocentesi|addominocentesi|dialisi|supporto respiratorio|punteggio|biosicurezza|decontaminaz|ecograf|\bafast\b|\btfast\b|tubo|sondino|accesso venoso", re.I)

stats = {"head_clean": 0, "sentence_clean": 0, "reclass_disease": 0, "kept_procedure": 0}


def short_title(s):
    s = s.strip()
    m = ART_RE.match(s)
    if m:
        s = s[m.end():]
    s = VERB_SPLIT.split(s, 1)[0]
    s = s.split(".")[0].strip(" ,.:;")
    words = s.split()
    if len(words) > 8:
        s = " ".join(words[:8])
    return s[:1].upper() + s[1:] if s else s


def main():
    d = json.load(open(DB, encoding="utf-8"))
    for v in d["voci"]:
        name = v.get("nome") or ""
        if "[EM]" not in name:
            continue
        body = name.replace("[EM]", "", 1).strip()

        # 1) heading-capitolo
        if HEAD_RE.match(body):
            body2 = HEAD_RE.sub("", body).strip()
            if body2:
                body = body2[:1].upper() + body2[1:]
            stats["head_clean"] += 1

        # 2) frase-in-titolo (>9 parole) -> titolo breve, testo resta nelle sezioni
        if len(body.split()) > 9:
            st = short_title(body)
            if st and len(st.split()) <= 8:
                # assicura che la frase completa sia nel testo (DEFINIZIONE)
                sez = v.get("sezioni") or {}
                full = body
                if not any(full[:40] in (t or "") for t in sez.values() if isinstance(t, str)):
                    sez["DEFINIZIONE"] = (full + ("\n" + sez.get("DEFINIZIONE", "") if sez.get("DEFINIZIONE") else "")).strip()
                    v["sezioni"] = sez
                body = st
                stats["sentence_clean"] += 1

        v["nome"] = f"[EM] {body}".strip()

        # 3) riclassifica tipo
        if v.get("tipo_contenuto") == "procedure":
            if PROC_KW.search(body):
                stats["kept_procedure"] += 1
            else:
                v["tipo_contenuto"] = "disease"
                stats["reclass_disease"] += 1

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 4:", stats)
    # quante voci heading-like restano
    rem = [v["nome"] for v in d["voci"] if re.search(r"\b(CAPITOLO|PARTE|PUNTI CHIAVE|SEZIONE)\b", v.get("nome", ""), re.I)]
    print("titoli heading-like residui:", len(rem), rem[:6])
    print("FASE 4 completata. Rieseguire bonifica_03_duplicati.py per fondere topic collidenti.")


if __name__ == "__main__":
    main()
