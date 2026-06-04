#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bonifica Fase 2 - Normalizzazione sezioni non canoniche.
- Merge varianti: CAUSA->CAUSE, ATTIVIT->ATTIVITA, INCIDENZA_PREVALENZA->INCIDENZA/PREVALENZA, FULL_TEXT->TESTO_COMPLETO
- Fold sigle misparse (FELV/FIV/IMHA/PTE/PTCL_NOS/TZL/CANE/GATTO) -> MISCELLANEA
- VARIE: voci farmaco -> MISCELLANEA; voci cliniche -> split granulare in sezioni canoniche
- Dichiara sezioni legittime; invariante: ogni sezione usata in sezioni_disponibili
Lavora in place sul dataset canonico.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

RENAME = {
    "CAUSA": "CAUSE",
    "ATTIVIT": "ATTIVITA",
    "INCIDENZA_PREVALENZA": "INCIDENZA/PREVALENZA",
    "FULL_TEXT": "TESTO_COMPLETO",
}
FOLD_MISC = {"FELV", "FIV", "IMHA", "PTE", "PTCL_NOS", "TZL", "CANE", "GATTO"}
DECLARE = ["AGGIORNAMENTI_UE", "AGGIORNAMENTI_UE_INLINE", "SINONIMI",
           "POSSIBILI_COMPLICAZIONI", "CONDIZIONI_ASSOCIATE", "ZOONOSI", "GRAVIDANZA_FERTILITA"]

# marker -> sezione target per lo split di VARIE (voci cliniche)
VARIE_MARKERS = [
    (re.compile(r"CONDIZIONI ASSOCIATE|ASSOCIATED CONDITIONS", re.I), "CONDIZIONI_ASSOCIATE"),
    (re.compile(r"FATTORI (?:CORRELATI|LEGATI) ALL'ET[ÀA]|AGE[- ]RELATED FACTORS", re.I), "FATTORI_RISCHIO"),
    (re.compile(r"POTENZIALE ZO?ONOTICO|ZOONOTIC POTENTIAL", re.I), "ZOONOSI"),
    (re.compile(r"GRAVIDANZA[­/ ]?FERTILIT[ÀA]|PREGNANCY/FERTILITY", re.I), "GRAVIDANZA_FERTILITA"),
    (re.compile(r"SINONIMI|SYNONYMS", re.I), "SINONIMI"),
]

stats = {"rename_merge": 0, "fold_misc": 0, "varie_farmaco": 0, "varie_clinic": 0, "varie_segments": 0}


def norm_txt(s):
    return re.sub(r"\s+", " ", (s or "")).strip(" .•◦●-")


def append_section(sez, target, text):
    text = norm_txt(text)
    if not text or text.upper() in ("N/A", "NA", "NONE"):
        return
    cur = sez.get(target, "")
    if text in cur:
        return
    sez[target] = (cur + ("\n" if cur else "") + text).strip()


def dedup_blocks(text):
    """Collassa ripetizioni: tiene frasi uniche preservando l'ordine."""
    parts = re.split(r"(?<=[.•])\s+", text)
    seen, out = set(), []
    for p in parts:
        k = norm_txt(p).lower()
        if k and k not in seen:
            seen.add(k)
            out.append(p.strip())
    return " ".join(out)


def split_varie_clinic(text, sez):
    text = dedup_blocks(text)
    # trova posizioni dei marker
    hits = []
    for rx, target in VARIE_MARKERS:
        for m in rx.finditer(text):
            hits.append((m.start(), m.end(), target))
    hits.sort()
    if not hits:
        append_section(sez, "MISCELLANEA", text)
        return 0
    # testo prima del primo marker -> MISCELLANEA
    if hits[0][0] > 0:
        append_section(sez, "MISCELLANEA", text[: hits[0][0]])
    for i, (s, e, target) in enumerate(hits):
        end = hits[i + 1][0] if i + 1 < len(hits) else len(text)
        content = text[e:end]
        append_section(sez, target, content)
        stats["varie_segments"] += 1
    return len(hits)


def main():
    d = json.load(open(DB, encoding="utf-8"))
    for v in d["voci"]:
        sez = v.get("sezioni") or {}
        if not isinstance(sez, dict):
            continue
        is_farmaco = (v.get("nome") or "").startswith("Farmaco:")

        # A) rename/merge varianti
        for old, new in RENAME.items():
            if old in sez:
                append_section(sez, new, sez.pop(old))
                stats["rename_merge"] += 1

        # B) fold sigle -> MISCELLANEA
        for key in list(sez.keys()):
            if key in FOLD_MISC:
                append_section(sez, "MISCELLANEA", f"{key}: {sez.pop(key)}")
                stats["fold_misc"] += 1

        # C/D) VARIE
        if "VARIE" in sez:
            varie = sez.pop("VARIE")
            if is_farmaco:
                append_section(sez, "MISCELLANEA", varie)
                stats["varie_farmaco"] += 1
            else:
                split_varie_clinic(varie, sez)
                stats["varie_clinic"] += 1

        v["sezioni"] = sez

    # E) ricostruisci sezioni_disponibili: base canonica dal backup (52) + nuove dichiarate
    BK = DB.replace(".json", ".backup_prebonifica.json")
    base = json.load(open(BK, encoding="utf-8"))["sezioni_disponibili"]
    it_base = list(base.get("italiano") or [])
    en_base = list(base.get("inglese") or [])
    EN_LABELS = {
        "AGGIORNAMENTI_UE": "EU_UPDATES", "AGGIORNAMENTI_UE_INLINE": "EU_UPDATES_INLINE",
        "SINONIMI": "SYNONYMS", "POSSIBILI_COMPLICAZIONI": "POSSIBLE_COMPLICATIONS",
        "CONDIZIONI_ASSOCIATE": "ASSOCIATED_CONDITIONS", "ZOONOSI": "ZOONOSIS",
        "GRAVIDANZA_FERTILITA": "PREGNANCY_FERTILITY",
    }
    for s in DECLARE:
        if s not in it_base:
            it_base.append(s)
            en_base.append(EN_LABELS.get(s, s))
    d["sezioni_disponibili"]["italiano"] = it_base
    d["sezioni_disponibili"]["inglese"] = en_base
    final = it_base

    used_keys = set()
    for v in d["voci"]:
        used_keys |= set((v.get("sezioni") or {}).keys())

    # F) invariante
    decl = set(final)
    orphan_sec = sorted(used_keys - decl)
    print("FASE 2:", stats)
    print("sezioni dichiarate:", len(final), "| usate:", len(used_keys), "| non dichiarate:", orphan_sec)
    assert not orphan_sec, f"Sezioni usate non dichiarate: {orphan_sec}"

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    print("FASE 2 completata.")


if __name__ == "__main__":
    main()
