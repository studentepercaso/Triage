#!/usr/bin/env python3
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def normalize_text(s: str) -> str:
    return (s or "").lower()


def join_pages(pages: List[int]) -> str:
    if not pages:
        return "—"
    return ", ".join(str(p) for p in pages)


UNTRUSTED_HINT_RE = re.compile(r"(vet-ebooks|downloaded from vet-eBooks\.com)", re.IGNORECASE)


@dataclass
class SourceIndex:
    source_id: str
    title: str
    category: str
    files: List[str]
    pages_by_number: Dict[int, str]
    trusted: bool


def build_source_indexes(db: Dict[str, Any]) -> Dict[str, SourceIndex]:
    catalog = db.get("fonti_catalogo") or []
    out: Dict[str, SourceIndex] = {}
    for item in catalog:
        sid = str(item.get("id") or "")
        if not sid:
            continue
        files = [str(x) for x in (item.get("files") or []) if x]
        title = str(item.get("titolo") or sid)
        category = str(item.get("categoria") or "generico")

        pages_by_number: Dict[int, str] = {}
        trusted = True

        first_meta: Dict[str, Any] = {}
        for i, fn in enumerate(files):
            p = Path(fn)
            if not p.exists() or p.is_dir():
                continue
            d = safe_load_json(p)
            if isinstance(d, dict) and i == 0:
                first_meta = dict(d.get("metadata") or {})
            for page in d.get("pages", []) or []:
                n = page.get("pageNumber")
                if not isinstance(n, int):
                    continue
                txt = str(page.get("text") or "")
                if txt:
                    pages_by_number[n] = txt

        # trust heuristics
        meta_blob = " ".join(str(v) for v in first_meta.values() if v is not None)
        if UNTRUSTED_HINT_RE.search(title) or UNTRUSTED_HINT_RE.search(meta_blob):
            trusted = False

        out[sid] = SourceIndex(
            source_id=sid,
            title=title,
            category=category,
            files=files,
            pages_by_number=pages_by_number,
            trusted=trusted,
        )
    return out


def any_match(texts: Iterable[str], pattern: re.Pattern) -> bool:
    for t in texts:
        if pattern.search(t):
            return True
    return False


def extract_signals(category: str, page_texts: List[str]) -> List[str]:
    tnorm = [normalize_text(t) for t in page_texts if t]
    if not tnorm:
        return []

    signals: List[str] = []

    if category == "vaccinazioni":
        if any_match(tnorm, re.compile(r"\bnon[- ]?core\b")):
            signals.append("non_core")
        if any_match(tnorm, re.compile(r"\bcore\b.*\bvaccin")) or any_match(tnorm, re.compile(r"\bvaccin\w*\b.*\bcore\b")):
            signals.append("core")
        if any_match(tnorm, re.compile(r"\brichiam\w+")) or any_match(tnorm, re.compile(r"\brivaccin\w+")):
            signals.append("richiami")
        if any_match(tnorm, re.compile(r"richiam\w+\s+piu\s+frequent")):
            signals.append("richiami_frequenti")
        if any_match(tnorm, re.compile(r"\bmda\b")) or any_match(tnorm, re.compile(r"anticorp\w+.*mater")):
            signals.append("mda")
        if any_match(tnorm, re.compile(r"\b16\s+settiman")):
            signals.append("16_settimane")
        if any_match(tnorm, re.compile(r"\b3\s+ann")) or any_match(tnorm, re.compile(r"every\s+3\s+year")):
            signals.append("3_anni")
        if any_match(tnorm, re.compile(r"sierolog")):
            signals.append("sierologia")
        if any_match(tnorm, re.compile(r"\brifug\w+")):
            signals.append("rifugio")
        if any_match(tnorm, re.compile(r"sierogrupp")) or any_match(tnorm, re.compile(r"multicomponent")):
            signals.append("multicomponente")

    elif category == "odontoiatria":
        if any_match(tnorm, re.compile(r"radiograf")):
            signals.append("radiografie")
        if any_match(tnorm, re.compile(r"parodont")) or any_match(tnorm, re.compile(r"sondagg")) or any_match(tnorm, re.compile(r"chart")):
            signals.append("parodonto_charting")
        if any_match(tnorm, re.compile(r"riassorb")) or any_match(tnorm, re.compile(r"odontoclast")):
            signals.append("riassorbimento")
        if any_match(tnorm, re.compile(r"igiene\s+orale")) or any_match(tnorm, re.compile(r"spazzol")):
            signals.append("igiene")
        if any_match(tnorm, re.compile(r"anest")) or any_match(tnorm, re.compile(r"analges")):
            signals.append("anestesia_analgesia")

    elif category == "nutrizione":
        if any_match(tnorm, re.compile(r"\bbcs\b")):
            signals.append("bcs")
        if any_match(tnorm, re.compile(r"\bmcs\b")):
            signals.append("mcs")
        if any_match(tnorm, re.compile(r"obes")) or any_match(tnorm, re.compile(r"sovrappes")):
            signals.append("obesita")
        if any_match(tnorm, re.compile(r"anamnes")) and any_match(tnorm, re.compile(r"diet")):
            signals.append("anamnesi_dietetica")
        if any_match(tnorm, re.compile(r"monitor")) or any_match(tnorm, re.compile(r"follow[- ]?up")):
            signals.append("monitoraggio")

    elif category == "endoscopia/biopsia":
        if any_match(tnorm, re.compile(r"biops")):
            signals.append("biopsie")
        if any_match(tnorm, re.compile(r"istopat")) or any_match(tnorm, re.compile(r"histopat")):
            signals.append("istopatologia")
        if any_match(tnorm, re.compile(r"\bduoden")) or any_match(tnorm, re.compile(r"\bileo")) or any_match(tnorm, re.compile(r"\bcolon")):
            signals.append("sedi")
        if any_match(tnorm, re.compile(r"\bnumero\b.*biops")) or any_match(tnorm, re.compile(r"\d+.*biops")):
            signals.append("numero_biopsie")
        if any_match(tnorm, re.compile(r"standard")) or any_match(tnorm, re.compile(r"guideline")):
            signals.append("standardizzazione")

    return signals


def signals_to_bullets(category: str, signals: List[str]) -> List[str]:
    s = set(signals)
    bullets: List[str] = []

    if category == "vaccinazioni":
        if "core" in s and "non_core" not in s:
            bullets.append("Vaccinazione: riferimento a vaccini *core* nelle linee guida (valutare schema e contesto clinico).")
        if "non_core" in s:
            bullets.append("Vaccinazione: antigeno/vaccino trattato come *non-core* (decisione basata su rischio locale e valutazione rischio/beneficio).")
        if "richiami_frequenti" in s:
            bullets.append("Richiami: alcuni vaccini non-core (es. antigeni batterici) possono richiedere richiami più frequenti per mantenere protezione affidabile.")
        elif "richiami" in s:
            bullets.append("Richiami: presenti indicazioni su rivaccinazione/booster (verifica intervalli nel documento).")
        if "mda" in s:
            bullets.append("Cuccioli/gattini: considerare interferenza degli anticorpi materni (MDA) nel timing della serie primaria.")
        if "16_settimane" in s:
            bullets.append("Timing: nelle linee guida WSAVA è discussa l’estensione della serie primaria fino ad almeno 16 settimane in alcuni contesti.")
        if "3_anni" in s:
            bullets.append("Intervalli: per alcuni vaccini core sono citati richiami a intervalli pluriennali (es. ogni 3 anni).")
        if "sierologia" in s:
            bullets.append("Sierologia: menzionato l’uso di test anticorpali per supportare decisioni vaccinali (soprattutto per antigeni core).")
        if "rifugio" in s:
            bullets.append("Rifugi: presenti raccomandazioni specifiche per protocolli vaccinali in contesti di shelter/rifugio.")
        if "multicomponente" in s:
            bullets.append("Leptospira/varianti: discusse formulazioni multicomponente (più sierogruppi/ceppi) e criteri di scelta del prodotto.")

    elif category == "odontoiatria":
        if "parodonto_charting" in s:
            bullets.append("Valutazione: consigliata valutazione parodontale strutturata (sondaggio/registrazione).")
        if "radiografie" in s:
            bullets.append("Diagnostica: radiografie dentali/intraorali citate come supporto importante per una diagnosi completa.")
        if "riassorbimento" in s:
            bullets.append("Lesioni: menzionate lesioni da riassorbimento/odontoclastiche e approcci di gestione.")
        if "igiene" in s:
            bullets.append("Prevenzione: sottolineata l’importanza dell’igiene orale domiciliare e dei controlli periodici.")
        if "anestesia_analgesia" in s:
            bullets.append("Procedure: presenti riferimenti a anestesia/analgesia come parte della gestione odontostomatologica.")

    elif category == "nutrizione":
        if "bcs" in s:
            bullets.append("Valutazione: utilizzo del Body Condition Score (BCS) per inquadrare lo stato corporeo.")
        if "mcs" in s:
            bullets.append("Valutazione: utilizzo del Muscle Condition Score (MCS) per stimare la massa muscolare.")
        if "anamnesi_dietetica" in s:
            bullets.append("Anamnesi: indicazioni su anamnesi dietetica e valutazione dell’apporto nutrizionale.")
        if "obesita" in s:
            bullets.append("Obesità/sovrappeso: presenti indicazioni su obiettivi, piano nutrizionale e follow-up.")
        if "monitoraggio" in s:
            bullets.append("Follow-up: enfatizzati monitoraggio e rivalutazione periodica (peso/condizione/aderenza).")

    elif category == "endoscopia/biopsia":
        if "biopsie" in s:
            bullets.append("Biopsie: discusse indicazioni e limiti delle biopsie endoscopiche nella valutazione dell’infiammazione GI.")
        if "numero_biopsie" in s:
            bullets.append("Campionamento: presenti riferimenti a numero/adeguatezza dei campioni bioptici.")
        if "sedi" in s:
            bullets.append("Sedi: citata l’importanza del campionamento da sedi specifiche (es. duodeno/ileo/colon) secondo sospetto clinico.")
        if "istopatologia" in s:
            bullets.append("Istopatologia: raccomandata standardizzazione/qualità del referto e correlazione clinico‑patologica.")
        if "standardizzazione" in s:
            bullets.append("Standard: menzionate linee guida per uniformare raccolta, valutazione e interpretazione dei campioni.")

    return bullets


def format_inline_ref_block(
    *,
    section_tag: str,
    src: SourceIndex,
    ref: Dict[str, Any],
) -> str:
    pages = [p for p in (ref.get("pagine") or []) if isinstance(p, int)]
    page_texts = [src.pages_by_number.get(p, "") for p in pages if p in src.pages_by_number]
    signals = extract_signals(src.category, page_texts)
    bullets = signals_to_bullets(src.category, signals)

    header = f"[{section_tag}] {src.title} (pagg. {join_pages(pages)})"
    lines: List[str] = [header]

    if bullets:
        for b in bullets[:4]:
            lines.append(f"- {b}")
    else:
        terms = ", ".join([str(t) for t in (ref.get("termini") or []) if t]) or "-"
        lines.append(f"- Termini di aggancio: {terms}.")

    return "\n".join(lines).strip()


def format_update_block(
    *,
    entry_name: str,
    refs: List[Dict[str, Any]],
    sources: Dict[str, SourceIndex],
    include_untrusted: bool,
) -> Tuple[str, List[str]]:
    lines: List[str] = []
    used_sources: List[str] = []

    lines.append("Sintesi automatica basata su fonti esterne collegate (verifica sempre il documento originale).")

    for r in sorted(refs, key=lambda x: x.get("score", 0), reverse=True):
        sid = str(r.get("fonte_id") or "")
        src = sources.get(sid)
        if not src:
            continue
        if not include_untrusted and not src.trusted:
            continue

        pages = [p for p in (r.get("pagine") or []) if isinstance(p, int)]
        page_texts = [src.pages_by_number.get(p, "") for p in pages if p in src.pages_by_number]
        signals = extract_signals(src.category, page_texts)
        bullets = signals_to_bullets(src.category, signals)

        header = f"- {src.category.upper()}: {src.title} (pagg. {join_pages(pages)})"
        if not src.trusted:
            header += " [NON VERIFICATA]"
        lines.append(header)

        if bullets:
            for b in bullets[:6]:
                lines.append(f"  - {b}")
        else:
            terms = ", ".join([str(t) for t in (r.get('termini') or []) if t]) or "—"
            lines.append(f"  - Termini di aggancio: {terms}.")

        used_sources.append(sid)

    return "\n".join(lines).strip(), used_sources


def ensure_section_order(db: Dict[str, Any], section_name: str):
    sez_disp = db.get("sezioni_disponibili")
    if not isinstance(sez_disp, dict):
        return
    it_list = sez_disp.get("italiano")
    if not isinstance(it_list, list):
        return
    if section_name in it_list:
        # move near the top (after NOZIONI_BASE if present)
        it_list = [s for s in it_list if s != section_name]
    insert_at = 0
    try:
        insert_at = it_list.index("NOZIONI_BASE") + 1
    except ValueError:
        insert_at = 0
    it_list.insert(insert_at, section_name)
    sez_disp["italiano"] = it_list
    db["sezioni_disponibili"] = sez_disp


def remove_section_from_order(db: Dict[str, Any], section_name: str):
    sez_disp = db.get("sezioni_disponibili")
    if not isinstance(sez_disp, dict):
        return
    it_list = sez_disp.get("italiano")
    if not isinstance(it_list, list):
        return
    sez_disp["italiano"] = [s for s in it_list if s != section_name]
    db["sezioni_disponibili"] = sez_disp


def append_to_texto_completo(existing: str, section_name: str, block: str) -> str:
    if not block:
        return existing
    marker = f"[{section_name}]"
    if marker in (existing or ""):
        return existing
    existing = existing or ""
    sep = "\n\n" if existing and not existing.endswith("\n") else "\n"
    return (existing + sep + marker + "\n" + block).strip() + "\n"


def remove_texto_completo_section(existing: str, section_name: str) -> str:
    marker = f"[{section_name}]"
    txt = existing or ""
    idx = txt.find(marker)
    if idx < 0:
        return txt
    kept = txt[:idx].rstrip()
    if not kept:
        return ""
    return kept + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Aggiorna il testo delle voci aggiungendo sintesi (originali) basate su fonti esterne collegate."
    )
    parser.add_argument("--input", default="veterinary_database_tradotto_con_fonti.json")
    parser.add_argument("--output", default="veterinary_database_tradotto_aggiornato.json")
    parser.add_argument("--section-name", default="AGGIORNAMENTI_UE", help="Nome sezione che conterrà le sintesi.")
    parser.add_argument(
        "--merge-into",
        action="store_true",
        help="Appende anche nelle sezioni esistenti (es. PREVENZIONE/DIETA/PROCEDURE_DIAGNOSTICHE) in base alla categoria.",
    )
    parser.add_argument(
        "--inline-only",
        action="store_true",
        help="Integra gli aggiornamenti solo nelle sezioni esistenti (senza creare la sezione dedicata).",
    )
    parser.add_argument(
        "--include-untrusted",
        action="store_true",
        help="Include anche fonti marcate come non verificate (es. metadati sospetti).",
    )
    parser.add_argument("--report", default="REPORT_TESTO_AGGIORNATO.md")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    report_path = Path(args.report)

    db = safe_load_json(in_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Input non supportato: atteso dict con campo 'voci'.")

    sources = build_source_indexes(db)

    section_name = args.section_name
    if args.inline_only:
        remove_section_from_order(db, section_name)
    else:
        ensure_section_order(db, section_name)

    category_targets = {
        "vaccinazioni": ["PREVENZIONE"],
        "nutrizione": ["DIETA"],
        "odontoiatria": ["PROCEDURE_DIAGNOSTICHE"],
        "endoscopia/biopsia": ["PROCEDURE_DIAGNOSTICHE"],
        "laboratorio/diagnostica": ["PROCEDURE_DIAGNOSTICHE"],
    }

    updated = 0
    skipped_untrusted = 0
    used_sources_counter: Counter = Counter()
    per_category_updates: Counter = Counter()
    section_updates = 0
    inline_mode = bool(args.inline_only)
    merge_mode = bool(args.merge_into or inline_mode)
    inline_tag = f"{section_name}_INLINE"

    for v in db.get("voci", []) or []:
        refs = v.get("fonti_esterne") or []
        if not refs:
            continue

        # filter trusted
        filtered = []
        for r in refs:
            sid = str(r.get("fonte_id") or "")
            src = sources.get(sid)
            if not src:
                continue
            if not args.include_untrusted and not src.trusted:
                skipped_untrusted += 1
                continue
            filtered.append(r)

        if not filtered:
            continue

        sez = v.get("sezioni") or {}
        if not isinstance(sez, dict):
            sez = {}
        if inline_mode and section_name in sez:
            del sez[section_name]

        block, used = format_update_block(
            entry_name=str(v.get("nome") or ""),
            refs=filtered,
            sources=sources,
            include_untrusted=args.include_untrusted,
        )
        if not block:
            continue

        if not inline_mode:
            sez[section_name] = block
            section_updates += 1
        v["sezioni"] = sez

        # optionally merge into key sections
        if merge_mode:
            for r in filtered:
                sid = str(r.get("fonte_id") or "")
                src = sources.get(sid)
                if not src:
                    continue
                targets = category_targets.get(src.category) or []
                if not targets:
                    continue
                if inline_mode:
                    mini = format_inline_ref_block(section_tag=inline_tag, src=src, ref=r)
                    marker = mini.splitlines()[0]
                else:
                    # append a short marker with pages only (avoid duplicating the whole block)
                    pages = [p for p in (r.get("pagine") or []) if isinstance(p, int)]
                    mini = f"[{section_name}] {src.title} (pagg. {join_pages(pages)})"
                    marker = mini
                for key in targets:
                    current = str(sez.get(key) or "").rstrip()
                    if marker in current:
                        continue
                    if current:
                        sez[key] = (current + "\n\n" + mini).strip()
                    else:
                        sez[key] = mini
                    per_category_updates[src.category] += 1

        # include in testo_completo for full-text search
        if inline_mode:
            base_full = remove_texto_completo_section(str(v.get("testo_completo") or ""), section_name)
            v["testo_completo"] = append_to_texto_completo(base_full, inline_tag, block)
        else:
            v["testo_completo"] = append_to_texto_completo(str(v.get("testo_completo") or ""), section_name, block)

        updated += 1
        for sid in used:
            used_sources_counter[sid] += 1

    # metadata bump
    meta = db.get("metadata") or {}
    if isinstance(meta, dict):
        meta["data_aggiornamento"] = utc_now_iso()
        if inline_mode:
            meta["aggiornamento_note"] = (
                "Aggiornamenti UE integrati nelle sezioni esistenti; nessuna sezione dedicata creata."
            )
        else:
            meta["aggiornamento_note"] = (
                f"Aggiunta sezione '{section_name}' con sintesi automatiche da fonti esterne collegate."
            )
        # version bump (non distruttivo)
        ver = str(meta.get("versione") or "")
        if ver and "aggiorn" not in ver:
            meta["versione"] = ver + "-aggiornato"
        db["metadata"] = meta

    safe_write_json(out_path, db)

    # report
    rlines: List[str] = []
    rlines.append("# Report aggiornamento testo")
    rlines.append("")
    rlines.append(f"- Input: `{in_path.name}`")
    rlines.append(f"- Output: `{out_path.name}`")
    rlines.append(f"- Modalita inline-only: **{'yes' if inline_mode else 'no'}**")
    if inline_mode:
        rlines.append(f"- Sezione dedicata: **non creata** (tag inline: `{inline_tag}`)")
    else:
        rlines.append(f"- Sezione aggiunta: `{section_name}`")
        rlines.append(f"- Voci con sezione dedicata: **{section_updates}**")
    rlines.append(f"- Voci aggiornate: **{updated}**")
    rlines.append(f"- Ref esclusi (non verificati): **{skipped_untrusted}**")
    rlines.append("")
    rlines.append("## Fonti usate (conteggio voci)")
    rlines.append("")
    rlines.append("| Fonte | Categoria | Trusted | Voci |")
    rlines.append("|---|---|---:|---:|")
    for sid, n in used_sources_counter.most_common():
        src = sources.get(sid)
        if not src:
            continue
        rlines.append(f"| {src.title} | {src.category} | {'yes' if src.trusted else 'no'} | {n} |")

    if merge_mode and per_category_updates:
        rlines.append("")
        rlines.append("## Merge in sezioni esistenti (conteggio append)")
        rlines.append("")
        rlines.append("| Categoria | Append |")
        rlines.append("|---|---:|")
        for cat, n in per_category_updates.most_common():
            rlines.append(f"| {cat} | {n} |")

    report_path.write_text("\n".join(rlines) + "\n", encoding="utf-8")

    print(f"[OK] Output: {out_path}")
    print(f"[OK] Report: {report_path}")


if __name__ == "__main__":
    main()
