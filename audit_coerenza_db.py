#!/usr/bin/env python3
import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


EN_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "can",
    "cats",
    "dog",
    "dogs",
    "for",
    "from",
    "has",
    "have",
    "in",
    "including",
    "into",
    "is",
    "it",
    "its",
    "may",
    "of",
    "on",
    "or",
    "other",
    "patients",
    "that",
    "the",
    "their",
    "these",
    "this",
    "to",
    "toward",
    "with",
    "without",
}

IT_STOPWORDS = {
    "a",
    "ad",
    "al",
    "allo",
    "alla",
    "alle",
    "ai",
    "agli",
    "all",
    "anche",
    "che",
    "con",
    "da",
    "dal",
    "dalla",
    "dalle",
    "dei",
    "degli",
    "del",
    "dell",
    "della",
    "delle",
    "di",
    "e",
    "ed",
    "è",
    "fra",
    "ha",
    "il",
    "in",
    "la",
    "le",
    "lo",
    "nei",
    "nel",
    "nella",
    "nelle",
    "non",
    "o",
    "per",
    "più",
    "se",
    "si",
    "sul",
    "sulla",
    "sulle",
    "su",
    "tra",
    "un",
    "una",
    "uno",
}

# Token "generici" che possono comparire in molti testi e riducono la capacità di identificare mismatch
EN_GENERIC_TOKENS = {
    "acute",
    "chronic",
    "disease",
    "disorder",
    "disorders",
    "syndrome",
    "infection",
    "infections",
    "anomaly",
    "anomalies",
    "abnormality",
    "abnormalities",
    "tumor",
    "tumors",
    "tumour",
    "tumours",
    "neoplasm",
    "neoplasia",
    "cancer",
    "primary",
    "secondary",
    "congenital",
    "acquired",
    "idiopathic",
    "systemic",
    "treatment",
    "management",
    "diagnosis",
    "diagnostic",
    "therapy",
    "evaluation",
    "review",
    "complications",
    "risk",
    "factors",
    "factor",
    "associated",
    # specie / filler comuni
    "canine",
    "feline",
    "available",
    "online",
    "continued",
    "handout",
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def safe_load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_write_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def clamp_one_line(s: str, max_len: int = 120) -> str:
    s = re.sub(r"\s+", " ", (s or "")).strip()
    if len(s) <= max_len:
        return s
    return s[: max_len - 1] + "…"


def tokenize_en(s: str) -> List[str]:
    s = (s or "").lower()
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    toks = [t for t in s.split() if t]
    return toks


def tokenize_it(s: str) -> List[str]:
    s = (s or "").lower()
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    # include vocali accentate comuni
    s = re.sub(r"[^a-z0-9àèéìòù]+", " ", s)
    toks = [t for t in s.split() if t]
    return toks


def token_variants(token: str) -> List[str]:
    t = token
    out = {t}
    if len(t) > 4 and t.endswith("s"):
        out.add(t[:-1])
    if len(t) > 5 and t.endswith("es"):
        out.add(t[:-2])
    if len(t) > 6 and t.endswith("ies"):
        out.add(t[:-3] + "y")
    if len(t) > 6 and t.endswith("ing"):
        out.add(t[:-3])
    if len(t) > 5 and t.endswith("ed"):
        out.add(t[:-2])
    return [x for x in out if x]


def token_in_set(token: str, token_set: set) -> bool:
    for v in token_variants(token):
        if v in token_set:
            return True
    return False


def extract_title_tokens_en(title: str) -> List[str]:
    toks = [t for t in tokenize_en(title) if len(t) >= 3 and t not in EN_STOPWORDS]
    return toks


def extract_anchor_tokens_en(title_tokens: List[str]) -> List[str]:
    anchors = [t for t in title_tokens if len(t) >= 5 and t not in EN_GENERIC_TOKENS]
    # fallback: se il titolo è molto corto o generico, usa i token più lunghi
    if not anchors:
        anchors = [t for t in sorted(title_tokens, key=len, reverse=True) if t not in EN_GENERIC_TOKENS]
        anchors = [t for t in anchors if len(t) >= 6][:3]
    return anchors


def extract_title_tokens_it(title: str) -> List[str]:
    toks = [t for t in tokenize_it(title) if len(t) >= 4 and t not in IT_STOPWORDS]
    return toks


def looks_english_heavy(text_it: str) -> bool:
    # Heuristica molto semplice: presenza ripetuta di stopword inglesi nel testo italiano
    toks = tokenize_en(text_it)
    if not toks:
        return False
    eng_hits = sum(1 for t in toks if t in {"the", "and", "with", "without", "recommended", "suggested", "reading"})
    return eng_hits >= 18


@dataclass
class EntryMeta:
    idx: int
    page: Any
    kind: str
    name_it: str
    name_en: str
    title_tokens_en: List[str]
    anchor_tokens_en: List[str]


def build_entry_meta(entries: List[Dict[str, Any]]) -> List[EntryMeta]:
    metas: List[EntryMeta] = []
    for idx, e in enumerate(entries):
        name_it = str(e.get("nome") or "")
        name_en = str(e.get("nome_originale") or "")
        title_tokens_en = extract_title_tokens_en(name_en)
        anchor_tokens_en = extract_anchor_tokens_en(title_tokens_en)
        metas.append(
            EntryMeta(
                idx=idx,
                page=e.get("numero_pagina"),
                kind=str(e.get("tipo_contenuto") or ""),
                name_it=name_it,
                name_en=name_en,
                title_tokens_en=title_tokens_en,
                anchor_tokens_en=anchor_tokens_en,
            )
        )
    return metas


def build_title_token_index(metas: List[EntryMeta]) -> Tuple[Dict[str, List[int]], Dict[str, int]]:
    index: Dict[str, List[int]] = {}
    df: Dict[str, int] = {}
    for m in metas:
        seen: set = set()
        for t in m.title_tokens_en:
            if t in EN_STOPWORDS or t in EN_GENERIC_TOKENS or len(t) < 4:
                continue
            for v in token_variants(t):
                if v in EN_STOPWORDS or v in EN_GENERIC_TOKENS or len(v) < 4:
                    continue
                seen.add(v)
        for tok in seen:
            index.setdefault(tok, []).append(m.idx)
            df[tok] = df.get(tok, 0) + 1
    return index, df


def suggest_remap(
    *,
    suspect_idx: int,
    text_tokens_en_set: set,
    metas: List[EntryMeta],
    title_index: Dict[str, List[int]],
    title_df: Dict[str, int],
    max_suggestions: int = 3,
) -> List[Dict[str, Any]]:
    # Idea: trova token "rari" presenti nel testo (EN) e nei titoli (EN) di altre voci.
    # Questo tende a proporre voci più specifiche (es. "distemper") rispetto a parole generiche.
    scores: Counter[int] = Counter()

    candidates = [t for t in text_tokens_en_set if t in title_index and t not in EN_GENERIC_TOKENS and len(t) >= 5]
    candidates.sort(key=lambda t: (title_df.get(t, 10**9), -len(t), t))

    used = 0
    for tok in candidates[:120]:
        df = int(title_df.get(tok, 10**6))
        # ignora token troppo comuni: poco informativi per rimappare
        if df > 40:
            continue
        weight = (60.0 / max(1, df)) + min(8.0, len(tok) / 2.0)
        for idx in title_index.get(tok, []):
            if idx == suspect_idx:
                continue
            scores[idx] += weight
        used += 1
        if used >= 60:
            break

    out: List[Dict[str, Any]] = []
    for idx, score in scores.most_common(max_suggestions):
        m = metas[idx]
        out.append(
            {
                "idx": idx,
                "pagina": m.page,
                "tipo": m.kind,
                "nome": clamp_one_line(m.name_it, 90),
                "nome_originale": clamp_one_line(m.name_en, 90),
                "score": round(float(score), 2),
            }
        )
    return out


def audit_db(input_path: Path) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    db = safe_load_json(input_path)
    if not isinstance(db, dict) or not isinstance(db.get("voci"), list):
        raise SystemExit("Formato DB inatteso: mi aspetto un oggetto con chiave 'voci' (lista).")

    entries: List[Dict[str, Any]] = db["voci"]
    metas = build_entry_meta(entries)
    title_index, title_df = build_title_token_index(metas)

    issues: List[Dict[str, Any]] = []
    counts: Dict[str, int] = {
        "mismatch_strong": 0,
        "mismatch_medium": 0,
        "placeholders": 0,
        "english_heavy": 0,
    }

    for idx, e in enumerate(entries):
        name_it = str(e.get("nome") or "")
        name_en = str(e.get("nome_originale") or "")
        kind = str(e.get("tipo_contenuto") or "")
        page = e.get("numero_pagina")

        title_tokens_en = metas[idx].title_tokens_en
        anchor_tokens_en = metas[idx].anchor_tokens_en

        text_en = str(e.get("testo_completo_originale") or "")
        text_it = str(e.get("testo_completo") or "")
        sections = e.get("sezioni") or {}

        text_tokens_en_set = set(tokenize_en(text_en))
        hit_tokens = [t for t in title_tokens_en if token_in_set(t, text_tokens_en_set)]
        hit_anchors = [t for t in anchor_tokens_en if token_in_set(t, text_tokens_en_set)]

        token_hit_rate = (len(hit_tokens) / max(1, len(title_tokens_en))) if title_tokens_en else 0.0
        anchor_hit_rate = (len(hit_anchors) / max(1, len(anchor_tokens_en))) if anchor_tokens_en else 0.0

        reasons: List[str] = []
        level: Optional[str] = None

        key_anchor = max(anchor_tokens_en, key=len) if anchor_tokens_en else None
        key_anchor_hit = token_in_set(key_anchor, text_tokens_en_set) if key_anchor else False

        # Regola principale: se manca l'anchor più "specifica" (più lunga), è molto sospetto.
        if anchor_tokens_en and key_anchor and not key_anchor_hit:
            if (len(title_tokens_en) >= 3 and len(hit_tokens) <= 1) or token_hit_rate <= 0.34 or anchor_hit_rate <= 0.34:
                level = "strong"
                reasons.append(f"mismatch_titolo_testo_en (key anchor mancante: {key_anchor})")
            else:
                level = "medium"
                reasons.append(f"mismatch_probabile_titolo_testo_en (key anchor mancante: {key_anchor})")
        elif anchor_tokens_en and len(hit_anchors) == 0:
            level = "strong"
            reasons.append("mismatch_titolo_testo_en (0 anchor trovate)")
        elif anchor_tokens_en and anchor_hit_rate <= 0.34:
            level = level or "medium"
            reasons.append("mismatch_probabile_titolo_testo_en (anchor hit-rate basso)")

        if title_tokens_en and len(hit_tokens) == 0:
            level = "strong"
            reasons.append("mismatch_titolo_testo_en (0 token trovati)")

        # Italian anchor check (secondario)
        it_title_tokens = extract_title_tokens_it(name_it)
        it_anchor = [t for t in it_title_tokens if len(t) >= 6][:4]
        it_text_tokens_set = set(tokenize_it(text_it))
        it_anchor_hits = [t for t in it_anchor if t in it_text_tokens_set]
        if it_anchor and not it_anchor_hits:
            reasons.append("titolo_it_poco_riflesso_nel_testo_it")

        # Placeholder & / N/D / N/A in sections
        placeholders = []
        for k, v in (sections or {}).items():
            val = str(v or "").strip()
            if val in {"&", "N/D", "N\\D", "N/A"}:
                placeholders.append(k)
        if placeholders:
            reasons.append(
                f"placeholder_sezioni: {', '.join(placeholders[:6])}{'…' if len(placeholders) > 6 else ''}"
            )

        if looks_english_heavy(text_it):
            reasons.append("testo_it_con_molta_lingua_en")

        if not reasons:
            continue

        if level == "strong":
            counts["mismatch_strong"] += 1
        elif level == "medium":
            counts["mismatch_medium"] += 1
        if placeholders:
            counts["placeholders"] += 1
        if "testo_it_con_molta_lingua_en" in reasons:
            counts["english_heavy"] += 1

        suggestions: List[Dict[str, Any]] = []
        if level in {"strong", "medium"}:
            suggestions = suggest_remap(
                suspect_idx=idx,
                text_tokens_en_set=text_tokens_en_set,
                metas=metas,
                title_index=title_index,
                title_df=title_df,
            )

        issues.append(
            {
                "idx": idx,
                "pagina": page,
                "tipo": kind,
                "nome": clamp_one_line(name_it, 120),
                "nome_originale": clamp_one_line(name_en, 120),
                "livello": level or "info",
                "metriche": {
                    "title_tokens_en": len(title_tokens_en),
                    "anchor_tokens_en": len(anchor_tokens_en),
                    "hit_tokens_en": len(hit_tokens),
                    "hit_anchors_en": len(hit_anchors),
                    "token_hit_rate": round(token_hit_rate, 3),
                    "anchor_hit_rate": round(anchor_hit_rate, 3),
                },
                "motivi": reasons,
                "suggerimenti": suggestions,
            }
        )

    summary = {
        "data": utc_now_iso(),
        "input": str(input_path),
        "totale_voci": len(entries),
        "conteggi": counts,
        "note": [
            "Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).",
            "I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).",
        ],
    }

    return summary, issues


def render_markdown(summary: Dict[str, Any], issues: List[Dict[str, Any]], max_rows: int = 400) -> str:
    lines: List[str] = []
    lines.append("# Audit coerenza DB (titolo ↔ contenuto)\n")
    lines.append(f"- Data: {summary.get('data')}")
    lines.append(f"- Input: `{summary.get('input')}`")
    lines.append(f"- Totale voci: **{summary.get('totale_voci')}**\n")

    counts = summary.get("conteggi") or {}
    lines.append("## Sintesi\n")
    lines.append(f"- Mismatch strong: **{counts.get('mismatch_strong', 0)}**")
    lines.append(f"- Mismatch medium: **{counts.get('mismatch_medium', 0)}**")
    lines.append(f"- Placeholder sezioni (&/N-D/N-A): **{counts.get('placeholders', 0)}**")
    lines.append(f"- Testo IT 'english-heavy' (euristica): **{counts.get('english_heavy', 0)}**\n")

    lines.append("## Lista issue (ordinata per gravità/metriche)\n")
    lines.append(
        "| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |\n|---:|---:|---:|---|---|---|---|"
    )

    # sort: strong first, then medium, then info; and by anchor hit rate ascending
    level_order = {"strong": 0, "medium": 1, "info": 2}

    def sort_key(item: Dict[str, Any]):
        lvl = item.get("livello") or "info"
        met = item.get("metriche") or {}
        return (
            level_order.get(lvl, 9),
            met.get("anchor_hit_rate", 1.0),
            met.get("token_hit_rate", 1.0),
            str(item.get("nome") or ""),
        )

    sorted_issues = sorted(issues, key=sort_key)
    shown = sorted_issues[:max_rows]

    for n, it in enumerate(shown, 1):
        sug = it.get("suggerimenti") or []
        sug0 = sug[0] if sug else None
        sug_text = (
            f"idx {sug0.get('idx')} pag {sug0.get('pagina')}: {sug0.get('nome')}" if sug0 else "—"
        )
        reasons = it.get("motivi") or []
        reasons_short = clamp_one_line("; ".join(reasons), 90)
        lines.append(
            f"| {n} | {it.get('idx')} | {it.get('pagina')} | {it.get('livello')} | {clamp_one_line(it.get('nome') or '', 44)} | {reasons_short} | {clamp_one_line(sug_text, 60)} |"
        )

    if len(sorted_issues) > len(shown):
        lines.append("")
        lines.append(
            f"Mostrate {len(shown)} righe su {len(sorted_issues)}. Vedi il JSON per la lista completa e i top‑3 suggerimenti."
        )

    lines.append("\n## Note\n")
    for n in summary.get("note") or []:
        lines.append(f"- {n}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit automatico: coerenza titolo ↔ contenuto e qualità base.")
    ap.add_argument(
        "-i",
        "--input",
        default="veterinary_database_tradotto_aggiornato_pulito.json",
        help="DB di input (default: veterinary_database_tradotto_aggiornato_pulito.json)",
    )
    ap.add_argument(
        "--json-out",
        default="audit_coerenza_issues.json",
        help="Output JSON con issue (default: audit_coerenza_issues.json)",
    )
    ap.add_argument(
        "--report-out",
        default="REPORT_AUDIT_COERENZA_DB.md",
        help="Output Markdown report (default: REPORT_AUDIT_COERENZA_DB.md)",
    )
    ap.add_argument(
        "--max-rows",
        type=int,
        default=350,
        help="Righe massime nel report Markdown (default: 350)",
    )
    args = ap.parse_args()

    input_path = Path(args.input)
    summary, issues = audit_db(input_path)

    json_out = Path(args.json_out)
    safe_write_json(json_out, {"summary": summary, "issues": issues})

    report_out = Path(args.report_out)
    report_out.write_text(render_markdown(summary, issues, max_rows=int(args.max_rows)), encoding="utf-8")

    print(f"OK: issue={len(issues)} | report={report_out} | json={json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
