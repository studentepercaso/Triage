#!/usr/bin/env python3
"""Ripara linee residue in inglese in un database italiano locale."""

import argparse
import json
import re
import time
from collections import Counter
from pathlib import Path

try:
    from deep_translator import GoogleTranslator
except ImportError as exc:  # pragma: no cover
    GoogleTranslator = None
    _IMPORT_ERROR = exc
else:  # pragma: no cover
    _IMPORT_ERROR = None

EN_STOP = {
    "the", "and", "or", "of", "to", "in", "on", "for", "with", "at", "from", "into", "by",
    "is", "are", "was", "were", "be", "have", "has", "had", "this", "that", "these", "those",
    "may", "can", "should", "would", "could", "might", "history", "clinical", "signs", "treatment",
    "diagnosis", "diagnostic", "differential", "factors", "present", "usually", "sufficient", "often",
    "generally", "common", "frequently", "not", "no", "all", "patients", "patient", "results", "causes",
    "associated", "associated with", "tests", "test", "performed", "if", "then", "normal", "abnormal",
    "therapy", "monitoring", "monitor", "monitoring", "follow", "up", "clinical", "symptoms", "vomiting",
    "diarrhea", "fever", "pain", "painful", "prognosis", "recommended", "management"
}

EN_PHRASES = {
    "differential diagnosis",
    "as the",
    "as a",
    "as part of",
    "it is",
    "can be",
    "may be",
    "should be",
    "may also",
    "usually",
    "clinical signs",
    "in conjunction",
    "valid if",
    "if not",
    "as follows",
    "not otherwise",
    "with respect",
    "may be present",
    "may result",
    "may result from",
    "may be due",
    "may occur",
    "associated with",
    "increased risk",
    "should be interpreted",
    "presence of",
    "laboratory findings",
    "risk factors",
}

SUSPECT_KEYWORDS = {
    "table",
    "reference",
    "range",
    "interval",
    "conversion",
    "results",
    "monitoring",
    "follow",
    "up",
    "history",
    "examination",
    "prognosis",
    "complications",
}

WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ']+")
ASCII_WORD_RE = re.compile(r"[A-Za-z']+")


def has_english_signals(text: str) -> bool:
    t = (text or "").strip()
    if not t:
        return False
    if any(x in t for x in ("http://", "https://", "www.")):
        return False

    lower = t.lower()
    if any(phrase in lower for phrase in EN_PHRASES):
        return True

    words = WORD_RE.findall(lower)
    if len(words) < 5:
        return False

    ascii_words = [w for w in words if ASCII_WORD_RE.fullmatch(w)]
    if not words:
        return False

    ascii_ratio = len(ascii_words) / len(words)
    if ascii_ratio < 0.6:
        return False

    hits = sum(1 for w in words if w in EN_STOP)
    ratio = hits / len(words)

    if ratio >= 0.22 and len(words) >= 6:
        return True
    if hits >= 2 and len(ascii_words) >= 7:
        return True
    if any(k in lower for k in SUSPECT_KEYWORDS) and ratio >= 0.12:
        return True

    if re.search(r"\b[a-z]{2,}/[a-z]{2,}\b", lower):
        return True

    return False


def translate_lines(lines, translator, cache):
    if not lines:
        return lines, 0, 0

    translated = ["" for _ in lines]
    to_translate = []
    to_translate_indexes = []
    changed = 0
    skipped = 0

    for idx, line in enumerate(lines):
        clean = line.strip()
        if not clean:
            translated[idx] = line
            skipped += 1
            continue

        cached = cache.get(clean)
        if cached is not None:
            translated[idx] = cached
            if cached != line:
                changed += 1
            continue

        if not has_english_signals(clean):
            translated[idx] = line
            skipped += 1
            continue

        to_translate.append(clean)
        to_translate_indexes.append(idx)

    if to_translate:
        batch_size = 12
        batch_delay = 0.35
        for start in range(0, len(to_translate), batch_size):
            chunk = to_translate[start:start + batch_size]
            try:
                translated_chunk = translator.translate_batch(chunk)
                if len(translated_chunk) != len(chunk):
                    raise RuntimeError("traduzione batch incoerente")
            except Exception:
                translated_chunk = []
                for text in chunk:
                    try:
                        translated_chunk.append(translator.translate(text))
                    except Exception:
                        translated_chunk.append(text)
                    time.sleep(batch_delay)

            for source, target, idx in zip(chunk, translated_chunk, to_translate_indexes[start:start + batch_size]):
                translated[idx] = target
                cache[source] = target
                if target != source:
                    changed += 1

            if start + batch_size < len(to_translate):
                time.sleep(0.5)

    return translated, changed, skipped


def process_db(input_path: Path, output_path: Path, checkpoint_every: int, checkpoint_lines: int) -> tuple[int, int]:
    if GoogleTranslator is None:
        raise RuntimeError(f"GoogleTranslator non disponibile: {_IMPORT_ERROR}")

    translator = GoogleTranslator(source="en", target="it")
    data = json.loads(input_path.read_text(encoding="utf-8"))
    voci = data.get("voci", [])
    total = len(voci)

    cache_path = output_path.with_suffix(output_path.suffix + ".cache.json")
    cache = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            cache = {}

    repaired = 0
    unchanged = 0
    counters = Counter()

    for idx, voce in enumerate(voci):
        sections = voce.get("sezioni", {})
        if not isinstance(sections, dict):
            continue

        new_sections = {}
        for key, raw_text in sections.items():
            if not isinstance(raw_text, str):
                new_sections[key] = raw_text
                continue

            lines = raw_text.replace("\r\n", "\n").split("\n")
            new_lines, changed, skipped = translate_lines(lines, translator, cache)
            repaired += changed
            unchanged += skipped
            new_sections[key] = "\n".join(new_lines)

        voce["sezioni"] = new_sections
        voce["testo_completo"] = "\n\n".join(
            [f"[{section}]\n{content}" for section, content in new_sections.items() if isinstance(content, str)]
        )

        if checkpoint_every and (idx + 1) % checkpoint_every == 0:
            data["voci"] = voci[: idx + 1]
            output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

        if checkpoint_lines and (idx + 1) % checkpoint_lines == 0:
            counters["rows" ] += 1

    data["metadata"] = dict(data.get("metadata", {}))
    data["metadata"]["data_repair_inglese"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    data["metadata"]["repaired_lines_stimate"] = repaired
    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

    return repaired, unchanged


def parse_args():
    parser = argparse.ArgumentParser(description="Ripara linee residue in inglese nel DB veterinario tradotto")
    parser.add_argument(
        "-i",
        "--input",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it.json",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair.json",
    )
    parser.add_argument("--checkpoint-every", type=int, default=30)
    parser.add_argument("--checkpoint-lines", type=int, default=30)
    return parser.parse_args()


def main():
    args = parse_args()
    inp = Path(args.input)
    out = Path(args.output)
    repaired, unchanged = process_db(inp, out, args.checkpoint_every, args.checkpoint_lines)
    print(f"[OK] Correzione completata: {repaired} righe candidate tradotte")
    print(f"[INFO] Linee mantenute originali: {unchanged}")
    print(f"Output: {out}")


if __name__ == "__main__":
    main()
