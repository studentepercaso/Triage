#!/usr/bin/env python3
"""
Traduce i titoli delle voci (campo `nome`) in italiano.

Input atteso: database in formato italiano con chiave `voci` (es. veterinary_database_tradotto.json)

Strategia:
- preserva l'originale in `nome_originale`
- scrive il titolo italiano in `nome`
- può riprendere da output parziale (`--resume`)

Nota: la traduzione è automatica (Google Translate via deep-translator).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from deep_translator import GoogleTranslator

    TRANSLATOR_AVAILABLE = True
except ImportError:
    TRANSLATOR_AVAILABLE = False


def _load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save_json(path: Path, data: Dict[str, Any]) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _looks_like_title(text: str, max_len: int) -> bool:
    t = (text or "").strip()
    if not t:
        return False
    if len(t) > max_len:
        return False
    return True


def _translator() -> GoogleTranslator:
    return GoogleTranslator(source="en", target="it")


def _chunk_list(items: List[int], size: int) -> List[List[int]]:
    return [items[i : i + size] for i in range(0, len(items), size)]


SECTIONS_EN = [
    "BASICS",
    "OVERVIEW",
    "DEFINITION",
    "PATHOPHYSIOLOGY",
    "SYSTEMS AFFECTED",
    "INCIDENCE/PREVALENCE",
    "SIGNALMENT",
    "SIGNS",
    "CAUSES",
    "RISK FACTORS",
    "GENETICS",
    "DIAGNOSIS",
    "DIFFERENTIAL DIAGNOSIS",
    "CBC/BIOCHEMISTRY/URINALYSIS",
    "OTHER LABORATORY TESTS",
    "IMAGING",
    "DIAGNOSTIC PROCEDURES",
    "PATHOLOGIC FINDINGS",
    "TREATMENT",
    "APPROPRIATE HEALTH CARE",
    "NURSING CARE",
    "ACTIVITY",
    "DIET",
    "CLIENT EDUCATION",
    "SURGICAL CONSIDERATIONS",
    "MEDICATIONS",
    "DRUG(S) OF CHOICE",
    "CONTRAINDICATIONS",
    "PRECAUTIONS",
    "POSSIBLE INTERACTIONS",
    "ALTERNATIVE DRUG(S)",
    "FOLLOW-UP",
    "PATIENT MONITORING",
    "PREVENTION/AVOIDANCE",
    "PROGNOSIS",
    "MISCELLANEOUS",
    "SEE ALSO",
    "ABBREVIATIONS",
]

_SECTION_RE = re.compile(r"\b(" + "|".join(re.escape(s) for s in SECTIONS_EN) + r")\b", re.IGNORECASE)


def _infer_title_from_text(text: str) -> Optional[str]:
    """
    Tenta di estrarre un titolo (inglese) dal testo completo originale.
    Utile quando il campo `nome` estratto è un paragrafo troppo lungo.
    """
    if not text:
        return None

    t = str(text)
    m = _SECTION_RE.search(t)
    prefix = t[: m.start()] if m else t[:600]

    lines = [ln.strip(" \t\r\n•-–—") for ln in prefix.splitlines() if ln.strip()]
    if not lines:
        return None

    skip_tokens = [
        "blackwell",
        "five-minute",
        "five minute",
        "veterinary consult",
        "canine and feline",
        "seventh edition",
        "wiley",
        "hoboken",
        "copyright",
        "isbn",
        "library of congress",
        "all rights reserved",
    ]

    def score(line: str) -> int:
        l = line.strip()
        if not l or len(l) < 4 or len(l) > 140:
            return -10_000
        lower = l.lower()
        if any(tok in lower for tok in skip_tokens):
            return -5_000
        words = l.split()
        if len(words) > 12:
            return -1_000
        s = 0
        s += 200 - min(200, len(l))
        s += 50 if any(ch.isalpha() for ch in l) else 0
        s -= 15 * max(0, len(words) - 6)
        return s

    candidates = sorted(lines[:12], key=score, reverse=True)
    best = candidates[0] if candidates else None
    if not best or score(best) < 0:
        return None
    return best.strip()


def _looks_like_section_dump(title: str) -> bool:
    if not title:
        return False
    head = title.strip()[:90]
    return _SECTION_RE.search(head) is not None


def _extract_title_from_continued(text: str) -> Optional[str]:
    if not text:
        return None
    t = str(text)
    # es: "Acute Abdomen (continued)" oppure "Addome acuto (continua)"
    patterns = [
        r"([A-Z][A-Za-z0-9 ,/\-–—]+?\(continued\))",
        r"([A-ZÀ-ÖØ-Þ][A-Za-zÀ-ÖØ-öø-ÿ0-9 ,/\-–—]+?\(continua\))",
    ]
    for pat in patterns:
        matches = list(re.finditer(pat, t, flags=re.IGNORECASE))
        if matches:
            raw = matches[-1].group(1).strip()
            lower = raw.lower()
            if "(continued)" in lower:
                head = raw[: lower.rfind("(continued)")].strip(" -–—")
                tail = "(continued)"
            else:
                head = raw[: lower.rfind("(continua)")].strip(" -–—")
                tail = "(continua)"

            words = head.split()
            if len(words) > 3:
                words = words[-3:]
            if len(words) == 3:
                adjectives = {
                    "acute",
                    "chronic",
                    "renal",
                    "hepatic",
                    "cardiac",
                    "gastric",
                    "intestinal",
                    "urinary",
                    "respiratory",
                    "neurologic",
                    "endocrine",
                    "ocular",
                    "oral",
                    "cutaneous",
                    "infectious",
                }
                if words[1].lower() in adjectives and words[0].lower() not in adjectives:
                    words = words[1:]
            head = " ".join(words).strip()
            return f"{head} {tail}".strip()
    return None


def _is_good_title(title: str, max_len: int) -> bool:
    if not title:
        return False
    t = title.strip()
    if len(t) < 4 or len(t) > max_len:
        return False
    low = t.lower()
    if any(x in low for x in ("blackwell", "five-minute", "veterinary consult", "canine and feline", "seventh edition")):
        return False
    if _looks_like_section_dump(t):
        return False
    return True


def translate_titles(
    data: Dict[str, Any],
    *,
    batch_size: int,
    retry: int,
    sleep_s: float,
    max_title_len: int,
    start_index: int = 0,
    limit: Optional[int] = None,
) -> Tuple[Dict[str, Any], Dict[str, int]]:
    if "voci" not in data or not isinstance(data.get("voci"), list):
        raise ValueError("Formato non supportato: atteso un JSON con chiave 'voci' (lista).")

    voci: List[Dict[str, Any]] = data["voci"]
    total = len(voci)
    end = total if limit is None else min(total, limit)

    tr = _translator()

    # Indici da tradurre: quelli ancora non tradotti (nome == nome_originale) e che sembrano “titoli”
    to_translate: List[int] = []
    skipped = 0
    already = 0
    inferred = 0
    inherited = 0

    last_good: Optional[Tuple[str, str]] = None  # (nome_originale_en, nome_it)

    for i in range(start_index, end):
        voce = voci[i]
        current = (voce.get("nome") or "").strip()
        original = (voce.get("nome_originale") or "").strip()
        if not original and current:
            voce["nome_originale"] = current
            original = current

        sezioni = voce.get("sezioni") or {}
        sezioni_count = len(sezioni.keys()) if isinstance(sezioni, dict) else 0

        # Normalizza titoli con "(continued)/(continua)" anche se non troppo lunghi
        if original and ("continued" in original.lower() or "continua" in original.lower()):
            cleaned = _extract_title_from_continued(original)
            if cleaned and cleaned != original:
                if "nome_estratto_grezzo" not in voce:
                    voce["nome_estratto_grezzo"] = original
                voce["nome_originale"] = cleaned
                original = cleaned
                if current and current == voce.get("nome"):
                    # riallinea il titolo corrente se è identico all'originale sporco
                    voce["nome"] = cleaned
                    current = cleaned

        # Se è enorme, prova a inferire un titolo e usa quello come 'nome_originale'
        if original and len(original) > max_title_len:
            if "nome_estratto_grezzo" not in voce:
                voce["nome_estratto_grezzo"] = original
            inferred_title = _extract_title_from_continued(original)
            if not inferred_title:
                inferred_title = _infer_title_from_text(
                    voce.get("testo_completo_originale") or voce.get("testo_completo") or ""
                )
            if inferred_title:
                voce["nome_originale"] = inferred_title
                original = inferred_title
                inferred += 1
                # se il campo corrente è il testo "sporco" lungo, riallinealo all'originale inferito
                if current and len(current) > max_title_len:
                    voce["nome"] = inferred_title
                    current = inferred_title

            if not inferred_title:
                # Se sembra una pagina di continuazione (intestazioni di sezione),
                # eredita il titolo dalla voce precedente "buona".
                if last_good and sezioni_count >= 6 and _looks_like_section_dump(original):
                    if "nome_estratto_grezzo" not in voce:
                        voce["nome_estratto_grezzo"] = original
                    voce["nome_originale"] = last_good[0]
                    voce["nome"] = last_good[1]
                    original = last_good[0]
                    current = last_good[1]
                    inherited += 1

        # Se già tradotto (nome diverso dall'originale), salta
        if _is_good_title(original, max_title_len) and current:
            last_good = (original, current)

        if original and current and current != original:
            already += 1
            continue

        if not _looks_like_title(original or current, max_title_len):
            skipped += 1
            continue
        to_translate.append(i)

    stats = {
        "total_voci": total,
        "range_start": start_index,
        "range_end": end,
        "already_done": already,
        "inferred_title": inferred,
        "inherited_from_previous": inherited,
        "skipped_not_title": skipped,
        "scheduled": len(to_translate),
        "translated": 0,
        "failed": 0,
    }

    batches = _chunk_list(to_translate, batch_size)
    for bi, batch in enumerate(batches, 1):
        names = []
        for i in batch:
            voce = voci[i]
            original = (voce.get("nome_originale") or voce.get("nome") or "").strip()
            names.append(original)

        translated: List[str] = []
        for attempt in range(retry):
            try:
                translated = tr.translate_batch(names)
                break
            except Exception as e:
                if attempt >= retry - 1:
                    print(f"[WARN] Batch {bi}/{len(batches)} fallito: {e}")
                    translated = []
                else:
                    backoff = (2**attempt) * max(0.4, sleep_s)
                    print(f"[INFO] Batch {bi}/{len(batches)} errore ({e}), riprovo tra {backoff:.1f}s…")
                    time.sleep(backoff)

        if not translated or len(translated) != len(names):
            # fallback: prova uno per uno, preservando output parziale
            translated = []
            for n in names:
                ok = None
                for attempt in range(retry):
                    try:
                        ok = tr.translate(n)
                        break
                    except Exception as e:
                        if attempt >= retry - 1:
                            ok = None
                            print(f"[WARN] Titolo fallito: {e}")
                        else:
                            time.sleep((2**attempt) * max(0.4, sleep_s))
                translated.append(ok if ok is not None else n)

        for i, it_name in zip(batch, translated):
            voce = voci[i]
            original = (voce.get("nome_originale") or voce.get("nome") or "").strip()
            if original and not voce.get("nome_originale"):
                voce["nome_originale"] = original
            if it_name and isinstance(it_name, str):
                voce["nome"] = it_name.strip()
                stats["translated"] += 1
            else:
                stats["failed"] += 1

        if sleep_s:
            time.sleep(sleep_s)

        if bi == 1 or bi % 10 == 0:
            print(f"[OK] Batch {bi}/{len(batches)} completato • tradotti finora: {stats['translated']}")

    data["voci"] = voci
    meta = dict(data.get("metadata") or {})
    meta["titoli_tradotti"] = True
    meta["titoli_tradotti_note"] = "Campo 'nome' tradotto in italiano; originale in 'nome_originale'."
    data["metadata"] = meta

    return data, stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Traduce i titoli delle voci (nome) in italiano")
    parser.add_argument("-i", "--input", default="veterinary_database_tradotto.json", help="File input (JSON)")
    parser.add_argument("-o", "--output", default="veterinary_database_tradotto.json", help="File output (JSON)")
    parser.add_argument("--resume", action="store_true", help="Riprende da output se esiste (salvataggio incrementale)")
    parser.add_argument("--checkpoint-every", type=int, default=0, help="(riservato) 0 = salva solo alla fine")
    parser.add_argument("--batch-size", type=int, default=40, help="Dimensione batch translate_batch()")
    parser.add_argument("--retry", type=int, default=3, help="Tentativi per batch/titolo")
    parser.add_argument("--sleep", type=float, default=0.25, help="Pausa tra batch (secondi)")
    parser.add_argument("--max-title-len", type=int, default=260, help="Non tradurre 'titoli' oltre questa lunghezza")
    parser.add_argument("--start", type=int, default=0, help="Indice iniziale (0-based)")
    parser.add_argument("--limit", type=int, default=None, help="Elabora solo le prime N voci (debug)")
    args = parser.parse_args()

    if not TRANSLATOR_AVAILABLE:
        raise SystemExit("deep-translator non disponibile. Installa: pip install deep-translator")

    input_path = Path(args.input)
    output_path = Path(args.output)
    if not input_path.exists():
        raise SystemExit(f"Input non trovato: {input_path}")

    if args.resume and output_path.exists():
        print(f"[RESUME] Carico output esistente: {output_path}")
        data = _load_json(output_path)
    else:
        data = _load_json(input_path)

    out, stats = translate_titles(
        data,
        batch_size=args.batch_size,
        retry=args.retry,
        sleep_s=args.sleep,
        max_title_len=args.max_title_len,
        start_index=max(0, args.start),
        limit=args.limit,
    )

    _save_json(output_path, out)
    print("[DONE] Salvato:", output_path)
    print("[STATS]", json.dumps(stats, ensure_ascii=False))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    main()
