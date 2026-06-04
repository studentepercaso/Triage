#!/usr/bin/env python3
import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Tuple


INLINE_MARKER = "[AGGIORNAMENTI_UE_INLINE]"

CATEGORY_NORMALIZATION = [
    (re.compile(r"VACCINAZ", re.IGNORECASE), "VACCINAZIONI"),
    (re.compile(r"NUTRIZ", re.IGNORECASE), "NUTRIZIONE"),
    (re.compile(r"ODONTO", re.IGNORECASE), "ODONTOIATRIA"),
    (re.compile(r"ENDOSCOP|BIOPS", re.IGNORECASE), "ENDOSCOPIA/BIOPSIA"),
    (re.compile(r"LABORATOR|DIAGNOSTIC", re.IGNORECASE), "LABORATORIO/DIAGNOSTICA"),
]

CATEGORY_HEADER_RX = re.compile(r"\s*-\s*([A-ZÀ-Ü][A-ZÀ-Ü/ ]{2,})\s*:\s*")

REMOVE_INTRO_RX = re.compile(
    r"^\s*Sintesi automatica basata su fonti esterne collegate\s*\(verifica sempre il documento originale\)\.?\s*",
    re.IGNORECASE,
)

REMOVE_LABEL_RX = re.compile(r"^\s*AGGIORNAMENTI_UE(?:_INLINE)?\s*", re.IGNORECASE)


CATEGORY_KEYWORDS: Dict[str, List[str]] = {
    "VACCINAZIONI": [
        "vaccin",
        "immun",
        "booster",
        "richiam",
        "rabbia",
        "rabies",
        "parvo",
        "cimur",
        "distemper",
        "lepto",
        "leptosp",
        "calici",
        "herpes",
        "adenovirus",
        "felv",
        "fiv",
        "panleuco",
        "infett",
    ],
    "ODONTOIATRIA": [
        "dent",
        "dente",
        "denti",
        "stomat",
        "gengiv",
        "parodont",
        "carie",
        "tooth",
        "teeth",
        "mandib",
        "mascell",
    ],
    "ENDOSCOPIA/BIOPSIA": [
        "endoscop",
        "biops",
        "istopat",
        "histopat",
        "gastro",
        "intestin",
        "duoden",
        "ileo",
        "colon",
        "colit",
        "enter",
        "vomit",
        "diarre",
        "gi ",
    ],
    "NUTRIZIONE": [
        "nutriz",
        "dieta",
        "aliment",
        "obes",
        "sovrappes",
        "cache",
        "anoress",
        "inappet",
        "appet",
        "peso",
        "bcs",
        "mcs",
        "body condition",
        "muscle condition",
    ],
}


def load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def save_json(path: Path, data: Dict[str, Any]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))


def normalize_category(raw: str) -> str:
    t = (raw or "").strip().upper()
    t = re.sub(r"\s+", " ", t)
    for rx, canon in CATEGORY_NORMALIZATION:
        if rx.search(t):
            return canon
    return t


def cleanup_update_text(raw: str) -> str:
    text = (raw or "").replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        return ""

    # Elimina eventuale blocco duplicato in coda.
    inline_idx = text.find("\nAGGIORNAMENTI_UE_INLINE")
    if inline_idx >= 0:
        text = text[:inline_idx].strip()

    text = REMOVE_LABEL_RX.sub("", text).strip()
    text = REMOVE_INTRO_RX.sub("", text).strip()
    text = re.sub(r"\s+", " ", text).strip()
    return text


def split_category_blocks(clean_text: str) -> List[Tuple[str, str, List[str]]]:
    if not clean_text:
        return []

    matches = list(CATEGORY_HEADER_RX.finditer(clean_text))
    out: List[Tuple[str, str, List[str]]] = []

    if not matches:
        # Fallback: nessun header categoria riconoscibile.
        parts = [p.strip(" -") for p in re.split(r"\s+-\s+", clean_text) if p.strip()]
        bullets = [p for p in parts[1:] if len(p) >= 12] if len(parts) > 1 else []
        if bullets:
            out.append(("GENERICA", parts[0] if parts else "", bullets))
        return out

    for i, m in enumerate(matches):
        cat = normalize_category(m.group(1))
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(clean_text)
        segment = clean_text[start:end].strip()
        if not segment:
            continue

        parts = [p.strip(" -") for p in re.split(r"\s+-\s+", segment) if p.strip()]
        if not parts:
            continue

        source = parts[0]
        bullets: List[str] = []
        for p in parts[1:]:
            p = re.sub(r"\s+", " ", p).strip(" -")
            if not p:
                continue
            if p.upper().startswith("AGGIORNAMENTI_UE"):
                continue
            if CATEGORY_HEADER_RX.match(f"- {p}"):
                continue
            if len(p) < 10:
                continue
            bullets.append(p)

        if bullets:
            out.append((cat, source, dedupe_keep_order(bullets)))
    return out


def build_entry_context(entry: Dict[str, Any]) -> Tuple[str, str]:
    name = (entry.get("nome") or "").strip()
    name_orig = (entry.get("nome_originale") or "").strip()
    name_blob = f"{name} {name_orig}".strip().lower()

    sections = entry.get("sezioni")
    chunks: List[str] = [name_blob]
    if isinstance(sections, dict):
        preferred = [
            "DEFINIZIONE",
            "PANORAMICA",
            "SEGNI_CLINICI",
            "DIAGNOSI",
            "DIAGNOSI_DIFFERENZIALE",
            "TRATTAMENTO",
            "PREVENZIONE",
            "DIETA",
            "PROCEDURE_DIAGNOSTICHE",
            "DIAGNOSTICA_IMMAGINI",
            "RISULTATI_PATOLOGICI",
        ]
        for key in preferred:
            val = sections.get(key)
            if isinstance(val, str) and val.strip():
                chunks.append(val[:900])
    full_blob = " ".join(chunks).lower()
    full_blob = re.sub(r"\s+", " ", full_blob).strip()
    return name_blob, full_blob


def count_keyword_hits(text: str, keywords: List[str]) -> int:
    if not text:
        return 0
    hits = 0
    for kw in keywords:
        if kw in text:
            hits += 1
    return hits


def category_hit_counts(entry: Dict[str, Any], category: str) -> Tuple[int, int]:
    name_blob, full_blob = build_entry_context(entry)
    kws = CATEGORY_KEYWORDS.get(category, [])
    if not kws:
        return (0, 0)
    return (count_keyword_hits(name_blob, kws), count_keyword_hits(full_blob, kws))


def category_relevance_score(entry: Dict[str, Any], category: str, name_hits: int = -1, body_hits: int = -1) -> int:
    sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
    if name_hits < 0 or body_hits < 0:
        name_hits, body_hits = category_hit_counts(entry, category)
    score = (name_hits * 2) + body_hits

    if category == "NUTRIZIONE":
        if isinstance(sections.get("DIETA"), str) and sections.get("DIETA").strip():
            score += 1
        if isinstance(sections.get("FOLLOW_UP"), str) and sections.get("FOLLOW_UP").strip():
            score += 1
    elif category == "VACCINAZIONI":
        if isinstance(sections.get("PREVENZIONE"), str) and sections.get("PREVENZIONE").strip():
            score += 1
    elif category == "ODONTOIATRIA":
        if isinstance(sections.get("PROCEDURE_DIAGNOSTICHE"), str) and sections.get("PROCEDURE_DIAGNOSTICHE").strip():
            score += 1
    elif category == "ENDOSCOPIA/BIOPSIA":
        if isinstance(sections.get("PROCEDURE_DIAGNOSTICHE"), str) and sections.get("PROCEDURE_DIAGNOSTICHE").strip():
            score += 1
        if isinstance(sections.get("DIAGNOSI_DIFFERENZIALE"), str) and sections.get("DIAGNOSI_DIFFERENZIALE").strip():
            score += 1

    return score


def category_min_score(entry: Dict[str, Any], category: str) -> int:
    sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
    if category == "NUTRIZIONE":
        # Nutrizione e meno specifica: tollera soglia bassa solo se esiste una sezione dieta.
        if isinstance(sections.get("DIETA"), str) and sections.get("DIETA").strip():
            return 1
        return 2
    return 2


def category_guard_ok(entry: Dict[str, Any], category: str) -> bool:
    _, full_blob = build_entry_context(entry)
    if category == "ODONTOIATRIA":
        return count_keyword_hits(full_blob, CATEGORY_KEYWORDS["ODONTOIATRIA"]) > 0
    if category == "ENDOSCOPIA/BIOPSIA":
        has_core = any(x in full_blob for x in ("endoscop", "biops", "istopat", "histopat"))
        has_gi = any(x in full_blob for x in ("gastro", "intestin", "duoden", "ileo", "colon", "diarre", "vomit"))
        return has_core or has_gi
    return True


def keep_category(entry: Dict[str, Any], category: str) -> Tuple[bool, int]:
    name_hits, body_hits = category_hit_counts(entry, category)
    score = category_relevance_score(entry, category, name_hits=name_hits, body_hits=body_hits)
    if (name_hits + body_hits) <= 0:
        return False, score
    min_score = category_min_score(entry, category)
    if score < min_score:
        return False, score
    if not category_guard_ok(entry, category):
        return False, score
    return True, score


def dedupe_keep_order(items: List[str]) -> List[str]:
    seen = set()
    out = []
    for item in items:
        key = re.sub(r"\W+", "", item.casefold())
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def choose_target_section(category: str, bullet: str, sections: Dict[str, str]) -> str:
    txt = (bullet or "").casefold()
    has = lambda k: isinstance(sections.get(k), str) and bool(sections.get(k).strip())

    if "follow-up" in txt or "follow up" in txt or "monitoraggio" in txt or "rivalutazione" in txt:
        return "FOLLOW_UP"

    if category == "VACCINAZIONI":
        return "PREVENZIONE"

    if category == "NUTRIZIONE":
        return "DIETA"

    if category in {"ODONTOIATRIA", "ENDOSCOPIA/BIOPSIA", "LABORATORIO/DIAGNOSTICA"}:
        if any(k in txt for k in ("radiograf", "imaging", "ecograf", "intraorali")):
            if has("DIAGNOSTICA_IMMAGINI"):
                return "DIAGNOSTICA_IMMAGINI"
            return "PROCEDURE_DIAGNOSTICHE"
        if "istopatolog" in txt and has("RISULTATI_PATOLOGICI"):
            return "RISULTATI_PATOLOGICI"
        return "PROCEDURE_DIAGNOSTICHE"

    if "educazione" in txt or "domiciliar" in txt or "proprietario" in txt:
        return "EDUCAZIONE_PROPRIETARIO"

    return "VARIE"


def strip_existing_inline_block(text: str) -> str:
    if not text:
        return ""
    idx = text.find(INLINE_MARKER)
    if idx >= 0:
        return text[:idx].strip()
    # Pulizia extra per vecchi marker testuali non bracketed.
    idx2 = text.find("AGGIORNAMENTI_UE_INLINE")
    if idx2 >= 0:
        return text[:idx2].strip()
    return text.strip()


def build_inline_block(section_items: List[Tuple[str, str]]) -> str:
    # section_items: [(categoria, bullet), ...]
    lines = [INLINE_MARKER, "Aggiornamento UE integrato (in caso di conflitto prevalgono le indicazioni seguenti):"]
    for cat, bullet in section_items:
        lines.append(f"• [{cat}] {bullet}")
    return "\n".join(lines).strip()


def update_section_registry(db: Dict[str, Any]) -> None:
    for holder in (db, db.get("metadata", {})):
        if not isinstance(holder, dict):
            continue
        sd = holder.get("sezioni_disponibili")
        if not isinstance(sd, dict):
            continue
        for lang in ("italiano", "inglese"):
            arr = sd.get(lang)
            if isinstance(arr, list):
                sd[lang] = [x for x in arr if x != "AGGIORNAMENTI_UE"]
        holder["sezioni_disponibili"] = sd


def process_collection(entries: Dict[str, Any], counters: Counter) -> None:
    for _, entry in entries.items():
        if not isinstance(entry, dict):
            continue
        sections = entry.get("sezioni")
        if not isinstance(sections, dict):
            continue
        raw_update = sections.get("AGGIORNAMENTI_UE")
        if not isinstance(raw_update, str) or not raw_update.strip():
            continue

        counters["entries_with_updates"] += 1
        clean = cleanup_update_text(raw_update)
        blocks = split_category_blocks(clean)
        if not blocks:
            # Non buttiamo informazione: spostiamo il blocco grezzo in VARIE inline.
            fallback_target = "VARIE"
            existing = strip_existing_inline_block(str(sections.get(fallback_target) or ""))
            fallback = f"{INLINE_MARKER}\nAggiornamento UE integrato:\n• {clean}"
            sections[fallback_target] = f"{existing}\n\n{fallback}".strip() if existing else fallback
            del sections["AGGIORNAMENTI_UE"]
            counters["fallback_blocks"] += 1
            counters["sections_touched"] += 1
            continue

        per_section: Dict[str, List[Tuple[str, str]]] = defaultdict(list)
        kept_any_category = False
        for cat, _source, bullets in blocks:
            keep, score = keep_category(entry, cat)
            if not keep:
                counters["categories_discarded"] += 1
                counters[f"cat_discarded_{cat}"] += 1
                counters["bullets_discarded"] += len(bullets)
                continue
            kept_any_category = True
            counters["categories_kept"] += 1
            for bullet in bullets:
                target = choose_target_section(cat, bullet, sections)
                per_section[target].append((cat, bullet))
                counters[f"cat_{cat}"] += 1

        if not kept_any_category:
            # Nessuna categoria abbastanza pertinente: rimuoviamo la sezione dedicata rumorosa.
            del sections["AGGIORNAMENTI_UE"]
            counters["entries_dropped_for_relevance"] += 1
            continue

        touched_here = 0
        for section_name, items in per_section.items():
            items = dedupe_keep_order([f"[{cat}] {bullet}" for cat, bullet in items])
            rebuilt = []
            for item in items:
                if item.startswith("[") and "] " in item:
                    cat, bullet = item.split("] ", 1)
                    rebuilt.append((cat.strip("[]"), bullet))
                else:
                    rebuilt.append(("GENERICA", item))

            block = build_inline_block(rebuilt)
            current = strip_existing_inline_block(str(sections.get(section_name) or ""))
            if current:
                sections[section_name] = f"{current}\n\n{block}".strip()
            else:
                sections[section_name] = block
            touched_here += 1

        del sections["AGGIORNAMENTI_UE"]
        counters["entries_integrated"] += 1
        counters["sections_touched"] += touched_here


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Integra AGGIORNAMENTI_UE nelle sezioni cliniche e rimuove la sezione separata."
    )
    parser.add_argument("--input", default="dati_ottimizzati_v4_2.json")
    parser.add_argument("--output", default="dati_ottimizzati_v5.json")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)

    db = load_json(in_path)
    counters: Counter = Counter()

    voci = db.get("voci")
    if isinstance(voci, dict):
        process_collection(voci, counters)
    appendici = db.get("appendici")
    if isinstance(appendici, dict):
        process_collection(appendici, counters)

    update_section_registry(db)

    metadata = db.get("metadata")
    if isinstance(metadata, dict):
        metadata["totale_voci"] = len(db.get("voci", {})) if isinstance(db.get("voci"), dict) else metadata.get("totale_voci")
        metadata["data_pulizia_v5"] = str(date.today())
        metadata["pulizia_v5"] = {
            "data": str(date.today()),
            "input_file": in_path.name,
            "output_file": out_path.name,
            "entries_with_updates": counters["entries_with_updates"],
            "entries_integrated": counters["entries_integrated"],
            "entries_dropped_for_relevance": counters["entries_dropped_for_relevance"],
            "sections_touched": counters["sections_touched"],
            "fallback_blocks": counters["fallback_blocks"],
            "categories_kept": counters["categories_kept"],
            "categories_discarded": counters["categories_discarded"],
            "bullets_discarded": counters["bullets_discarded"],
            "removed_section": "AGGIORNAMENTI_UE",
            "inline_marker": INLINE_MARKER,
        }
        db["metadata"] = metadata

    save_json(out_path, db)

    print(f"[OK] Input: {in_path}")
    print(f"[OK] Output: {out_path}")
    print(f"[INFO] Voci con AGGIORNAMENTI_UE: {counters['entries_with_updates']}")
    print(f"[INFO] Voci integrate: {counters['entries_integrated']}")
    print(f"[INFO] Voci scartate per pertinenza: {counters['entries_dropped_for_relevance']}")
    print(f"[INFO] Sezioni toccate: {counters['sections_touched']}")
    print(f"[INFO] Fallback in VARIE: {counters['fallback_blocks']}")
    print(f"[INFO] Categorie tenute/scartate: {counters['categories_kept']}/{counters['categories_discarded']}")
    print(f"[INFO] Bullet scartati per pertinenza: {counters['bullets_discarded']}")
    cat_items = [
        (k.replace("cat_", ""), v)
        for k, v in counters.items()
        if k.startswith("cat_") and not k.startswith("cat_discarded_")
    ]
    discarded_items = [
        (k.replace("cat_discarded_", ""), v) for k, v in counters.items() if k.startswith("cat_discarded_")
    ]
    if cat_items:
        cat_items.sort(key=lambda x: x[1], reverse=True)
        print("[INFO] Distribuzione bullet per categoria:")
        for cat, n in cat_items:
            print(f"  - {cat}: {n}")
    if discarded_items:
        discarded_items.sort(key=lambda x: x[1], reverse=True)
        print("[INFO] Categorie scartate (conteggio categorie):")
        for cat, n in discarded_items:
            print(f"  - {cat}: {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
