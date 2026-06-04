#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fase 8b - Integra nel dataset le fonti Wave 1 del manifest (indicizzato per posizione voce,
NON per numero_pagina: molte voci hanno pagina 0). Aggiorna fonti_catalogo, FONTI_ESTERNE e
genera REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md. Mantiene l'invariante fonte_id in catalogo.
"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
MAN = "fonti_web_curate_manifest.json"
REPORT = "REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md"
WAVE1_IDS = {
    "wsava_vaccination_guidelines_2024", "aaha_anesthesia_monitoring_2020",
    "aafp_isfm_cat_friendly_environment_2022", "aaha_senior_care_2023",
    "aaha_canine_life_stage_2019", "aaha_aafp_feline_life_stage_2021",
    "aaha_diabetes_management_2018_2022", "aaha_selected_endocrinopathies_2023",
    "acvim_mmvd_2019", "acvim_pulmonary_hypertension_2020",
}
WORD = re.compile(r"[a-zàèéìòù0-9]+", re.I)
STOP = set("della delle degli dei nel nei alla allo agli con per una uno che non come anche piu questo questa sono essere stato cane cani gatto gatti animale animali paziente pazienti".split())


def toks(s):
    return {w.lower() for w in WORD.findall(s or "") if len(w) >= 4 and w.lower() not in STOP}


def main():
    d = json.load(open(DB, encoding="utf-8"))
    man = json.load(open(MAN, encoding="utf-8"))
    sources = [s for s in man["sources"] if s.get("id") in WAVE1_IDS]
    voci = d["voci"]

    # pre-tokenizza voci
    name_tok, full_tok, full_low = [], [], []
    for v in voci:
        nt = toks(v.get("nome"))
        ft = nt | toks(v.get("testo_completo"))
        for sec in (v.get("sezioni") or {}).values():
            if isinstance(sec, str):
                ft |= toks(sec)
        name_tok.append(nt)
        full_tok.append(ft)
        full_low.append(((v.get("nome") or "") + " " + (v.get("testo_completo") or "")).lower())

    catalog = d["fonti_catalogo"]
    cat_ids = {c.get("id") for c in catalog}
    report = ["# Mapping fonti linee guida web -> voci (Wave 1)", "", f"Fonti integrate: {len(sources)}", "",
              "| Fonte | Categoria | Priorita | Voci collegate |", "|---|---|---|---:|"]

    for s in sources:
        sid = s["id"]
        prefixes = [p.lower() for p in (s.get("title_prefixes") or [])]
        wt = {k.lower(): float(v) for k, v in (s.get("weighted_terms") or {}).items()}
        kws = [k.lower() for k in (s.get("keywords") or [])]
        per_top = int(s.get("per_source_top", 10))
        min_score = float(s.get("min_score", 10.0))

        scored = []
        for i, v in enumerate(voci):
            if v.get("tipo_contenuto") == "farmaco":
                continue
            if prefixes and not any(nt.startswith(p) for nt in name_tok[i] for p in prefixes):
                continue
            sc = 0.0
            matched = []
            for term, w in wt.items():
                pre = term[:6]
                if any(t == term or t.startswith(pre) for t in full_tok[i]):
                    sc += w
                    matched.append(term)
            for kw in kws:
                if " " in kw:
                    if kw in full_low[i]:
                        sc += 5.0
                        matched.append(kw)
            if sc >= min_score:
                scored.append((sc, i, matched[:6]))
        scored.sort(reverse=True, key=lambda x: x[0])
        kept = scored[:per_top]

        # aggiungi al catalogo
        if sid not in cat_ids:
            catalog.append({
                "id": sid, "titolo": s.get("title"), "categoria": s.get("category"),
                "url": s.get("url"), "canonical_url": s.get("canonical_url"),
                "anno": s.get("year"), "source_kind": "web", "priorita": s.get("priority"),
                "verified_on": s.get("verified_on"), "integration_status": "integrated",
                "source_status": s.get("source_status"), "replaces": s.get("replaces"),
                "note": s.get("notes"),
            })
            cat_ids.add(sid)

        # attacca refs
        for sc, i, matched in kept:
            v = voci[i]
            refs = v.get("fonti_esterne") or []
            if not any(isinstance(r, dict) and r.get("fonte_id") == sid for r in refs):
                refs.append({
                    "fonte_id": sid, "titolo": s.get("title"), "categoria": s.get("category"),
                    "score": round(sc, 1), "termini": matched, "source_kind": "web",
                    "url": s.get("url"), "anno": s.get("year"),
                })
                v["fonti_esterne"] = refs
                # rigenera testo sezione FONTI_ESTERNE
                sez = v.get("sezioni") or {}
                lines = []
                for r in sorted(refs, key=lambda x: x.get("score", 0), reverse=True):
                    loc = ("pag. " + ", ".join(str(p) for p in r.get("pagine", [])[:6])) if r.get("pagine") else ("web" if r.get("url") else "-")
                    tt = ", ".join(r.get("termini") or [])
                    line = f"- {r.get('titolo')} - {loc}"
                    if tt:
                        line += f" - termini: {tt}"
                    if r.get("url"):
                        line += f" - {r.get('url')}"
                    lines.append(line)
                sez["FONTI_ESTERNE"] = "\n".join(lines).strip()
                v["sezioni"] = sez
        report.append(f"| {s.get('title')[:60]} | {s.get('category')} | {s.get('priority')} | {len(kept)} |")

    d["fonti_catalogo"] = catalog

    # invariante
    used = set()
    for v in voci:
        for r in (v.get("fonti_esterne") or []):
            if isinstance(r, dict) and r.get("fonte_id"):
                used.add(r["fonte_id"])
    orphans = sorted(used - cat_ids)
    assert not orphans, f"orfani: {orphans}"

    json.dump(d, open(DB, "w", encoding="utf-8"), ensure_ascii=False, indent=None)
    open(REPORT, "w", encoding="utf-8").write("\n".join(report) + "\n")
    print("catalogo:", len(catalog), "| fonte_id usati:", len(used), "| orfani:", orphans)
    print("report:", REPORT)
    print("FASE 8b completata.")


if __name__ == "__main__":
    main()
