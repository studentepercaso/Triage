#!/usr/bin/env python3
import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

from traduzione_contenuto import (
    TRANSLATOR_AVAILABLE,
    traduci_database,
    traduci_testo,
)
from localizza_italiano import localizza_database


def _load_json(path: Path) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_json(path: Path, data: Any):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _classify_json(data: Any) -> str:
    if not isinstance(data, dict):
        return "other"
    if "pages" in data:
        return "pages"
    if "entries" in data:
        return "entries"
    if "voci" in data:
        return "voci"
    return "other"


def _is_italian_meta(meta: Dict[str, Any]) -> bool:
    loc = (meta.get("localizzazione") or meta.get("language") or meta.get("lang") or "").lower()
    return "it" in loc


def _is_translated_meta(meta: Dict[str, Any]) -> bool:
    ver = str(meta.get("versione") or meta.get("version") or "").lower()
    return "tradotto" in ver or "translated" in ver


def _should_skip_name(name: str, include_chunks: bool, include_backups: bool) -> bool:
    lower = name.lower()
    if not include_chunks and "_chunk_" in lower:
        return True
    if not include_backups and ("before_" in lower or "backup" in lower or ".backup" in lower):
        return True
    return False


def _output_path(input_path: Path, suffix: str) -> Path:
    return input_path.with_name(f"{input_path.stem}{suffix}{input_path.suffix}")


def translate_pages_file(
    input_path: Path,
    output_path: Path,
    mode: str,
    resume: bool,
    checkpoint_every: int,
    max_chars: int,
    retry: int,
    delay: float,
    limit: int | None,
):
    data = _load_json(input_path)
    pages: List[Dict[str, Any]] = data.get("pages", [])

    start_index = 0
    if resume and output_path.exists():
        out_data = _load_json(output_path)
        out_pages = out_data.get("pages", [])
        start_index = len(out_pages)
    else:
        out_data = {k: v for k, v in data.items() if k != "pages"}
        out_data["pages"] = []

    meta = dict(out_data.get("metadata", {}) or {})
    meta["data_traduzione"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta["traduzione_modalita"] = mode
    meta["traduzione_servizio"] = "GoogleTranslator" if mode == "online" else "offline"
    meta["localizzazione"] = meta.get("localizzazione") or "it-IT"
    # Segna chiaramente come tradotto per evitare ri-traduzioni a cascata (es. *_tradotto_auto_tradotto_auto.json)
    versione = meta.get("versione") or meta.get("version")
    if isinstance(versione, str) and versione.strip():
        low = versione.lower()
        if "tradotto" not in low and "translated" not in low:
            meta["versione"] = f"{versione}-tradotto"
        else:
            meta["versione"] = versione
    else:
        meta["versione"] = "1.0-it-tradotto"
    out_data["metadata"] = meta

    total = len(pages) if limit is None else min(limit, len(pages))
    for idx in range(start_index, total):
        page = pages[idx]
        text_originale = page.get("text", "")
        if mode == "online":
            text_tradotto = traduci_testo(text_originale, max_chars=max_chars, retry=retry).strip()
        else:
            text_tradotto = text_originale
        new_page = dict(page)
        new_page["text_originale"] = text_originale
        new_page["text"] = text_tradotto
        out_data["pages"].append(new_page)

        if checkpoint_every and (idx + 1) % checkpoint_every == 0:
            _save_json(output_path, out_data)
            print(f"  [checkpoint] salvato: {output_path.name} ({idx+1}/{total})")

        if delay:
            time.sleep(delay)

    _save_json(output_path, out_data)
    print(f"[OK] Traduzione pagine completata: {output_path.name}")


def translate_entries_file(
    input_path: Path,
    output_path: Path,
    mode: str,
    strategy: str,
    resume: bool,
    checkpoint_every: int,
    max_chars: int,
    retry: int,
):
    temp_it = _output_path(input_path, "_italiano_tmp")
    localizza_database(str(input_path), str(temp_it))
    traduci_database(
        str(temp_it),
        str(output_path),
        modalita=mode,
        strategy=strategy,
        resume=resume,
        checkpoint_every=checkpoint_every,
        max_chars=max_chars,
        retry=retry,
    )
    try:
        temp_it.unlink(missing_ok=True)
    except Exception:
        pass


def translate_voci_file(
    input_path: Path,
    output_path: Path,
    mode: str,
    strategy: str,
    resume: bool,
    checkpoint_every: int,
    max_chars: int,
    retry: int,
):
    traduci_database(
        str(input_path),
        str(output_path),
        modalita=mode,
        strategy=strategy,
        resume=resume,
        checkpoint_every=checkpoint_every,
        max_chars=max_chars,
        retry=retry,
    )


def main():
    parser = argparse.ArgumentParser(description="Traduce in italiano tutti i JSON compatibili nella cartella.")
    parser.add_argument("files", nargs="*", help="File JSON specifici (default: tutti in cartella)")
    parser.add_argument("--mode", choices=["online", "offline"], default="online")
    parser.add_argument("--strategy", choices=["by-entry", "packed", "per-section"], default="by-entry")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--checkpoint-every", type=int, default=10)
    parser.add_argument("--max-chars", type=int, default=4500)
    parser.add_argument("--retry", type=int, default=3)
    parser.add_argument("--delay", type=float, default=0.2)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--include-chunks", action="store_true")
    parser.add_argument("--include-backups", action="store_true")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--suffix", default="_tradotto_auto")
    args = parser.parse_args()

    if args.mode == "online" and not TRANSLATOR_AVAILABLE:
        raise RuntimeError("GoogleTranslator non disponibile. Installa: pip install deep-translator")

    if args.files:
        paths = [Path(p) for p in args.files]
    else:
        paths = sorted(Path(".").glob("*.json"))

    processed: List[Tuple[str, str]] = []
    skipped: List[Tuple[str, str]] = []

    for path in paths:
        if not path.exists() or path.is_dir():
            continue
        if _should_skip_name(path.name, args.include_chunks, args.include_backups):
            skipped.append((path.name, "skip_name"))
            continue
        data = _load_json(path)
        kind = _classify_json(data)
        meta = data.get("metadata", {}) if isinstance(data, dict) else {}

        if kind == "other":
            skipped.append((path.name, "non_compatibile"))
            continue

        if _is_translated_meta(meta) and not args.overwrite:
            skipped.append((path.name, "gia_tradotto"))
            continue

        out_path = _output_path(path, args.suffix)
        if out_path.exists() and not args.overwrite and not args.resume:
            skipped.append((path.name, f"output_esiste:{out_path.name}"))
            continue

        if kind == "entries":
            translate_entries_file(
                path,
                out_path,
                args.mode,
                args.strategy,
                args.resume,
                args.checkpoint_every,
                args.max_chars,
                args.retry,
            )
            processed.append((path.name, out_path.name))
        elif kind == "voci":
            if _is_italian_meta(meta) and not _is_translated_meta(meta) and path.name.lower().find("_italiano") == -1:
                translate_voci_file(
                    path,
                    out_path,
                    args.mode,
                    args.strategy,
                    args.resume,
                    args.checkpoint_every,
                    args.max_chars,
                    args.retry,
                )
                processed.append((path.name, out_path.name))
            else:
                skipped.append((path.name, "gia_italiano_o_localizzato"))
        elif kind == "pages":
            translate_pages_file(
                path,
                out_path,
                args.mode,
                args.resume,
                args.checkpoint_every,
                args.max_chars,
                args.retry,
                args.delay,
                args.limit,
            )
            processed.append((path.name, out_path.name))

    print("\nRIEPILOGO")
    print("=" * 40)
    if processed:
        print("Tradotti:")
        for src, dst in processed:
            print(f"  - {src} -> {dst}")
    if skipped:
        print("Saltati:")
        for src, reason in skipped:
            print(f"  - {src} ({reason})")


if __name__ == "__main__":
    main()
