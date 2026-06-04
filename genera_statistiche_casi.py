#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sprint 5 - Statistiche dai casi chiusi (triage_case_closures_server.json).
Genera:
  - triage_diagnosis_performance.json : accuracy top1/5/10 (totale, per specie, per qualita) + confusioni
  - triage_statistical_priors.json    : P(diagnosi | specie, eta, sesso) pesata per qualita
  - triage_symptom_likelihoods.json   : P(sintomo | diagnosi)
Robusto su pochi dati: include i conteggi (n) per gating lato motore.
"""
import json, os, sys, argparse, collections
sys.stdout.reconfigure(encoding="utf-8")

QUALITY_WEIGHT = {"gold": 1.0, "silver": 0.7, "bronze": 0.4, "": 0.4}


def load(path):
    if not os.path.exists(path):
        return []
    try:
        d = json.load(open(path, encoding="utf-8"))
        return d if isinstance(d, list) else []
    except Exception:
        return []


def dx_key(c):
    return c.get("final_diagnosis_db_id") or (c.get("final_diagnosis") or "").strip().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--closures", default="triage_case_closures_server.json")
    ap.add_argument("--min-sample", type=int, default=5, help="soglia n per marcare una stima 'affidabile'")
    args = ap.parse_args()

    closures = [c for c in load(args.closures) if dx_key(c)]
    n = len(closures)

    # ── performance ──
    def rate(items, flag):
        if not items:
            return None
        return round(sum(1 for c in items if c.get(flag)) / len(items), 4)

    by_species = collections.defaultdict(list)
    by_quality = collections.defaultdict(list)
    for c in closures:
        by_species[(c.get("species") or "n/d")].append(c)
        by_quality[(c.get("confirmation_quality") or "n/d")].append(c)

    confusion = collections.Counter()
    for c in closures:
        top = c.get("top_candidates") or []
        top1 = (top[0].get("name") if top and isinstance(top[0], dict) else "") or ""
        fin = c.get("final_diagnosis") or ""
        if fin and top1 and fin.lower() != top1.lower():
            confusion[(top1, fin)] += 1

    performance = {
        "generated_from": args.closures,
        "n_casi": n,
        "min_sample": args.min_sample,
        "overall": {
            "top1": rate(closures, "triage_hit_top1"),
            "top5": rate(closures, "triage_hit_top5"),
            "top10": rate(closures, "triage_hit_top10"),
        },
        "per_specie": {
            k: {"n": len(v), "top1": rate(v, "triage_hit_top1"), "top5": rate(v, "triage_hit_top5"), "top10": rate(v, "triage_hit_top10")}
            for k, v in sorted(by_species.items())
        },
        "per_qualita": {
            k: {"n": len(v), "top1": rate(v, "triage_hit_top1"), "top5": rate(v, "triage_hit_top5"), "top10": rate(v, "triage_hit_top10")}
            for k, v in sorted(by_quality.items())
        },
        "confusioni_frequenti": [
            {"triage_top1": a, "diagnosi_reale": b, "n": cnt}
            for (a, b), cnt in confusion.most_common(30)
        ],
    }

    # ── priors: P(diagnosi | specie, eta, sesso) pesata per qualita ──
    seg = collections.defaultdict(lambda: collections.defaultdict(float))
    seg_n = collections.Counter()
    for c in closures:
        key = f"{c.get('species') or 'n/d'}|{c.get('age_bucket') or 'n/d'}|{c.get('sex') or 'n/d'}"
        w = QUALITY_WEIGHT.get(c.get("confirmation_quality") or "", 0.4)
        seg[key][c.get("final_diagnosis") or dx_key(c)] += w
        seg_n[key] += 1
    priors = {}
    for key, dxs in seg.items():
        tot = sum(dxs.values()) or 1.0
        ranked = sorted(dxs.items(), key=lambda kv: kv[1], reverse=True)
        priors[key] = {
            "n": seg_n[key],
            "affidabile": seg_n[key] >= args.min_sample,
            "diagnosi": [{"nome": d, "peso": round(w, 3), "prob": round(w / tot, 4)} for d, w in ranked],
        }

    # ── symptom likelihoods: P(sintomo | diagnosi) ──
    dx_cases = collections.defaultdict(list)
    for c in closures:
        dx_cases[c.get("final_diagnosis") or dx_key(c)].append(c)
    likelihoods = {}
    for dx, cases in dx_cases.items():
        m = len(cases)
        sym = collections.Counter()
        for c in cases:
            for s in (c.get("present_symptoms") or []):
                sym[s] += 1
        likelihoods[dx] = {
            "n": m,
            "affidabile": m >= args.min_sample,
            "sintomi": {s: round(cnt / m, 4) for s, cnt in sym.most_common(40)},
        }

    json.dump(performance, open("triage_diagnosis_performance.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(priors, open("triage_statistical_priors.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(likelihoods, open("triage_symptom_likelihoods.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print(f"casi chiusi analizzati: {n}")
    print(f"accuracy overall: {performance['overall']}")
    print("file generati: triage_diagnosis_performance.json, triage_statistical_priors.json, triage_symptom_likelihoods.json")
    if n < args.min_sample:
        print(f"NOTA: n={n} < min_sample={args.min_sample}: statistiche solo indicative (non ancora affidabili).")


if __name__ == "__main__":
    main()
