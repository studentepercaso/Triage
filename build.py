#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build.py - Orchestratore riproducibile dei DERIVATI del dataset attivo.

NON ricostruisce il dataset dalla baseline (quella catena e' storica/one-shot):
valida il dataset canonico, rigenera gli artefatti derivati (profili triage e
bundle mobile) e rivalida. Un solo entry-point, ordine esplicito, gate bloccante.

Uso:
    python build.py [--skip-mobile] [--skip-profiles]
"""
import subprocess, sys, argparse, shutil

PY = sys.executable


def run(desc, args, shell=False):
    print(f"\n=== {desc} ===")
    r = subprocess.run(args, shell=shell)
    if r.returncode != 0:
        print(f"[BUILD FAIL] step '{desc}' exit={r.returncode}")
        sys.exit(r.returncode)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-mobile", action="store_true")
    ap.add_argument("--skip-profiles", action="store_true")
    args = ap.parse_args()

    # 1) gate: invarianti del dataset
    run("Validazione invarianti (pre)", [PY, "validate.py"])

    # 2) rigenera profili triage (ontologia + profili patologie)
    if not args.skip_profiles:
        node = shutil.which("node")
        if node:
            run("Rigenera profili triage", [node, "genera_ontologia_e_profili_triage.js"])
        else:
            print("[skip] node non trovato: profili non rigenerati")

    # 3) rigenera bundle mobile (allinea i 3 dataset embeddati)
    if not args.skip_mobile:
        npm = shutil.which("npm") or shutil.which("npm.cmd")
        if npm:
            run("Rigenera bundle mobile", [npm, "run", "mobile:sync"], shell=True)
        else:
            print("[skip] npm non trovato: bundle mobile non rigenerato")

    # 4) gate finale
    run("Validazione invarianti (post)", [PY, "validate.py"])
    print("\n[BUILD OK] dataset valido e derivati allineati.")


if __name__ == "__main__":
    main()
