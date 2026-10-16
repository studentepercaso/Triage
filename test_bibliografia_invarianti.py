#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gate bloccante per identità, policy e forma canonica della bibliografia."""
import copy
import json
import sys
import tempfile
from pathlib import Path

import bonifica_08b_integra_fonti as mapping
import bonifica_08a_manifest as manifest_update
from aggiorna_db_con_fonti import (
    apply_entry_refs,
    build_web_source_docs,
    merge_ref_lists,
    score_web_entry,
    select_entry_refs,
)
from bibliography_mapping import exact_pattern_match, score_target_sections, token_prefix_match

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / mapping.DB
MANIFEST_PATH = ROOT / mapping.MAN
PH_ID = "acvim_pulmonary_hypertension_2020"
PH_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7097566/"
PH_IDENTIFIERS = {
    "doi": "10.1111/jvim.15725",
    "pmid": "32065428",
    "pmcid": "PMC7097566",
}
OFFICIAL_METADATA = {
    "wsava_vaccination_guidelines_2024": {
        "canonical_url": "https://wsava.org/Global-Guidelines/Vaccination-Guidelines/",
        "doi": "10.1111/jsap.13718",
        "verified_on": "2026-07-31",
    },
    "aaha_canine_life_stage_2019": {
        "url": "https://www.aaha.org/resources/life-stage-canine-2019/life-stage-canine-2019-2/",
        "canonical_url": "https://www.aaha.org/resources/life-stage-canine-2019/life-stage-canine-2019-2/",
        "verified_on": "2026-07-31",
    },
    "aaha_aafp_feline_life_stage_2021": {
        "canonical_url": "https://catvets.com/resource/aaha-aafp-feline-life-stage-guidelines/",
        "verified_on": "2026-07-31",
    },
    "aafp_isfm_cat_friendly_environment_2022": {
        "title": "2022 ISFM/AAFP Cat Friendly Veterinary Environment Guidelines",
        "canonical_url": "https://catvets.com/resource/isfm-aafp-cat-friendly-veterinary-environment-guidelines/",
        "verified_on": "2026-07-31",
    },
    "aaha_feline_diabetes_management_2026": {
        "url": "https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/",
        "canonical_url": "https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/",
        "verified_on": "2026-07-31",
    },
}
MMVD_IDENTIFIERS = {
    "doi": "10.1111/jvim.15488",
    "pmid": "30974015",
    "pmcid": "PMC6524084",
}
WRONG_PMCID = "PMC" + "7517858"
OLD_DIABETES_ID = "aaha_diabetes_management_2018_2022"
FELINE_DIABETES_2026_ID = "aaha_feline_diabetes_management_2026"
FELINE_DIABETES_ENTRY_ID = "v-750c3fbd78f2"

EXPECTED_ALLOWLISTS = {
    "wsava_vaccination_guidelines_2024": [],
    "aaha_anesthesia_monitoring_2020": [],
    "aafp_isfm_cat_friendly_environment_2022": [],
    "aaha_senior_care_2023": ["v-bb02309f6116"],
    "aaha_canine_life_stage_2019": [],
    "aaha_aafp_feline_life_stage_2021": [],
    "aaha_diabetes_management_2018_2022": [
        "v-d4016d86e691", "v-70a09a4982ea", "v-750c3fbd78f2", "v-a3f8ca1d4070",
    ],
    "aaha_feline_diabetes_management_2026": ["v-750c3fbd78f2"],
    "aaha_selected_endocrinopathies_2023": ["v-dd7f3dfd85ff"],
    "acvim_mmvd_2019": ["v-68eb23ca33ac"],
    "acvim_pulmonary_hypertension_2020": ["v-c7921ed43745"],
}
ZERO_MAPPING_IDS = {
    source_id for source_id, entry_ids in EXPECTED_ALLOWLISTS.items() if not entry_ids
}


def refs_by_source(db):
    output = {source_id: [] for source_id in EXPECTED_ALLOWLISTS}
    for entry in db.get("voci", []):
        for ref in entry.get("fonti_esterne") or []:
            source_id = ref.get("fonte_id") if isinstance(ref, dict) else None
            if source_id in output:
                output[source_id].append((entry.get("id"), ref))
    return output


def non_wave_refs(db):
    return {
        entry.get("id"): copy.deepcopy([
            ref for ref in (entry.get("fonti_esterne") or [])
            if isinstance(ref, dict) and ref.get("fonte_id") not in mapping.WAVE1_IDS
        ])
        for entry in db.get("voci", [])
    }


def main():
    failures = []

    def check(label, condition, detail=""):
        print(("[ OK ] " if condition else "[FAIL] ") + label + (f" -> {detail}" if detail else ""))
        if not condition:
            failures.append(label)

    with DB_PATH.open(encoding="utf-8") as handle:
        db = json.load(handle)
    with MANIFEST_PATH.open(encoding="utf-8") as handle:
        manifest = json.load(handle)

    sources = {source.get("id"): source for source in manifest.get("sources", [])}
    catalog = {item.get("id"): item for item in db.get("fonti_catalogo", [])}
    entries = {entry.get("id"): entry for entry in db.get("voci", [])}
    actual_refs = refs_by_source(db)
    check("catalogo fonti totale 34", len(catalog) == 34, str(len(catalog)))
    check("link Wave1 totali 9", sum(len(items) for items in actual_refs.values()) == 9)

    for source_id, fields in OFFICIAL_METADATA.items():
        for field, expected in fields.items():
            manifest_field = "title" if field == "title" else field
            catalog_field = "titolo" if field == "title" else field
            check(
                f"{source_id}: {field} manifest ufficiale",
                sources.get(source_id, {}).get(manifest_field) == expected,
                str(sources.get(source_id, {}).get(manifest_field)),
            )
            check(
                f"{source_id}: {field} catalogo ufficiale",
                catalog.get(source_id, {}).get(catalog_field) == expected,
                str(catalog.get(source_id, {}).get(catalog_field)),
            )

    for source_id, expected_ids in EXPECTED_ALLOWLISTS.items():
        source = sources.get(source_id, {})
        catalog_item = catalog.get(source_id, {})
        expected_status = "integrated" if expected_ids else "available-unmapped"
        expected_mapping_status = (
            "linked-by-explicit-bibliographic-allowlist" if expected_ids else "available-unmapped"
        )
        check(f"{source_id}: allowlist manifest esatta", source.get("mapping_allowlist_entry_ids") == expected_ids)
        check(f"{source_id}: refs DB esatte", [entry_id for entry_id, _ in actual_refs[source_id]] == expected_ids)
        check(f"{source_id}: integration_status manifest", source.get("integration_status") == expected_status)
        check(f"{source_id}: integration_status catalogo", catalog_item.get("integration_status") == expected_status)
        check(f"{source_id}: mapping_status manifest", source.get("mapping_status") == expected_mapping_status)
        check(f"{source_id}: mapping_status catalogo", catalog_item.get("mapping_status") == expected_mapping_status)
        check(f"{source_id}: mapping_scope manifest", source.get("mapping_scope") == mapping.MAPPING_SCOPE)
        check(f"{source_id}: mapping_scope catalogo", catalog_item.get("mapping_scope") == mapping.MAPPING_SCOPE)
        check(
            f"{source_id}: zero mapping opt-in coerente",
            bool(source.get("allow_zero_mapping")) == (source_id in ZERO_MAPPING_IDS),
        )
        check(
            f"{source_id}: allowlist catalogo sincronizzata",
            catalog_item.get("mapping_allowlist_entry_ids") == expected_ids,
        )

        for entry_id, ref in actual_refs[source_id]:
            entry = entries[entry_id]
            check(f"{source_id}->{entry_id}: mapping_basis", ref.get("mapping_basis") == "explicit-entry-allowlist")
            check(f"{source_id}->{entry_id}: name gate", mapping.name_gate_ok(source, entry.get("nome")))
            check(f"{source_id}->{entry_id}: target section presente", bool(mapping.target_section_text(source, entry)))

    candidate_links = []
    for source_id in ZERO_MAPPING_IDS:
        for candidate_id in sources[source_id].get("candidate_entry_ids") or []:
            if any(entry_id == candidate_id for entry_id, _ in actual_refs[source_id]):
                candidate_links.append((source_id, candidate_id))
    check("candidate_entry_ids sono solo informativi", not candidate_links, str(candidate_links))

    old_ids = {entry_id for entry_id, _ in actual_refs[OLD_DIABETES_ID]}
    new_ids = {entry_id for entry_id, _ in actual_refs[FELINE_DIABETES_2026_ID]}
    check(
        "sovrapposizione diabete 2018/2022 e 2026 limitata alla voce felina",
        old_ids & new_ids == {FELINE_DIABETES_ENTRY_ID},
        str(old_ids & new_ids),
    )
    old_source = sources[OLD_DIABETES_ID]
    new_source = sources[FELINE_DIABETES_2026_ID]
    old_catalog = catalog[OLD_DIABETES_ID]
    new_catalog = catalog[FELINE_DIABETES_2026_ID]
    relation_ok = (
        old_source.get("superseded_by_source_id") == FELINE_DIABETES_2026_ID
        and old_source.get("supersession_scope") == "feline-diabetes-management"
        and new_source.get("supersedes_source_ids") == [OLD_DIABETES_ID]
        and new_source.get("supersession_scope") == "feline-diabetes-management"
        and old_catalog.get("superseded_by_source_id") == FELINE_DIABETES_2026_ID
        and old_catalog.get("supersession_scope") == "feline-diabetes-management"
        and new_catalog.get("supersedes_source_ids") == [OLD_DIABETES_ID]
        and new_catalog.get("supersession_scope") == "feline-diabetes-management"
    )
    check("supersessione felina esplicita e sincronizzata", relation_ok)

    source = sources.get(PH_ID, {})
    catalog_item = catalog.get(PH_ID, {})
    check("ACVIM PH URL corretto nel manifest", source.get("url") == PH_URL, str(source.get("url")))
    check("ACVIM PH URL corretto nel catalogo", catalog_item.get("url") == PH_URL, str(catalog_item.get("url")))
    for field, expected in PH_IDENTIFIERS.items():
        check(f"ACVIM PH {field} manifest", source.get(field) == expected, str(source.get(field)))
        check(f"ACVIM PH {field} catalogo", catalog_item.get(field) == expected, str(catalog_item.get(field)))
        ref = actual_refs[PH_ID][0][1] if actual_refs[PH_ID] else {}
        check(f"ACVIM PH {field} ref", ref.get(field) == expected, str(ref.get(field)))

    mmvd_source = sources.get("acvim_mmvd_2019", {})
    mmvd_catalog = catalog.get("acvim_mmvd_2019", {})
    mmvd_ref = actual_refs["acvim_mmvd_2019"][0][1] if actual_refs["acvim_mmvd_2019"] else {}
    for field, expected in MMVD_IDENTIFIERS.items():
        check(f"ACVIM MMVD {field} manifest", mmvd_source.get(field) == expected, str(mmvd_source.get(field)))
        check(f"ACVIM MMVD {field} catalogo", mmvd_catalog.get(field) == expected, str(mmvd_catalog.get(field)))
        check(f"ACVIM MMVD {field} ref", mmvd_ref.get(field) == expected, str(mmvd_ref.get(field)))

    wrong_locations = []
    for path in (DB_PATH, MANIFEST_PATH, ROOT / "bonifica_08a_manifest.py"):
        if WRONG_PMCID in path.read_text(encoding="utf-8"):
            wrong_locations.append(path.name)
    check("PMCID errato assente da sorgenti e DB", not wrong_locations, str(wrong_locations))

    canonical_errors = []
    for entry in db.get("voci", []):
        refs = entry.get("fonti_esterne") or []
        sections = entry.get("sezioni") if isinstance(entry.get("sezioni"), dict) else {}
        rendered = mapping.render_source_section(refs)
        if (sections.get("FONTI_ESTERNE") or "").strip() != rendered:
            canonical_errors.append(f"{entry.get('id')}: section")
        if "[FONTI_ESTERNE]" in str(entry.get("testo_completo") or ""):
            canonical_errors.append(f"{entry.get('id')}: testo_completo")
        source_ids = [ref.get("fonte_id") for ref in refs if isinstance(ref, dict)]
        if len(source_ids) != len(set(source_ids)):
            canonical_errors.append(f"{entry.get('id')}: duplicate refs")
    check("forma canonica fonti_esterne/sections", not canonical_errors, str(canonical_errors[:8]))

    false_pairs_present = []
    for source_id, entry_id in mapping.KNOWN_FALSE_MAPPINGS:
        if any(ref.get("fonte_id") == source_id for ref in entries.get(entry_id, {}).get("fonti_esterne") or []):
            false_pairs_present.append((source_id, entry_id))
    check("mapping falsi Dental/Vaccination rimossi", not false_pairs_present, str(false_pairs_present))

    # Il mapping è idempotente e non altera riferimenti esterni a Wave 1.
    working = copy.deepcopy(db)
    before_non_wave = non_wave_refs(working)
    mapping.build_mapping(working, manifest)
    check("riferimenti non-Wave1 preservati", non_wave_refs(working) == before_non_wave)
    first = json.dumps(working, ensure_ascii=False, sort_keys=True)
    mapping.build_mapping(working, manifest)
    second = json.dumps(working, ensure_ascii=False, sort_keys=True)
    check("build_mapping idempotente", first == second)

    # Regressioni semantiche: exact non è prefix e lo score non legge il nome.
    check("matcher exact non interpreta stem", not exact_pattern_match("Vaccinazione", "vaccin"))
    check("matcher prefix resta esplicito", token_prefix_match("Vaccinazione", "vaccin"))
    score, _ = score_target_sections(
        {"target_sections": ["TRATTAMENTO"], "weighted_terms": {"sildenafil": 7.0}},
        {"nome": "Sildenafil", "sezioni": {"TRATTAMENTO": "Terapia di supporto."}},
    )
    check("nome escluso dallo score claim-section", score == 0.0, str(score))

    # I due generatori devono produrre score e termini identici sulle allowlist.
    web_docs = {doc.source_id: doc for doc in build_web_source_docs(MANIFEST_PATH)}
    scorer_mismatches = []
    for source_id, entry_ids in EXPECTED_ALLOWLISTS.items():
        source = sources[source_id]
        doc = web_docs[source_id]
        for entry_id in entry_ids:
            expected_score = score_target_sections(source, entries[entry_id])
            actual_score = score_web_entry(doc, entries[entry_id])
            if actual_score != expected_score:
                scorer_mismatches.append((source_id, entry_id, expected_score, actual_score))
    check("scorer condiviso identico tra i due generatori", not scorer_mismatches, str(scorer_mismatches))

    # Il generatore generale deve applicare la stessa policy fail-closed di 08b.
    invalid_manifest = copy.deepcopy(manifest)
    invalid_source = next(
        source for source in invalid_manifest["sources"]
        if source.get("mapping_allowlist_entry_ids")
    )
    invalid_source["integration_status"] = "available-unmapped"
    general_pipeline_rejected_invalid_policy = False
    with tempfile.TemporaryDirectory() as temp_dir:
        invalid_path = Path(temp_dir) / "invalid-manifest.json"
        invalid_path.write_text(json.dumps(invalid_manifest, ensure_ascii=False), encoding="utf-8")
        try:
            build_web_source_docs(invalid_path)
        except ValueError:
            general_pipeline_rejected_invalid_policy = True
    check(
        "pipeline generale rifiuta allowlist con status contraddittorio",
        general_pipeline_rejected_invalid_policy,
    )

    # Un source_id duplicato deve fallire prima di ogni mutazione sia nel pass
    # che aggiorna il manifest, sia nei due generatori che lo consumano.
    duplicate_manifest = copy.deepcopy(manifest)
    duplicate_manifest["sources"].append(copy.deepcopy(duplicate_manifest["sources"][0]))
    duplicate_before = copy.deepcopy(duplicate_manifest)
    update_rejected_duplicate = False
    mapping_rejected_duplicate = False
    general_rejected_duplicate = False
    try:
        manifest_update.merge_wave_sources(duplicate_manifest)
    except ValueError:
        update_rejected_duplicate = True
    try:
        mapping.build_mapping(copy.deepcopy(db), duplicate_manifest)
    except ValueError:
        mapping_rejected_duplicate = True
    with tempfile.TemporaryDirectory() as temp_dir:
        duplicate_path = Path(temp_dir) / "duplicate-manifest.json"
        duplicate_path.write_text(json.dumps(duplicate_manifest, ensure_ascii=False), encoding="utf-8")
        try:
            build_web_source_docs(duplicate_path)
        except ValueError:
            general_rejected_duplicate = True
    check("08a rifiuta source_id duplicato", update_rejected_duplicate)
    check("08a non muta manifest duplicato", duplicate_manifest == duplicate_before)
    check("08b rifiuta source_id duplicato", mapping_rejected_duplicate)
    check("pipeline generale rifiuta source_id duplicato", general_rejected_duplicate)

    # --replace-existing-refs deve poter applicare refs=[] e rimuovere ogni vista stale.
    sample = {
        "fonti_esterne": [{"fonte_id": "stale", "titolo": "Stale"}],
        "sezioni": {"DEFINIZIONE": "Test", "FONTI_ESTERNE": "stale"},
        "testo_completo": (
            "[DEFINIZIONE]\nTest\n\n[FONTI_ESTERNE]\nstale\n\n"
            "[FONTI_ESTERNE]\nduplicato"
        ),
    }
    apply_entry_refs(sample, [], {})
    replace_ok = (
        "fonti_esterne" not in sample
        and "FONTI_ESTERNE" not in sample.get("sezioni", {})
        and "[FONTI_ESTERNE]" not in sample.get("testo_completo", "")
        and sample.get("sezioni", {}).get("DEFINIZIONE") == "Test"
    )
    check("replace refs vuote rimuove refs/sezione/blocchi duplicati", replace_ok, str(sample))

    # Il merge generale non deve ridurre la shape a un elenco chiuso di campi.
    existing_ref = {
        "fonte_id": "custom-source",
        "titolo": "Titolo",
        "url": "https://example.invalid/old",
        "mapping_basis": "explicit-entry-allowlist",
        "mapping_scope": "entry-topic",
        "claim_id": "claim-1",
        "locator": "p. 3",
        "metadata": {"review": {"status": "approved"}},
        "score": 3.0,
        "pagine": [1],
        "termini": ["vecchio"],
    }
    new_ref = {
        "fonte_id": "custom-source",
        "url": "https://example.invalid/current",
        "doi": "10.0000/example",
        "mapping_basis": "explicit-entry-allowlist-v2",
        "mapping_scope": "entry-topic-v2",
        "score": 4.0,
        "pagine": [2],
        "termini": ["nuovo"],
    }
    merged_ref = merge_ref_lists([existing_ref], [new_ref])[0]
    metadata_merge_ok = (
        merged_ref.get("claim_id") == "claim-1"
        and merged_ref.get("locator") == "p. 3"
        and merged_ref.get("metadata") == existing_ref["metadata"]
        and merged_ref.get("metadata") is not existing_ref["metadata"]
        and merged_ref.get("url") == new_ref["url"]
        and merged_ref.get("doi") == new_ref["doi"]
        and merged_ref.get("mapping_basis") == new_ref["mapping_basis"]
        and merged_ref.get("mapping_scope") == new_ref["mapping_scope"]
        and merged_ref.get("pagine") == [1, 2]
        and merged_ref.get("termini") == ["vecchio", "nuovo"]
    )
    check("merge refs preserva provenance, locator e metadati arbitrari", metadata_merge_ok, str(merged_ref))
    check("merge refs non-Wave senza nuovi dati e byte-equivalente", merge_ref_lists([existing_ref], []) == [existing_ref])
    merged_pipeline_refs = select_entry_refs(
        [existing_ref], [new_ref], replace_existing_refs=False
    )
    replaced_pipeline_refs = select_entry_refs(
        [existing_ref], [new_ref], replace_existing_refs=True
    )
    check("pipeline generale merge usa il merge lossless", merged_pipeline_refs == [merged_ref])
    check("pipeline generale replace usa solo refs nuove", replaced_pipeline_refs == [new_ref])
    check("pipeline generale replace copia le refs", replaced_pipeline_refs[0] is not new_ref)

    print("\nRISULTATO:", "TUTTE LE INVARIANTI BIBLIOGRAFICHE OK" if not failures else f"{len(failures)} FAIL -> {failures}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
