#!/usr/bin/env python3
"""
AUDIT 3: Funzionamento filtri — verifica correttezza dei filtri tipo, specie, ricerca.
"""
import sys, os, ast
sys.path.insert(0, os.path.dirname(__file__))
from audit_utils import *
from datetime import datetime

# ═══ Query di test ═══
TEST_QUERIES = [
    ("vomito", ["Vomito", "Gastroenterite", "Pancreatite"]),
    ("diarrea", ["Diarrea", "Gastroenterite", "Parvovirosi"]),
    ("tosse", ["Tosse", "Bronchite", "Tracheite"]),
    ("zoppia", ["Zoppia", "Artrite", "Osteoartrite"]),
    ("anemia", ["Anemia", "IMHA"]),
    ("diabete", ["Diabete mellito", "Diabete insipido"]),
    ("insufficienza renale", ["Insufficienza renale", "CKD", "Malattia renale"]),
    ("epilessia", ["Epilessia", "Convulsioni", "Seizure"]),
    ("dermatite", ["Dermatite", "Atopia", "Piodermite"]),
    ("tumore", ["Tumore", "Neoplasia", "Linfoma"]),
    ("piometra", ["Piometra"]),
    ("parvovirosi", ["Parvovirosi", "Parvovirus"]),
    ("FIP", ["Peritonite infettiva", "FIP"]),
    ("pancreatite", ["Pancreatite"]),
    ("linfoma", ["Linfoma"]),
    ("cushing", ["Iperadrenocorticismo", "Cushing"]),
    ("addison", ["Ipoadrenocorticismo", "Addison"]),
    ("ipertiroidismo", ["Ipertiroidismo"]),
    ("glaucoma", ["Glaucoma"]),
    ("otite", ["Otite"]),
]


def simulate_search(entries, query_norm, mode="all"):
    """Simula il motore di ricerca dell'app (simplified)."""
    results = []
    for i, e in enumerate(entries):
        if is_search_blocked_entry(e):
            continue
        name_norm = normalize_for_search(e.get("nome", ""))
        full_norm = normalize_for_search(
            str(e.get("testo_completo", "") or e.get("testo_completo_originale", "") or "")[:5000]
        )
        name_orig_norm = normalize_for_search(e.get("nome_originale", ""))

        if mode == "name":
            if query_norm in name_norm or query_norm in name_orig_norm:
                results.append((i, e.get("nome", ""), "name"))
        elif mode == "full":
            if query_norm in full_norm:
                results.append((i, e.get("nome", ""), "full"))
        else:  # all
            score = 0
            if query_norm in name_norm:
                score += 3
            if query_norm in name_orig_norm:
                score += 2
            if query_norm in full_norm:
                score += 1
            if score > 0:
                results.append((i, e.get("nome", ""), score))
    return results


def run():
    print(f"[{datetime.now():%H:%M:%S}] AUDIT 3: Funzionamento filtri")

    master = load_master_db()
    web_entries = load_web_db()
    triage_profiles = load_triage_profiles()

    lines = [
        "# Audit Funzionamento Filtri",
        f"Data: {utc_now_iso()}",
        f"Master: {len(master)} | Web: {len(web_entries)} | Triage: {len(triage_profiles)}",
        "",
    ]

    # ═══ CHECK 3.1: Filtro tipo ═══
    lines.append("## 3.1 Filtro tipo_contenuto")

    # Web entries — all should be disease
    web_type_issues = []
    for i, e in enumerate(web_entries):
        declared = e.get("tipo_contenuto", "")
        inferred = infer_content_type(e)
        if declared != "disease":
            web_type_issues.append((i, clamp(e.get("nome",""), 50), declared, "non-disease nel web"))
        elif inferred != "disease":
            web_type_issues.append((i, clamp(e.get("nome",""), 50), declared, f"inferito: {inferred}"))

    lines.append(f"- Web entries non-disease o con tipo inferito diverso: **{len(web_type_issues)}**")
    if web_type_issues[:20]:
        lines.extend(render_markdown_table(
            ["idx", "Nome", "Dichiarato", "Nota"],
            web_type_issues[:20]
        ))

    # Master tipo check
    master_tipo = {}
    for v in master.values():
        t = v.get("tipo_contenuto", "unknown")
        master_tipo[t] = master_tipo.get(t, 0) + 1
    lines.append(f"\nDistribuzione tipo nel master:")
    for t, c in sorted(master_tipo.items()):
        lines.append(f"- {t}: {c}")

    # ═══ CHECK 3.2: Filtro specie ═══
    lines.append("\n## 3.2 Filtro specie")
    sp_stats = {"dog_only": 0, "cat_only": 0, "both": 0, "unknown": 0}
    species_issues = []
    for i, e in enumerate(web_entries):
        nome = e.get("nome", "")
        sp = detect_species(nome, e.get("sezioni", {}),
                           str(e.get("testo_completo", "") or ""))
        nome_low = nome.lower()

        if sp["dog"] and sp["cat"]:
            sp_stats["both"] += 1
        elif sp["dog"]:
            sp_stats["dog_only"] += 1
        elif sp["cat"]:
            sp_stats["cat_only"] += 1
        else:
            sp_stats["unknown"] += 1

        # Check name vs detection mismatch
        name_says_cat = any(k in nome_low for k in ["gatt", "felin", "cat"])
        name_says_dog = any(k in nome_low for k in ["can", "dog"])
        if name_says_cat and not sp["cat"]:
            species_issues.append((i, clamp(nome, 50), "nome dice gatto, detect no"))
        if name_says_dog and not sp["dog"]:
            species_issues.append((i, clamp(nome, 50), "nome dice cane, detect no"))

    lines.append(f"- Solo cane: {sp_stats['dog_only']}")
    lines.append(f"- Solo gatto: {sp_stats['cat_only']}")
    lines.append(f"- Entrambi: {sp_stats['both']}")
    lines.append(f"- **Sconosciuto (falsi positivi): {sp_stats['unknown']}**")
    lines.append(f"- Mismatch nome↔detect: **{len(species_issues)}**")
    if species_issues[:20]:
        lines.extend(render_markdown_table(["idx", "Nome", "Problema"], species_issues[:20]))

    # ═══ CHECK 3.3: Modi ricerca ═══
    lines.append("\n## 3.3 Query di test (20 query × modo 'all')")
    query_results = []
    for query, expected_hits in TEST_QUERIES:
        q_norm = normalize_for_search(query)
        results = simulate_search(web_entries, q_norm, mode="all")
        found_names = [r[1] for r in results[:10]]

        # Check if any expected hit appears
        any_expected = False
        for exp in expected_hits:
            exp_norm = normalize_for_search(exp)
            if any(exp_norm in normalize_for_search(fn) for fn in found_names):
                any_expected = True
                break

        status = "OK" if any_expected else "**MISS**"
        query_results.append((query, len(results), status,
                              clamp(", ".join(found_names[:3]), 60) if found_names else "nessuno"))

    lines.extend(render_markdown_table(
        ["Query", "#Risultati", "Status", "Top 3"],
        query_results
    ))

    miss_count = sum(1 for q in query_results if "MISS" in q[2])
    lines.append(f"\n**{miss_count}/{len(TEST_QUERIES)} query senza risultato atteso**")

    # ═══ CHECK 3.4: Blocco ricerca — voci legitteme bloccate ═══
    lines.append("\n## 3.4 Voci legittime bloccate da isSearchBlockedEntry")
    false_blocks = []
    for i, e in enumerate(web_entries):
        if is_search_blocked_entry(e):
            nome = e.get("nome", "")
            # A "legitimate" disease entry that's blocked
            sez = e.get("sezioni", {})
            real_sez = sum(1 for v in sez.values() if len(str(v).strip()) > 20)
            if real_sez >= 3:
                false_blocks.append((i, clamp(nome, 60), real_sez))

    lines.append(f"- Voci bloccate con ≥3 sezioni reali (probabili falsi positivi): **{len(false_blocks)}**")
    if false_blocks[:20]:
        lines.extend(render_markdown_table(["idx", "Nome", "#Sezioni reali"], false_blocks[:20]))

    # ═══ CHECK 3.5: Filtri triage — matrice combinazioni ═══
    lines.append("\n## 3.5 Matrice filtri triage (specie × età × sesso)")
    combo_rows = []
    for sp_filter in ["dog", "cat"]:
        for age_filter in ["young", "adult", "senior"]:
            for sex_filter in ["male", "female"]:
                count = 0
                for i, e in enumerate(web_entries):
                    sp = detect_species(e.get("nome",""), e.get("sezioni",{}),
                                       str(e.get("testo_completo","") or ""))
                    age = detect_age_profile(e.get("nome",""), e.get("sezioni",{}),
                                            str(e.get("testo_completo","") or ""))
                    sex = detect_sex_profile(e.get("nome",""), e.get("sezioni",{}),
                                            str(e.get("testo_completo","") or ""))
                    if (species_match(sp, sp_filter) and
                        age_match(age, age_filter) and
                        sex_match(sex, sex_filter)):
                        count += 1
                flag = "⚠️ <10" if count < 10 else ("⚠️ <50" if count < 50 else "")
                combo_rows.append((sp_filter, age_filter, sex_filter, count, flag))

    lines.extend(render_markdown_table(
        ["Specie", "Età", "Sesso", "Candidati", "Alert"],
        combo_rows
    ))

    low_combos = sum(1 for r in combo_rows if r[3] < 50)
    lines.append(f"\n**Combinazioni con <50 candidati: {low_combos}/{len(combo_rows)}**")

    write_report("REPORT_AUDIT_FUNZIONAMENTO_FILTRI.md", lines)
    print(f"  Query MISS: {miss_count}/{len(TEST_QUERIES)}, Falsi blocchi: {len(false_blocks)}, Combo scarse: {low_combos}")


if __name__ == "__main__":
    run()
