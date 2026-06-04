#!/usr/bin/env python3
"""
AUDIT 2: Raggiungibilità — verifica che ogni voce sia accessibile via ricerca o triage.
"""
import sys, os, ast
sys.path.insert(0, os.path.dirname(__file__))
from audit_utils import *
from datetime import datetime

SYMPTOM_KEYWORDS = [
    "vomit", "diarr", "tosse", "dimagr", "letargi", "anoressi", "febbre",
    "dolor", "zoppi", "convuls", "disuri", "pollachi", "poliu", "polidips",
    "dispne", "tachipne", "icteri", "ascit", "edema", "prurit", "alopec",
    "sanguin", "ematur", "ematemes", "melen", "epistass", "petecchi",
    "tachicardi", "bradicardi", "sincop", "atassi", "paresi", "paralisi",
]


def has_symptom_content(entry):
    """Verifica se una voce ha contenuto sintomatologico estraibile."""
    sez = entry.get("sezioni", {})
    # Direct section
    for k in ("SEGNI_CLINICI", "SEGNI_E_SINTOMI", "SINTOMI"):
        if k in sez and len(str(sez[k]).strip()) > 20:
            return True, "sezione_diretta"
    # Text-based extraction
    text = normalize_for_search(
        str(entry.get("testo_completo", "") or entry.get("testo_completo_originale", ""))[:3000]
    )
    hits = sum(1 for kw in SYMPTOM_KEYWORDS if kw in text)
    if hits >= 3:
        return True, f"testo({hits}_kw)"
    return False, "nessuno"


def run():
    print(f"[{datetime.now():%H:%M:%S}] AUDIT 2: Raggiungibilità")

    master = load_master_db()
    web_entries = load_web_db()
    triage_profiles = load_triage_profiles()

    lines = [
        "# Audit Raggiungibilità",
        f"Data: {utc_now_iso()}",
        f"Master: {len(master)} | Web: {len(web_entries)} | Triage profiles: {len(triage_profiles)}",
        "",
    ]

    # ═══ CHECK 2.1: Copertura sintomi ═══
    lines.append("## 2.1 Copertura sintomi (SEGNI_CLINICI)")
    with_symptoms = 0
    without_symptoms = []
    for i, e in enumerate(web_entries):
        has, method = has_symptom_content(e)
        if has:
            with_symptoms += 1
        else:
            without_symptoms.append((i, clamp(e.get("nome", ""), 60)))

    lines.append(f"- Con sintomi estraibili: **{with_symptoms}/{len(web_entries)}**")
    lines.append(f"- Senza sintomi: **{len(without_symptoms)}**")
    if without_symptoms[:30]:
        lines.extend(render_markdown_table(
            ["idx", "Nome"],
            without_symptoms[:30]
        ))
    if len(without_symptoms) > 30:
        lines.append(f"... e altre {len(without_symptoms)-30}")

    # ═══ CHECK 2.2: Raggiungibilità triage ═══
    lines.append("\n## 2.2 Raggiungibilità triage (profili con sintomi)")
    no_symptoms_triage = []
    for p in triage_profiles:
        card = p.get("cardinal_symptoms") or []
        sec = p.get("secondary_symptoms") or []
        if isinstance(card, str):
            try: card = ast.literal_eval(card)
            except: card = []
        if isinstance(sec, str):
            try: sec = ast.literal_eval(sec)
            except: sec = []
        if not card and not sec:
            no_symptoms_triage.append((p.get("idx", "?"), clamp(p.get("name", ""), 60)))

    lines.append(f"- Profili con 0 sintomi: **{len(no_symptoms_triage)}/{len(triage_profiles)}**")
    lines.append(f"- Profili raggiungibili via triage: **{len(triage_profiles)-len(no_symptoms_triage)}**")
    if no_symptoms_triage[:40]:
        lines.extend(render_markdown_table(["idx", "Nome"], no_symptoms_triage[:40]))
    if len(no_symptoms_triage) > 40:
        lines.append(f"... e altri {len(no_symptoms_triage)-40}")

    # ═══ CHECK 2.3: Raggiungibilità ricerca (blocco) ═══
    lines.append("\n## 2.3 Voci bloccate dalla ricerca (isSearchBlockedEntry)")
    blocked = []
    for i, e in enumerate(web_entries):
        if is_search_blocked_entry(e):
            blocked.append((i, clamp(e.get("nome", ""), 70)))

    lines.append(f"- Bloccate dalla ricerca: **{len(blocked)}/{len(web_entries)}**")
    if blocked[:30]:
        lines.extend(render_markdown_table(["idx", "Nome"], blocked[:30]))
    if len(blocked) > 30:
        lines.append(f"... e altre {len(blocked)-30}")

    # ═══ CHECK 2.4: Voci vuote/orfane ═══
    lines.append("\n## 2.4 Voci vuote o con contenuto minimale")
    orphans = []
    for slug, v in master.items():
        sez = v.get("sezioni", {})
        # Empty sections
        real_sections = {k: val for k, val in sez.items()
                        if str(val).strip() not in ("", "&", "N/D", "N/A", "-")}
        text_len = len(str(v.get("testo_completo_originale", "") or
                          v.get("testo_completo", "") or ""))
        if len(real_sections) <= 1 or text_len < 100:
            orphans.append((slug[:50], clamp(v.get("nome",""), 50),
                           len(real_sections), text_len,
                           v.get("tipo_contenuto", "")))

    lines.append(f"- Voci con ≤1 sezione reale o <100 car testo: **{len(orphans)}**")
    if orphans[:40]:
        lines.extend(render_markdown_table(
            ["Slug", "Nome", "#Sez", "Testo(car)", "Tipo"],
            orphans[:40]
        ))
    if len(orphans) > 40:
        lines.append(f"... e altre {len(orphans)-40}")

    # ═══ CHECK 2.5: Correttezza tipo_contenuto ═══
    lines.append("\n## 2.5 Correttezza tipo_contenuto")
    mismatches = []
    for slug, v in master.items():
        declared = v.get("tipo_contenuto", "")
        inferred = infer_content_type(v)
        if declared != inferred:
            mismatches.append((slug[:40], clamp(v.get("nome",""), 50),
                              declared, inferred))

    lines.append(f"- Mismatch tipo dichiarato vs inferito: **{len(mismatches)}**")
    if mismatches[:40]:
        lines.extend(render_markdown_table(
            ["Slug", "Nome", "Dichiarato", "Inferito"],
            mismatches[:40]
        ))
    if len(mismatches) > 40:
        lines.append(f"... e altri {len(mismatches)-40}")

    # ═══ CHECK 2.6: Allineamento web ↔ master ═══
    lines.append("\n## 2.6 Allineamento web ↔ master")
    web_norm = {normalize_for_search(e.get("nome","")) for e in web_entries}
    master_disease = {k: v for k, v in master.items() if v.get("tipo_contenuto") == "disease"}
    master_proc = {k: v for k, v in master.items() if v.get("tipo_contenuto") == "procedure"}
    master_lab = {k: v for k, v in master.items() if v.get("tipo_contenuto") == "lab_test"}
    master_d_norm = {normalize_for_search(v.get("nome","")) for v in master_disease.values()}

    only_master_d = master_d_norm - web_norm
    only_web = web_norm - master_d_norm

    lines.append(f"- Disease nel master: **{len(master_disease)}**")
    lines.append(f"- Procedure nel master: **{len(master_proc)}**")
    lines.append(f"- Lab test nel master: **{len(master_lab)}**")
    lines.append(f"- Voci web: **{len(web_entries)}**")
    lines.append(f"- Disease master non nel web: **{len(only_master_d)}**")
    lines.append(f"- Voci web non nel master disease: **{len(only_web)}**")
    lines.append(f"- Procedure/lab_test nel master non nel web: **{len(master_proc)+len(master_lab)}** (tutte)")

    # ═══ CHECK 2.7: Specie sconosciute ═══
    lines.append("\n## 2.7 Specie sconosciute (false positive risk)")
    unknown_species = []
    for i, e in enumerate(web_entries):
        sp = detect_species(
            e.get("nome", ""),
            e.get("sezioni", {}),
            str(e.get("testo_completo", "") or e.get("testo_completo_originale", "") or "")
        )
        if not sp["dog"] and not sp["cat"]:
            unknown_species.append((i, clamp(e.get("nome", ""), 60)))

    lines.append(f"- Voci con specie sconosciuta: **{len(unknown_species)}/{len(web_entries)}**")
    lines.append("(Queste voci appaiono nei risultati sia per 'cane' che per 'gatto')")
    if unknown_species[:30]:
        lines.extend(render_markdown_table(["idx", "Nome"], unknown_species[:30]))
    if len(unknown_species) > 30:
        lines.append(f"... e altre {len(unknown_species)-30}")

    # ═══ MATRICE RIASSUNTIVA ═══
    lines.append("\n## Matrice raggiungibilità (web entries)")
    both = 0
    search_only = 0
    triage_only = 0
    neither = 0

    no_triage_set = {p[0] for p in no_symptoms_triage}
    blocked_set = {b[0] for b in blocked}

    for i in range(len(web_entries)):
        searchable = i not in blocked_set
        triageable = i not in no_triage_set
        if searchable and triageable:
            both += 1
        elif searchable:
            search_only += 1
        elif triageable:
            triage_only += 1
        else:
            neither += 1

    lines.extend(render_markdown_table(
        ["Canale", "Conteggio", "%"],
        [
            ("Ricerca + Triage", both, f"{round(100*both/len(web_entries))}%"),
            ("Solo ricerca", search_only, f"{round(100*search_only/len(web_entries))}%"),
            ("Solo triage", triage_only, f"{round(100*triage_only/len(web_entries))}%"),
            ("**Irraggiungibili**", neither, f"{round(100*neither/len(web_entries))}%"),
        ]
    ))

    write_report("REPORT_AUDIT_RAGGIUNGIBILITA.md", lines)
    print(f"  Entrambi: {both}, Solo ricerca: {search_only}, Solo triage: {triage_only}, Irraggiungibili: {neither}")


if __name__ == "__main__":
    run()
