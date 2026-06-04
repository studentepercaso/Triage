#!/usr/bin/env python3
"""
Normalizza la struttura delle sezioni nel database tradotto.

Attuale intervento:
- ricrea la sezione FOLLOW_UP quando presente nel testo originale (FOLLOW-UP)
- rigenera testo_completo in base all'ordine delle sezioni

Uso:
  python normalizza_sezioni.py -i veterinary_database_tradotto.json -o veterinary_database_tradotto.json
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Optional

SECTIONS_EN = [
    "ABBREVIATIONS",
    "ABNORMAL FINDINGS",
    "ACTIVITY",
    "ALTERNATIVE DRUG(S)",
    "APPROPRIATE HEALTH CARE",
    "BASICS",
    "CAUSES",
    "CBC/BIOCHEMISTRY/URINALYSIS",
    "CLIENT EDUCATION",
    "CONTRAINDICATIONS",
    "CRITICAL VALUES",
    "DEFINITION",
    "DIAGNOSIS",
    "DIAGNOSTIC PROCEDURES",
    "DIET",
    "DIFFERENTIAL DIAGNOSIS",
    "DRUG(S) OF CHOICE",
    "ECG Features",
    "FOLLOW-UP",
    "GENETICS",
    "HISTORICAL FINDINGS",
    "IMAGING",
    "INCIDENCE/PREVALENCE",
    "INFLUENCES OF SIGNALMENT",
    "INTERFERING FACTORS",
    "MEDICATIONS",
    "MISCELLANEOUS",
    "NURSING CARE",
    "OTHER LABORATORY TESTS",
    "OVERVIEW",
    "PATHOLOGIC FINDINGS",
    "PATHOPHYSIOLOGY",
    "PATIENT MONITORING",
    "PHYSICAL EXAMINATION FINDINGS",
    "POSSIBLE INTERACTIONS",
    "PRECAUTIONS",
    "PREVENTION/AVOIDANCE",
    "PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY",
    "PROGNOSIS",
    "QUESTIONS TO ASK THE OWNER",
    "RISK FACTORS",
    "SEE ALSO",
    "SIGNALMENT",
    "SIGNS",
    "SURGICAL CONSIDERATIONS",
    "SYSTEMS AFFECTED",
    "TEST EXPLANATION AND RELATED PHYSIOLOGY",
    "TREATMENT",
    "TYPE OF PROCEDURE",
    "TYPE OF SPECIMEN",
]

COMBINED_HEADINGS = [
    ("DIAGNOSIS DIFFERENTIAL DIAGNOSIS", "DIAGNOSIS\nDIFFERENTIAL DIAGNOSIS"),
    ("MEDICATIONS DRUG(S) OF CHOICE", "MEDICATIONS\nDRUG(S) OF CHOICE"),
    ("FOLLOW-UP PATIENT MONITORING", "FOLLOW-UP\nPATIENT MONITORING"),
    ("TREATMENT APPROPRIATE HEALTH CARE", "TREATMENT\nAPPROPRIATE HEALTH CARE"),
    ("CONTRAINDICATIONS/POSSIBLE INTERACTIONS", "CONTRAINDICATIONS\nPOSSIBLE INTERACTIONS"),
    ("BASICS OVERVIEW", "BASICS\nOVERVIEW"),
    ("BASICS DEFINITION", "BASICS\nDEFINITION"),
    ("MISCELLANEOUS ABBREVIATIONS", "MISCELLANEOUS\nABBREVIATIONS"),
    ("MISCELLANEOUS SEE ALSO", "MISCELLANEOUS\nSEE ALSO"),
    ("GENETICS N/A INCIDENCE/PREVALENCE", "GENETICS\nINCIDENCE/PREVALENCE"),
    ("GEOGRAPHIC DISTRIBUTION N/A SIGNALMENT", "INCIDENCE/PREVALENCE\nSIGNALMENT"),
    ("DIAGNOSTIC PROCEDURES ECG", "DIAGNOSTIC PROCEDURES\nECG Features"),
]

SUBSECTION_REMAP = {
    "EXPECTED COURSE AND PROGNOSIS": "PROGNOSIS",
    "POSSIBLE COMPLICATIONS": "MISCELLANEOUS",
    "MISCELLANEOUS ASSOCIATED CONDITIONS": "MISCELLANEOUS",
    "INTERNET RESOURCES": "MISCELLANEOUS",
    "AGE-RELATED FACTORS": "MISCELLANEOUS",
    "GEOGRAPHIC DISTRIBUTION": "INCIDENCE/PREVALENCE",
    "ZOONOTIC POTENTIAL": "MISCELLANEOUS",
    "PREGNANCY/FERTILITY/BREEDING": "MISCELLANEOUS",
    "SYNONYMS": "MISCELLANEOUS",
}


def _flex_pattern(pat: str) -> str:
    # consente spazi/linebreak tra parole e spazi attorno a "/"
    tokens = pat.split(" ")
    out = []
    for tok in tokens:
        if "/" in tok:
            parts = tok.split("/")
            out.append(r"\s*/\s*".join(re.escape(p) for p in parts))
        else:
            out.append(re.escape(tok))
    return r"\b" + r"\s+".join(out) + r"\b"


def _normalize_headings(text: str) -> str:
    if not text:
        return ""
    t = text
    for pat, repl in COMBINED_HEADINGS:
        t = re.sub(_flex_pattern(pat), repl, t, flags=re.IGNORECASE)
    for pat, repl in SUBSECTION_REMAP.items():
        t = re.sub(_flex_pattern(pat), repl, t, flags=re.IGNORECASE)
    return t


def parse_sections(text: str) -> Dict[str, str]:
    if not text:
        return {}

    text = _normalize_headings(text)
    section_pattern = r"\b(" + "|".join(re.escape(s) for s in SECTIONS_EN) + r")\b"
    matches = list(re.finditer(section_pattern, text))
    if not matches:
        return {}

    out: Dict[str, str] = {}
    for i, match in enumerate(matches):
        name = match.group(1)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        content = text[start:end].strip()
        content = re.sub(r"\s+", " ", content)
        if content:
            out[name] = content
    return out


def build_full_text(sezioni: Dict[str, str], order: Optional[List[str]] = None) -> str:
    parts: List[str] = []
    used = set()
    if order:
        for k in order:
            if k in sezioni and sezioni[k]:
                parts.append(f"[{k}]\n{sezioni[k]}")
                used.add(k)
    for k, v in sezioni.items():
        if k in used:
            continue
        if v:
            parts.append(f"[{k}]\n{v}")
    return "\n\n".join(parts).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalizza sezioni e rigenera testo_completo")
    parser.add_argument("-i", "--input", default="veterinary_database_tradotto.json")
    parser.add_argument("-o", "--output", default="veterinary_database_tradotto.json")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        raise SystemExit(f"Input non trovato: {input_path}")

    data = json.loads(input_path.read_text(encoding="utf-8"))
    voci = data.get("voci", [])

    sezioni_info = data.get("sezioni_disponibili", {}) or {}
    order = sezioni_info.get("italiano") or None
    mappatura = sezioni_info.get("mappatura", {}) or {}

    added_sections = 0
    added_by_key: Dict[str, int] = {}
    rebuilt = 0

    for voce in voci:
        sezioni = voce.get("sezioni") or {}
        original_text = voce.get("testo_completo_originale") or ""
        sections_en = parse_sections(original_text)

        # Aggiungi sezioni mancanti dal testo originale (mappando EN -> IT)
        for en_name, content in sections_en.items():
            it_name = mappatura.get(en_name, en_name)
            if it_name not in sezioni or not str(sezioni.get(it_name, "")).strip():
                sezioni[it_name] = content.strip()
                added_sections += 1
                added_by_key[it_name] = added_by_key.get(it_name, 0) + 1

        voce["sezioni"] = sezioni
        voce["testo_completo"] = build_full_text(sezioni, order)
        rebuilt += 1

    data["voci"] = voci
    meta = dict(data.get("metadata") or {})
    meta["sezioni_mancanti_aggiunte"] = True
    meta["sezioni_aggiunte_count"] = added_sections
    meta["sezioni_aggiunte_dettaglio"] = dict(sorted(added_by_key.items(), key=lambda x: x[1], reverse=True)[:20])
    data["metadata"] = meta

    Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] sezioni aggiunte: {added_sections} • testo_completo ricostruito: {rebuilt}")


if __name__ == "__main__":
    main()
