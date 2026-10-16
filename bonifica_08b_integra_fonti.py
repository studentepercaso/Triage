#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fase 8b - Integra nel dataset le fonti Wave 1 con mapping fail-closed.

Le associazioni Wave 1 vengono rigenerate da zero. Una voce è candidabile solo se:
- il nome soddisfa require_name_patterns_any;
- il nome non soddisfa exclude_name_patterns;
- il nome soddisfa title_prefixes;
- esiste almeno una target_section valorizzata;
- lo score informativo usa solo le target_sections, mai nome o testo_completo.

Un candidato non diventa mai un riferimento: la scrittura è autorizzata soltanto da
mapping_allowlist_entry_ids. Le allowlist attestano un collegamento bibliografico a
livello voce, non evidenza claim-level né validazione veterinaria.

Il pass rimuove inoltre due associazioni legacy note come false positive e mantiene
sincronizzati fonti_esterne, sezioni.FONTI_ESTERNE e l'eventuale blocco omonimo in
testo_completo.
"""
import argparse
import json
import sys

from bibliography_mapping import (
    MAPPING_SCOPE,
    canonical_refs,
    name_gate_ok,
    remove_embedded_sections,
    score_target_sections,
    synchronize_entry_sources,
    target_section_text,
    validate_mapping_policy,
    validate_unique_source_ids,
)

sys.stdout.reconfigure(encoding="utf-8")

DB = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
MAN = "fonti_web_curate_manifest.json"
REPORT = "REPORT_MAPPING_FONTI_LINEE_GUIDA_WEB.md"
WAVE1_IDS = {
    "wsava_vaccination_guidelines_2024", "aaha_anesthesia_monitoring_2020",
    "aafp_isfm_cat_friendly_environment_2022", "aaha_senior_care_2023",
    "aaha_canine_life_stage_2019", "aaha_aafp_feline_life_stage_2021",
    "aaha_diabetes_management_2018_2022", "aaha_selected_endocrinopathies_2023",
    "aaha_feline_diabetes_management_2026",
    "acvim_mmvd_2019", "acvim_pulmonary_hypertension_2020",
}
IDENTIFIER_FIELDS = ("doi", "pmid", "pmcid", "isbn")

# Coppie identificate e verificate manualmente nell'audit 2026-07-31.
# Gli id voce rendono la rimozione deterministica e impediscono fuzzy cleanup estesi.
KNOWN_FALSE_MAPPINGS = {
    ("world_small_animal_veterinary_association_global_dental_guidelines", "v-e0583e4cc932"),
    ("guidelines_for_the_vaccination_of_dogs_and_cats", "v-3a88ba8b191a"),
}

# Questa sezione era stata generata esclusivamente dal falso mapping Vaccination ->
# Epilessia. Non contiene testo clinico originario e va rimossa insieme alla fonte.
KNOWN_FALSE_DERIVED_SECTIONS = {
    "v-3a88ba8b191a": {"AGGIORNAMENTI_UE", "AGGIORNAMENTI_UE_INLINE"},
}

def source_catalog_item(source):
    allowlist = source.get("mapping_allowlist_entry_ids") or []
    integration_status = "integrated" if allowlist else "available-unmapped"
    item = {
        "id": source["id"],
        "titolo": source.get("title"),
        "categoria": source.get("category"),
        "url": source.get("url"),
        "canonical_url": source.get("canonical_url"),
        "anno": source.get("year"),
        "source_kind": "web",
        "priorita": source.get("priority"),
        "verified_on": source.get("verified_on"),
        "integration_status": integration_status,
        "mapping_status": source.get("mapping_status"),
        "mapping_scope": source.get("mapping_scope"),
        "mapping_allowlist_entry_ids": allowlist,
        "candidate_entry_ids": source.get("candidate_entry_ids") or [],
        "allow_zero_mapping": bool(source.get("allow_zero_mapping")),
        "superseded_by_source_id": source.get("superseded_by_source_id"),
        "supersedes_source_ids": source.get("supersedes_source_ids") or [],
        "supersession_scope": source.get("supersession_scope"),
        "source_status": source.get("source_status"),
        "replaces": source.get("replaces"),
        "note": source.get("notes"),
        "title_prefixes": source.get("title_prefixes") or [],
        "exclude_name_patterns": source.get("exclude_name_patterns") or [],
        "require_name_patterns_any": source.get("require_name_patterns_any") or [],
        "sezioni_target": source.get("target_sections") or [],
    }
    for field in IDENTIFIER_FIELDS:
        if source.get(field):
            item[field] = source[field]
    return item


def source_ref(source, score, matched):
    ref = {
        "fonte_id": source["id"],
        "titolo": source.get("title"),
        "categoria": source.get("category"),
        "score": round(score, 1),
        "termini": matched,
        "source_kind": "web",
        "url": source.get("url"),
        "anno": source.get("year"),
        "mapping_basis": "explicit-entry-allowlist",
        "mapping_scope": source.get("mapping_scope"),
    }
    for field in IDENTIFIER_FIELDS:
        if source.get(field):
            ref[field] = source[field]
    return ref


def render_source_section(refs):
    lines = []
    for ref in sorted(refs, key=lambda item: item.get("score", 0), reverse=True):
        pages = ref.get("pagine") or []
        location = f"pag. {', '.join(str(page) for page in pages[:6])}" if pages else ("web" if ref.get("url") else "-")
        line = f"- {ref.get('titolo')} - {location}"
        terms = ", ".join(ref.get("termini") or [])
        if terms:
            line += f" - termini: {terms}"
        if ref.get("url"):
            line += f" - {ref.get('url')}"
        lines.append(line)
    return "\n".join(lines).strip()


def refresh_entry_sources(entry):
    refs = canonical_refs(entry.get("fonti_esterne") or [])
    rendered = render_source_section(refs)
    synchronize_entry_sources(entry, refs, rendered)


def build_mapping(db, manifest):
    manifest_sources = manifest.get("sources", [])
    validate_unique_source_ids(manifest_sources, context="manifest Wave 1")
    sources = [source for source in manifest_sources if source.get("id") in WAVE1_IDS]
    found_ids = {source.get("id") for source in sources}
    missing = sorted(WAVE1_IDS - found_ids)
    if missing:
        raise ValueError(f"fonti Wave 1 mancanti nel manifest: {missing}")
    for source in sources:
        validate_mapping_policy(source)

    entries = db.get("voci") or []
    removed_wave1 = 0
    removed_known_false = 0
    for entry in entries:
        entry_id = entry.get("id")
        kept = []
        for ref in (entry.get("fonti_esterne") or []):
            if not isinstance(ref, dict):
                continue
            source_id = ref.get("fonte_id")
            if source_id in WAVE1_IDS:
                removed_wave1 += 1
                continue
            if (source_id, entry_id) in KNOWN_FALSE_MAPPINGS:
                removed_known_false += 1
                continue
            kept.append(ref)
        entry["fonti_esterne"] = kept

        for section_name in KNOWN_FALSE_DERIVED_SECTIONS.get(entry_id, set()):
            sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
            sections.pop(section_name, None)
            entry["sezioni"] = sections
            entry["testo_completo"] = remove_embedded_sections(entry.get("testo_completo"), {section_name})

    catalog = db.get("fonti_catalogo") if isinstance(db.get("fonti_catalogo"), list) else []
    catalog_by_id = {item.get("id"): item for item in catalog if isinstance(item, dict) and item.get("id")}
    entries_by_id = {entry.get("id"): (index, entry) for index, entry in enumerate(entries) if entry.get("id")}
    report_rows = []
    added = 0

    for source in sources:
        source_id = source["id"]
        item = source_catalog_item(source)
        if source_id in catalog_by_id:
            catalog_by_id[source_id].update(item)
        else:
            catalog.append(item)
            catalog_by_id[source_id] = item

        # Lo scoring produce solo candidati per una futura revisione bibliografica.
        # Non è mai usato come autorizzazione a scrivere un riferimento.
        candidates = []
        for index, entry in enumerate(entries):
            if entry.get("tipo_contenuto") == "farmaco":
                continue
            if not name_gate_ok(source, entry.get("nome")):
                continue
            target_text = target_section_text(source, entry)
            if not target_text:
                continue
            score, matched = score_target_sections(source, entry)
            if score >= float(source.get("min_score", 10.0)):
                candidates.append((score, index, matched))

        candidates.sort(reverse=True, key=lambda value: value[0])
        candidates = candidates[: int(source.get("per_source_top", 10))]

        mapped = []
        for entry_id in source.get("mapping_allowlist_entry_ids") or []:
            resolved = entries_by_id.get(entry_id)
            if not resolved:
                raise ValueError(f"{source_id}: entry allowlist inesistente {entry_id}")
            index, entry = resolved
            if entry.get("tipo_contenuto") == "farmaco":
                raise ValueError(f"{source_id}: entry allowlist farmaco non ammessa {entry_id}")
            if not name_gate_ok(source, entry.get("nome")):
                raise ValueError(f"{source_id}: entry allowlist non supera name gate {entry_id}")
            if not target_section_text(source, entry):
                raise ValueError(f"{source_id}: entry allowlist senza target_sections valorizzate {entry_id}")
            score, matched = score_target_sections(source, entry)
            entries[index].setdefault("fonti_esterne", []).append(source_ref(source, score, matched))
            mapped.append((score, index, matched))
            added += 1
        report_rows.append((source, candidates, mapped))

    db["fonti_catalogo"] = catalog
    for entry in entries:
        refresh_entry_sources(entry)

    catalog_ids = {item.get("id") for item in catalog if isinstance(item, dict)}
    used_ids = {
        ref.get("fonte_id")
        for entry in entries
        for ref in (entry.get("fonti_esterne") or [])
        if isinstance(ref, dict) and ref.get("fonte_id")
    }
    orphans = sorted(used_ids - catalog_ids)
    if orphans:
        raise ValueError(f"fonte_id orfani: {orphans}")

    stats = {
        "removed_wave1": removed_wave1,
        "removed_known_false": removed_known_false,
        "added_wave1": added,
        "catalog_count": len(catalog),
        "used_source_count": len(used_ids),
        "orphans": orphans,
    }
    return report_rows, stats


def render_report(report_rows):
    lines = [
        "# Mapping fonti linee guida web -> voci (Wave 1)", "",
        f"Fonti integrate: {len(report_rows)}", "",
        "| Fonte | Categoria | Priorita | Voci collegate |", "|---|---|---|---:|",
    ]
    for source, candidates, mapped in report_rows:
        lines.append(
            f"| {str(source.get('title') or '')[:60]} | {source.get('category')} | "
            f"{source.get('priority')} | {len(mapped)} |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Rigenera mapping bibliografico Wave 1 fail-closed.")
    parser.add_argument("--db", default=DB)
    parser.add_argument("--manifest", default=MAN)
    parser.add_argument("--report", default=REPORT)
    parser.add_argument("--no-report", action="store_true")
    parser.add_argument("--check", action="store_true", help="Calcola e valida senza scrivere file.")
    args = parser.parse_args()

    with open(args.db, encoding="utf-8") as handle:
        db = json.load(handle)
    with open(args.manifest, encoding="utf-8") as handle:
        manifest = json.load(handle)

    report_rows, stats = build_mapping(db, manifest)
    print(json.dumps(stats, ensure_ascii=False, sort_keys=True))
    for source, candidates, mapped in report_rows:
        names = [db["voci"][index].get("nome") for _, index, _ in mapped]
        candidate_names = [db["voci"][index].get("nome") for _, index, _ in candidates]
        print(f"{source['id']}: mapped={len(mapped)} -> {names} | candidates={candidate_names}")

    if args.check:
        print("CHECK OK: nessun file scritto.")
        return

    with open(args.db, "w", encoding="utf-8") as handle:
        json.dump(db, handle, ensure_ascii=False, indent=None)
    if not args.no_report:
        with open(args.report, "w", encoding="utf-8") as handle:
            handle.write(render_report(report_rows))
    print("FASE 8b completata.")


if __name__ == "__main__":
    main()
