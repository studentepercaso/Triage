#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cleanup T2/T4 - Archivia (SPOSTA, non elimina) dataset storici/intermedi, PDF,
file orfani e script di rami morti in archive_storico_20260601/.
Conservativo: KEEP esplicito dei file attivi. Dry-run con --dry.
"""
import os, re, sys, shutil, argparse
sys.stdout.reconfigure(encoding="utf-8")

ARCH = "archive_storico_20260601"
KEEP3 = {
    "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json",
    "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json",
    "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.backup_prebonifica.json",
}
KEEP_EXTRA = {"dati_ottimizzati.json"}  # master usato dagli audit attivi

DEAD_SCRIPTS = [
    "pulisci_dati_ottimizzati_v2.py", "pulisci_dati_ottimizzati_v3.py", "pulisci_dati_ottimizzati_v3_1.py",
    "pipeline_dati_ottimizzati_v4.py", "migliora_nomi_v4_1_web.py", "migliora_nomi_v4_2_web.py", "ottimizza_dati.py",
    "ripara_repair_full_final.py", "ripara_repair_full_support_sections.py", "ripara_repair_full_residui_clinici.py",
    "ripara_repair_full_marker_split.py", "ripara_repair_full_residui_finali.py", "ripara_repair_full_sample10_pass.py",
    "ripara_repair_full_seed20260312_pass.py",
    "integra_pubmed_2026.py", "integra_pubmed_2026_p1.py", "integra_pubmed_merge.py", "genera_voci_diagnostiche.py",
]


def is_dataset_move(fn):
    if fn in KEEP3 or fn in KEEP_EXTRA:
        return False
    pats = [
        fn.startswith("veterinary_database_"),
        fn.startswith("dati_"),
        fn.startswith("patologie_raggruppate"),
        fn == "veterinary_search_index.json",
        fn.endswith(".cache.json"),
        "_chunk_" in fn,
        "_tradotto_auto" in fn,
        fn.endswith("_tradotto_it.json"),
        fn.startswith("audit_coerenza_issues"),
        fn.startswith("rimappatura_titoli_changes"),
        fn.startswith("unifica_tutti_report"),
        fn.startswith("report_voci_sezioni_supporto"),
        fn.startswith("veterinary_export."),
    ]
    return any(pats)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()

    dirs = {
        "datasets": os.path.join(ARCH, "datasets_intermedi"),
        "pdf": os.path.join(ARCH, "pdf_sorgente"),
        "scripts": os.path.join(ARCH, "legacy_scripts"),
    }
    if not args.dry:
        for dd in dirs.values():
            os.makedirs(dd, exist_ok=True)

    moved = {"datasets": [], "pdf": [], "scripts": []}
    bytes_moved = 0
    for fn in sorted(os.listdir(".")):
        if not os.path.isfile(fn):
            continue
        dest = None
        if fn.lower().endswith(".pdf"):
            dest = "pdf"
        elif is_dataset_move(fn):
            dest = "datasets"
        elif fn in DEAD_SCRIPTS:
            dest = "scripts"
        if not dest:
            continue
        sz = os.path.getsize(fn)
        bytes_moved += sz
        moved[dest].append((fn, sz))
        if not args.dry:
            shutil.move(fn, os.path.join(dirs[dest], fn))

    for cat, items in moved.items():
        tot = sum(s for _, s in items)
        print(f"[{cat}] {len(items)} file, {tot/1048576:.1f} MB")
        for fn, s in items[:6]:
            print(f"    {s/1048576:7.1f} MB  {fn}")
        if len(items) > 6:
            print(f"    ... e altri {len(items)-6}")
    print(f"\n{'DRY-RUN: ' if args.dry else ''}TOTALE spostato: {bytes_moved/1048576:.1f} MB ({sum(len(v) for v in moved.values())} file)")


if __name__ == "__main__":
    main()
