#!/usr/bin/env python3
"""
Rimappa/corregge i titoli delle voci (nome_originale / nome) usando il testo
originale delle pagine PDF estratte (file Blackwells-...7th-Edition.json).

Motivazione:
- Il DB tradotto contiene solo pagine pari del PDF (numero_pagina = pageNumber).
- Molte pagine pari sono "continua" e non riportano il titolo, oppure avevano
  prefissi tipo "online"/"available online" o titoli troncati.

Strategia:
1) Per ogni voce, usa `numero_pagina` per recuperare il testo pagina dal PDF.
2) Estrae il titolo dalla pagina corrente se presente; altrimenti scorre
   all’indietro (fino a N pagine) cercando il titolo precedente con la stessa
   lettera (A, B, C...).
3) Se la voce è una continuazione, aggiunge il suffisso "(continued)" e in IT
   "(continua)".
4) Traduce solo i titoli mancanti tramite deep-translator (GoogleTranslator),
   riusando una “memoria” dai titoli già tradotti nel DB.

Output:
- Nuovo DB JSON (default: veterinary_database_tradotto_aggiornato_pulito_rimappato.json)
- Report Markdown (default: REPORT_RIMAPPATURA_TITOLI.md)
- Log cambiamenti in JSON (default: rimappatura_titoli_changes.json)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


TITLE_HEADINGS = [
    "BASICS",
    "BASIC",  # alcuni estratti OCR usano "BASIC OVERVIEW"
    "OVERVIEW",
    "DEFINITION",
    "PATHOPHYSIOLOGY",
    "DIAGNOSIS",
    "TREATMENT",
    "TYPE OF PROCEDURE",
    "TEST EXPLANATION",
    "GLOSSARY",
]

_TITLE_RE = re.compile(
    r"\b(?P<letter>[A-Z])\s{1,4}(?P<title>.+?)\s{2,}(?:"
    + "|".join(re.escape(h) for h in TITLE_HEADINGS)
    + r")\b"
)

_TITLE_AFTER_CONSULT_RE = re.compile(
    r"Veterinary Consult\s+(?P<letter>[A-Z])\s+(?P<title>.+?)\s+(?:"
    + "|".join(re.escape(h) for h in TITLE_HEADINGS)
    + r")\b"
)

_TITLE_AFTER_EDITION_RE = re.compile(
    r"Edition\s+\d+\s+(?P<letter>[A-Z])\s+(?P<title>.+?)\s+(?:"
    + "|".join(re.escape(h) for h in TITLE_HEADINGS)
    + r")\b"
)

_LETTER_HINTS = [
    re.compile(r"Consult\s+(?P<letter>[A-Z])\b"),
    re.compile(r"Edition\s+\d+\s+(?P<letter>[A-Z])\b"),
    re.compile(r"\b\d+\s+(?P<letter>[A-Z])\b"),
]

_PRINTED_PAGE_RE = re.compile(r"^\s*(?:[A-Z]\s+)?(?P<num>\d{1,4})\b")
_PRINTED_PAGE_FALLBACK_RE = re.compile(r"Edition\s+(?P<num>\d{1,4})\b")

# Estrazione voci dall'indice/ToC (front-matter): "Title     120"
_TOC_ENTRY_RE = re.compile(r"(?P<title>[A-Z0-9][^\d\n\r]{2,160}?)\s{2,}(?P<page>\d{1,4})\b")

_WS_RE = re.compile(r"\s+")

_BLACKWELL_PHRASE_RE = re.compile(r"Blackwell[’']s\s+Five[- ]Minute\s+Veterinary\s+Consult", re.IGNORECASE)
_ITALIAN_BLACKWELL_PHRASE_RE = re.compile(
    r"Consultazione\s+veterinaria\s+di\s+cinque\s+minuti\s+di\s+Blackwell",
    re.IGNORECASE,
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def norm_spaces(s: str) -> str:
    return _WS_RE.sub(" ", (s or "")).strip()


def clamp_one_line(s: str, max_len: int = 120) -> str:
    s = norm_spaces(s)
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def strip_markers_en(s: str) -> str:
    s = (s or "").strip()
    s = re.sub(r"^(available\s+online|online)\s+", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s*\(continued\)\s*$", "", s, flags=re.IGNORECASE)
    return s.strip()


def strip_markers_it(s: str) -> str:
    s = (s or "").strip()
    s = re.sub(r"^(available\s+online|online)\s+", "", s, flags=re.IGNORECASE)
    s = re.sub(r"^(disponibile\s+online)\s+", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s*\(continua\)\s*$", "", s, flags=re.IGNORECASE)
    return s.strip()


def clean_base_title_en(s: str, *, page_letter: Optional[str] = None) -> str:
    t = norm_spaces(strip_markers_en(s))

    # Rimuovi numero pagina solo se è un header del libro (es: "1262 Blackwell's ...")
    t = re.sub(r"^\d{1,4}\s+(?=Blackwell)", "", t, flags=re.IGNORECASE)

    # Se contiene la frase Blackwell, prova a ritagliare dopo "Veterinary Consult <LETTER>"
    m = re.search(r"Veterinary\s+Consult\s+[A-Z]\s+(?P<title>.+)$", t, flags=re.IGNORECASE)
    if m:
        t = norm_spaces(m.group("title"))

    # Rimuovi la frase editoriale residua
    t = _BLACKWELL_PHRASE_RE.sub("", t).strip()

    # Rimuovi lettera-indice in testa (quando è separata)
    if page_letter:
        t = re.sub(rf"^{re.escape(page_letter)}\s+", "", t).strip()
    t = re.sub(r"^[A-Z]\s+", "", t).strip()

    return norm_spaces(t.strip(" -—–\t"))


def clean_base_title_it(s: str) -> str:
    t = norm_spaces(strip_markers_it(s))
    t = re.sub(r"^\d{1,4}\s+(?=Consultazione\b|Blackwell)", "", t, flags=re.IGNORECASE)

    # Taglia dopo la frase “Consultazione … Blackwell <LETTER>”
    m = re.search(r"Blackwell\s+[A-Z]\s+(?P<title>.+)$", t, flags=re.IGNORECASE)
    if _ITALIAN_BLACKWELL_PHRASE_RE.search(t) and m:
        t = norm_spaces(m.group("title"))

    t = _ITALIAN_BLACKWELL_PHRASE_RE.sub("", t).strip()
    t = _BLACKWELL_PHRASE_RE.sub("", t).strip()
    t = re.sub(r"^[A-Z]\s+", "", t).strip()

    return norm_spaces(t.strip(" -—–\t"))


def is_plausible_title_en(title: str) -> bool:
    t = norm_spaces(title)
    if not t:
        return False
    if len(t) < 3 or len(t) > 160:
        return False
    low = t.lower()
    if "five-minute veterinary consult" in low or "blackwell" in low:
        return False
    # Evita che una sezione venga scambiata per titolo (capita su pagine "continua" o OCR rumoroso)
    section_heads = [
        "basics",
        "basic",
        "overview",
        "definition",
        "pathophysiology",
        "systems affected",
        "incidence/prevalence",
        "signalment",
        "signs",
        "causes",
        "risk factors",
        "genetics",
        "diagnosis",
        "differential diagnosis",
        "treatment",
        "appropriate health care",
        "nursing care",
        "activity",
        "diet",
        "client education",
        "surgical considerations",
        "medications",
        "drug(s) of choice",
        "contraindications",
        "precautions",
        "possible interactions",
        "alternative drug(s)",
        "follow-up",
        "patient monitoring",
        "prevention/avoidance",
        "prognosis",
        "miscellaneous",
        "see also",
        "abbreviations",
        "type of procedure",
        "test explanation",
        "glossary",
    ]
    if any(low == h or low.startswith(h + " ") for h in section_heads):
        return False
    if "•" in t:
        return False
    if not re.search(r"[A-Za-z]", t):
        return False
    if re.fullmatch(r"[A-Z]", t):
        return False
    return True


def extract_page_letter(text: str) -> Optional[str]:
    t = text or ""
    for rx in _LETTER_HINTS:
        m = rx.search(t)
        if m:
            return m.group("letter")
    return None


def extract_printed_page_num(text: str) -> Optional[int]:
    if not text:
        return None
    m = _PRINTED_PAGE_RE.match(text)
    if m:
        try:
            return int(m.group("num"))
        except Exception:
            return None
    m = _PRINTED_PAGE_FALLBACK_RE.search(text)
    if m:
        try:
            return int(m.group("num"))
        except Exception:
            return None
    return None


def looks_like_entry_start(text: str) -> bool:
    head = (text or "")[:420].upper()
    if "BASICS" in head or "BASIC " in head:
        return True
    # alcuni tipi potrebbero iniziare da OVERVIEW/DEFINITION senza "BASICS" catturato
    if "OVERVIEW" in head and "DEFINITION" in head:
        return True
    return False


@dataclass(frozen=True)
class TitleHit:
    title_en: str
    letter: str
    page_num: int


def extract_title_from_text(text: str, page_num: int) -> Optional[TitleHit]:
    if not text:
        return None

    # Preferisci pattern “dopo Consult” (evita lettere isolate in margine)
    patterns = (_TITLE_AFTER_CONSULT_RE, _TITLE_AFTER_EDITION_RE, _TITLE_RE)
    page_letter = extract_page_letter(text)

    for rx in patterns:
        m = rx.search(text)
        if not m:
            continue
        raw_title = norm_spaces(m.group("title"))
        letter = m.group("letter")
        cleaned = clean_base_title_en(raw_title, page_letter=page_letter or letter)
        if not is_plausible_title_en(cleaned):
            continue
        return TitleHit(title_en=cleaned, letter=(page_letter or letter), page_num=page_num)

    return None


def build_toc_page_index(pages: Dict[int, str], *, max_pdf_page: int = 83) -> Dict[int, str]:
    """
    Crea mappa {pagina_stampata -> titolo_en} leggendo le pagine del front-matter
    dove spesso compare un indice/contents con formato "Titolo     120".
    """
    banned = {
        "client education handouts",
        "topic",
        "contents",
        "appendix",
        "table",
        "figure",
        "conversion table",
    }

    best: Dict[int, Tuple[int, str]] = {}

    def score(title: str) -> int:
        t = title.strip()
        low = t.lower()
        if any(b in low for b in banned):
            return -10_000
        words = t.split()
        if len(words) < 1:
            return -10_000
        if len(words) > 16:
            return -500
        s = 0
        # preferisce titoli più "puliti" e non troppo lunghi
        s += 300 - min(300, len(t))
        # bonus per punteggiatura tipica dei titoli
        s += 25 if "—" in t or "–" in t or "-" in t else 0
        s += 15 if "," in t else 0
        s += 10 if "(" in t and ")" in t else 0
        s += 8 if "/" in t else 0
        # penalizza titoli che iniziano con singola lettera (spesso rumore)
        if len(words) == 1 and len(words[0]) == 1:
            s -= 200
        return s

    for pn, text in pages.items():
        if int(pn) <= 0 or int(pn) > int(max_pdf_page):
            continue
        if not text:
            continue
        for m in _TOC_ENTRY_RE.finditer(text):
            title = norm_spaces(m.group("title"))
            try:
                printed_page = int(m.group("page"))
            except Exception:
                continue
            if printed_page <= 0 or printed_page > 2500:
                continue
            if len(title) < 3 or len(title) > 160:
                continue
            sc = score(title)
            if sc <= -9_000:
                continue
            cur = best.get(printed_page)
            if not cur or sc > cur[0]:
                best[printed_page] = (sc, title)

    return {k: v for k, (sc, v) in sorted(best.items(), key=lambda x: x[0])}


def find_title_for_page(
    *,
    page_num: int,
    pages: Dict[int, str],
    toc_by_printed_page: Dict[int, str],
    max_back: int = 6,
) -> Tuple[TitleHit, int]:
    """
    Trova il titolo “base” per una pagina del DB (di solito pari), cercando:
    - prima sulla pagina stessa
    - poi su pagine precedenti (p-1, p-2, ...)
    mantenendo (se possibile) la stessa lettera (A, B, C...).
    Ritorna (TitleHit, back_steps).
    """
    current_text = pages.get(int(page_num)) or ""
    current_letter = extract_page_letter(current_text)

    for back in range(0, max_back + 1):
        cand_page = int(page_num) - back
        if cand_page <= 0:
            break
        cand_text = pages.get(cand_page) or ""
        hit = extract_title_from_text(cand_text, cand_page)
        if not hit:
            printed = extract_printed_page_num(cand_text)
            if printed and looks_like_entry_start(cand_text):
                toc_title = toc_by_printed_page.get(int(printed))
                if toc_title:
                    letter = current_letter or extract_page_letter(cand_text) or toc_title[:1].upper() or "?"
                    return TitleHit(title_en=toc_title, letter=letter, page_num=cand_page), back
            continue
        if current_letter and hit.letter != current_letter:
            continue
        return hit, back

    raise KeyError(f"Titolo non trovato per pageNumber={page_num} (max_back={max_back}).")


def build_translation_memory(entries: List[Dict[str, Any]]) -> Dict[str, str]:
    mem: Dict[str, str] = {}
    for e in entries:
        en = clean_base_title_en(str(e.get("nome_originale") or ""))
        it = clean_base_title_it(str(e.get("nome") or ""))
        if not en or not it:
            continue
        mem.setdefault(en, it)
    return mem


def translate_missing_titles(
    titles: List[str],
    *,
    mem: Dict[str, str],
    batch_size: int = 15,
    delay_s: float = 0.25,
) -> Dict[str, str]:
    missing = [t for t in titles if t and t not in mem]
    if not missing:
        return {}

    try:
        from deep_translator import GoogleTranslator  # type: ignore

        translator = GoogleTranslator(source="en", target="it")
    except Exception as e:  # pragma: no cover
        print(f"WARNING: deep-translator non disponibile ({e}). Mantengo titoli EN dove manca IT.")
        return {}

    out: Dict[str, str] = {}
    for i in range(0, len(missing), batch_size):
        batch = missing[i : i + batch_size]
        try:
            translated = translator.translate_batch(batch)
        except Exception:
            translated = []
            for t in batch:
                try:
                    translated.append(translator.translate(t))
                except Exception:
                    translated.append(t)
        for src, dst in zip(batch, translated):
            if not dst:
                continue
            out[src] = str(dst).strip()
        if delay_s > 0 and i + batch_size < len(missing):
            time.sleep(delay_s)

    return out


def render_report(
    *,
    input_path: Path,
    output_path: Path,
    pdf_path: Path,
    total: int,
    changed: int,
    unchanged: int,
    by_back: Dict[int, int],
    translated_new: int,
    changes: List[Dict[str, Any]],
    max_rows: int = 450,
) -> str:
    lines: List[str] = []
    lines.append("# Report rimappatura titoli (DB ↔ PDF)\n")
    lines.append(f"- Data: {utc_now_iso()}")
    lines.append(f"- Input DB: `{input_path}`")
    lines.append(f"- PDF pages JSON: `{pdf_path}`")
    lines.append(f"- Output DB: `{output_path}`\n")

    lines.append("## Sintesi\n")
    lines.append(f"- Totale voci: **{total}**")
    lines.append(f"- Voci modificate: **{changed}**")
    lines.append(f"- Voci invariate: **{unchanged}**")
    lines.append(f"- Titoli tradotti via GoogleTranslator (nuovi): **{translated_new}**\n")

    lines.append("### Backtracking (dove ho trovato il titolo)\n")
    lines.append("| back | # voci |\n|---:|---:|")
    for back, cnt in sorted(by_back.items(), key=lambda x: x[0]):
        lines.append(f"| {back} | {cnt} |")
    lines.append("")

    lines.append("## Dettaglio cambiamenti (prima parte)\n")
    lines.append(
        "| # | idx | Pag. | back | Titolo EN (prima → dopo) | Titolo IT (prima → dopo) |\n|---:|---:|---:|---:|---|---|"
    )

    shown = changes[:max_rows]
    for n, ch in enumerate(shown, 1):
        en_pair = f"{clamp_one_line(ch['old_en'], 44)} → {clamp_one_line(ch['new_en'], 44)}"
        it_pair = f"{clamp_one_line(ch['old_it'], 44)} → {clamp_one_line(ch['new_it'], 44)}"
        lines.append(f"| {n} | {ch['idx']} | {ch['pagina']} | {ch['back']} | {en_pair} | {it_pair} |")

    if len(changes) > len(shown):
        lines.append("")
        lines.append(f"Mostrate {len(shown)} righe su {len(changes)}. Vedi `rimappatura_titoli_changes.json` per tutto.")

    lines.append("")
    lines.append("## Note\n")
    lines.append("- I titoli sono estratti dal testo della pagina PDF (pageNumber) e, se assenti, da pagine precedenti.")
    lines.append("- Per pagine che rappresentano una continuazione, aggiungo '(continued)' / '(continua)'.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Rimappa i titoli delle voci usando il PDF (pages JSON).")
    ap.add_argument(
        "-i",
        "--input",
        default="veterinary_database_tradotto_aggiornato_pulito.json",
        help="DB di input (default: veterinary_database_tradotto_aggiornato_pulito.json)",
    )
    ap.add_argument(
        "--pdf-pages",
        default="Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json",
        help="JSON con pagine PDF estratte (default: Blackwells-...7th-Edition.json)",
    )
    ap.add_argument(
        "-o",
        "--output",
        default="veterinary_database_tradotto_aggiornato_pulito_rimappato.json",
        help="DB di output (default: veterinary_database_tradotto_aggiornato_pulito_rimappato.json)",
    )
    ap.add_argument(
        "--report",
        default="REPORT_RIMAPPATURA_TITOLI.md",
        help="Report Markdown (default: REPORT_RIMAPPATURA_TITOLI.md)",
    )
    ap.add_argument(
        "--changes-json",
        default="rimappatura_titoli_changes.json",
        help="Log cambiamenti JSON (default: rimappatura_titoli_changes.json)",
    )
    ap.add_argument("--max-back", type=int, default=6, help="Quante pagine indietro cercare il titolo (default: 6)")
    ap.add_argument(
        "--no-translate",
        action="store_true",
        help="Non traduce i titoli mancanti: usa l'IT esistente o fallback EN.",
    )
    ap.add_argument(
        "--delay",
        type=float,
        default=0.25,
        help="Delay tra batch di traduzione (secondi, default: 0.25)",
    )
    ap.add_argument(
        "--batch-size",
        type=int,
        default=15,
        help="Batch size per traduzione (default: 15)",
    )
    args = ap.parse_args()

    input_path = Path(args.input)
    pdf_path = Path(args.pdf_pages)
    output_path = Path(args.output)
    report_path = Path(args.report)
    changes_json_path = Path(args.changes_json)

    db = safe_load_json(input_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'voci' (lista).")

    book = safe_load_json(pdf_path)
    if not isinstance(book, dict) or not isinstance(book.get("pages"), list):
        raise SystemExit("Formato PDF pages inatteso: mi aspetto un oggetto con chiave 'pages' (lista).")

    pages: Dict[int, str] = {}
    for pg in book.get("pages") or []:
        try:
            pn = int(pg.get("pageNumber") or 0)
        except Exception:
            continue
        pages[pn] = str(pg.get("text") or "")

    toc_by_printed_page = build_toc_page_index(pages, max_pdf_page=83)

    entries: List[Dict[str, Any]] = list(db.get("voci") or [])
    mem = build_translation_memory(entries)

    # Precompute base titles per entry (EN) and back steps; also gather uniques for translation.
    base_titles: List[str] = []
    back_steps: List[int] = []
    for e in entries:
        p = int(e.get("numero_pagina") or 0)
        try:
            hit, back = find_title_for_page(
                page_num=p,
                pages=pages,
                toc_by_printed_page=toc_by_printed_page,
                max_back=int(args.max_back),
            )
        except KeyError:
            current_text = pages.get(int(p), "")
            fallback_title = clean_base_title_en(str(e.get("nome_originale") or e.get("nome") or "")).strip()
            if not fallback_title and current_text:
                fallback_title = clean_base_title_en(current_text[:220]).strip()
            if not fallback_title:
                fallback_title = f"Pagina {p}"
            fallback_letter = extract_page_letter(current_text) or (fallback_title[:1].upper() if fallback_title else "?")
            hit = TitleHit(title_en=fallback_title, letter=fallback_letter, page_num=int(p))
            back = 0
        base_titles.append(hit.title_en)
        back_steps.append(int(back))

    unique_base = sorted({t for t in base_titles if t})
    translated_new = 0
    if not bool(args.no_translate):
        translated = translate_missing_titles(
            unique_base, mem=mem, batch_size=int(args.batch_size), delay_s=float(args.delay)
        )
        for k, v in translated.items():
            if k not in mem:
                mem[k] = v
                translated_new += 1

    changes: List[Dict[str, Any]] = []
    by_back: Dict[int, int] = {}
    changed = 0

    for idx, e in enumerate(entries):
        p = int(e.get("numero_pagina") or 0)
        base_en = base_titles[idx]
        back = int(back_steps[idx])
        by_back[back] = by_back.get(back, 0) + 1

        is_continued = back > 0
        new_en = base_en + (" (continued)" if is_continued else "")

        # IT: riusa traduzione già presente se coerente; altrimenti mem o fallback
        cur_en = str(e.get("nome_originale") or "")
        cur_it = str(e.get("nome") or "")
        cur_base_en = clean_base_title_en(cur_en)
        cur_base_it = clean_base_title_it(cur_it)

        if cur_base_en == base_en and cur_base_it:
            it_base = cur_base_it
        else:
            it_base = mem.get(base_en) or cur_base_it or base_en

        new_it = it_base + (" (continua)" if is_continued else "")

        if cur_en != new_en or cur_it != new_it:
            changed += 1
            changes.append(
                {
                    "idx": idx,
                    "pagina": p,
                    "back": back,
                    "old_en": cur_en,
                    "new_en": new_en,
                    "old_it": cur_it,
                    "new_it": new_it,
                }
            )
            e["nome_originale"] = new_en
            e["nome"] = new_it

    out = dict(db)
    out["voci"] = entries

    meta = dict(out.get("metadata") or {})
    version = str(meta.get("versione") or "").strip()
    meta["versione"] = (version + "-rimappato").strip("-") if version else "rimappato"
    meta["totale_voci"] = len(entries)
    meta["data_rimappatura_titoli"] = utc_now_iso()
    meta["rimappatura_titoli_note"] = {
        "pdf_pages": str(pdf_path),
        "toc_index_entries": int(len(toc_by_printed_page)),
        "max_back": int(args.max_back),
        "continued_suffix": True,
        "translate": not bool(args.no_translate),
        "translate_batch_size": int(args.batch_size),
        "translate_delay_s": float(args.delay),
        "entries_changed": int(changed),
        "entries_by_back": dict(sorted(by_back.items(), key=lambda x: x[0])),
    }
    out["metadata"] = meta

    safe_write_json(output_path, out)
    safe_write_json(changes_json_path, {"data": utc_now_iso(), "input": str(input_path), "output": str(output_path), "changes": changes})

    report_path.write_text(
        render_report(
            input_path=input_path,
            output_path=output_path,
            pdf_path=pdf_path,
            total=len(entries),
            changed=changed,
            unchanged=len(entries) - changed,
            by_back=by_back,
            translated_new=translated_new,
            changes=changes,
        ),
        encoding="utf-8",
    )

    print(
        f"OK: changed={changed}/{len(entries)} | out={output_path.name} | report={report_path.name} | changes={changes_json_path.name}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
