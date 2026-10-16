#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase 8a - Aggiunge le fonti Wave 1 al manifest web curate (campi estesi)."""
import json, sys

from bibliography_mapping import MAPPING_SCOPE, validate_unique_source_ids

sys.stdout.reconfigure(encoding="utf-8")
M = "fonti_web_curate_manifest.json"
VON = "2026-06-01"

WAVE1 = [
 {"id":"wsava_vaccination_guidelines_2024","title":"WSAVA Vaccination Guidelines 2024","category":"vaccinazioni","year":2024,
  "url":"https://doi.org/10.1111/jsap.13718","canonical_url":"https://wsava.org/Global-Guidelines/Vaccination-Guidelines/","doi":"10.1111/jsap.13718",
  "priority":"P1","verified_on":"2026-07-31","integration_status":"available-unmapped","source_status":"web-curated",
  "mapping_status":"available-unmapped","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":[],"candidate_entry_ids":["v-a5ff7c7ca326"],"allow_zero_mapping":True,
  "replaces":"guidelines_for_the_vaccination_of_dogs_and_cats",
  "target_sections":["PREVENZIONE","EDUCAZIONE_PROPRIETARIO","FOLLOW_UP"],
  "title_prefixes":["vaccin","immuniz","richiam","core"],
  "require_name_patterns_any":["vaccinazione"],
  "exclude_name_patterns":["epilessia"],
  "keywords":["vaccinazione","vaccino core","vaccino non core","richiamo vaccinale","protocollo vaccinale","immunita"],
  "weighted_terms":{"vaccinazione":10.0,"vaccino":9.0,"richiamo":7.0,"immunizzazione":7.0},
  "per_source_top":20,"min_score":10.0,"notes":"WSAVA VGG 2024, JSAP 65(5):277-316, PMID 38568777. Aggiorna la 2016."},

 {"id":"aaha_anesthesia_monitoring_2020","title":"2020 AAHA Anesthesia and Monitoring Guidelines for Dogs and Cats","category":"anestesia/monitoraggio","year":2020,
  "url":"https://www.aaha.org/resources/2020-aaha-anesthesia-and-monitoring-guidelines-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2020-aaha-anesthesia-and-monitoring-guidelines-for-dogs-and-cats/",
  "priority":"P1","verified_on":VON,"integration_status":"available-unmapped","source_status":"web-curated",
  "mapping_status":"available-unmapped","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":[],"candidate_entry_ids":["v-3cabf4e7964a","v-9e3bdb042c6f"],"allow_zero_mapping":True,
  "target_sections":["CONSIDERAZIONI_CHIRURGICHE","MONITORAGGIO_PAZIENTE","PROCEDURE_DIAGNOSTICHE","TRATTAMENTO"],
  "title_prefixes":["anestes","sedaz","chirurg","perioper"],
  "require_name_patterns_any":["anestesia","sedazione","monitoraggio anestesiologico","perioperatorio"],
  "keywords":["anestesia","monitoraggio anestesiologico","capnografia","pulsossimetria","sedazione","premedicazione"],
  "weighted_terms":{"anestesia":10.0,"monitoraggio":8.0,"sedazione":8.0,"capnografia":7.0},
  "per_source_top":15,"min_score":10.0,"notes":"Standard di anestesia e monitoraggio perioperatorio."},

 {"id":"aafp_isfm_cat_friendly_environment_2022","title":"2022 ISFM/AAFP Cat Friendly Veterinary Environment Guidelines","category":"cat-friendly/ambiente","year":2022,
  "url":"https://journals.sagepub.com/doi/10.1177/1098612X221128763","canonical_url":"https://catvets.com/resource/isfm-aafp-cat-friendly-veterinary-environment-guidelines/",
  "priority":"P2","verified_on":"2026-07-31","integration_status":"available-unmapped","source_status":"web-curated",
  "mapping_status":"available-unmapped","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":[],"candidate_entry_ids":[],"allow_zero_mapping":True,
  "target_sections":["EDUCAZIONE_PROPRIETARIO","ASSISTENZA_INFERMIERISTICA","PREVENZIONE"],
  "title_prefixes":["stress","comportament","ambient","felin"],
  "require_name_patterns_any":["ambiente felino","stress felino","cat friendly","arricchimento ambientale"],
  "exclude_name_patterns":["respiratorio","cardiomiopatia","urinarie"],
  "keywords":["ambiente felino","stress felino","arricchimento ambientale","lettiera","gatto indoor","risorse ambientali"],
  "weighted_terms":{"arricchimento":8.0,"stress":7.0,"ambiente":7.0,"lettiera":7.0},
  "per_source_top":8,"min_score":12.0,"notes":"Distinta dalla Cat Friendly Interaction 2022 (handling)."},

 {"id":"aaha_senior_care_2023","title":"2023 AAHA Senior Care Guidelines for Dogs and Cats","category":"geriatria","year":2023,
  "url":"https://www.aaha.org/resources/2023-aaha-senior-care-guidelines-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2023-aaha-senior-care-guidelines-for-dogs-and-cats/",
  "priority":"P2","verified_on":VON,"integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-bb02309f6116"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "target_sections":["FOLLOW_UP","MONITORAGGIO_PAZIENTE","PREVENZIONE","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["senior","anzian","geriatr","cognit"],
  "require_name_patterns_any":["senior","anziano","geriatria","disfunzione cognitiva"],
  "keywords":["paziente anziano","geriatria","screening senior","qualita di vita","declino cognitivo"],
  "weighted_terms":{"anziano":8.0,"geriatria":9.0,"senior":8.0,"cognitivo":7.0},
  "per_source_top":10,"min_score":11.0,"notes":"Cura del paziente geriatrico cane/gatto."},

 {"id":"aaha_canine_life_stage_2019","title":"2019 AAHA Canine Life Stage Guidelines","category":"prevenzione","year":2019,
  "url":"https://www.aaha.org/resources/life-stage-canine-2019/life-stage-canine-2019-2/","canonical_url":"https://www.aaha.org/resources/life-stage-canine-2019/life-stage-canine-2019-2/",
  "priority":"P2","verified_on":"2026-07-31","integration_status":"available-unmapped","source_status":"web-curated",
  "mapping_status":"available-unmapped","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":[],"candidate_entry_ids":[],"allow_zero_mapping":True,
  "target_sections":["PREVENZIONE","FOLLOW_UP","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["prevenz","screening","benessere","cucciol"],
  "require_name_patterns_any":["fasi della vita","life stage","prevenzione","screening","benessere","cucciolo"],
  "keywords":["fasi della vita","prevenzione","visita di benessere","screening","cure del cucciolo"],
  "weighted_terms":{"prevenzione":7.0,"screening":7.0,"benessere":7.0},
  "per_source_top":6,"min_score":12.0,"notes":"Piano di cure per fasi di vita del cane."},

 {"id":"aaha_aafp_feline_life_stage_2021","title":"2021 AAHA/AAFP Feline Life Stage Guidelines","category":"prevenzione","year":2021,
  "url":"https://journals.sagepub.com/doi/10.1177/1098612X21993657","canonical_url":"https://catvets.com/resource/aaha-aafp-feline-life-stage-guidelines/",
  "priority":"P2","verified_on":"2026-07-31","integration_status":"available-unmapped","source_status":"web-curated",
  "mapping_status":"available-unmapped","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":[],"candidate_entry_ids":[],"allow_zero_mapping":True,
  "target_sections":["PREVENZIONE","FOLLOW_UP","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["prevenz","screening","benessere","gattin","felin"],
  "require_name_patterns_any":["fasi della vita","life stage","prevenzione","screening","benessere","gattino"],
  "exclude_name_patterns":["infezione","diarrea","peritonite","immunodeficienza","leucemia"],
  "keywords":["fasi della vita felina","prevenzione","visita di benessere","screening","cure del gattino"],
  "weighted_terms":{"prevenzione":7.0,"screening":7.0,"felino":6.0},
  "per_source_top":6,"min_score":12.0,"notes":"Piano di cure per fasi di vita del gatto."},

 {"id":"aaha_diabetes_management_2018_2022","title":"AAHA Diabetes Management Guidelines for Dogs and Cats (2018, agg. 2022)","category":"endocrinologia","year":2018,
  "url":"https://www.aaha.org/resources/2018-aaha-diabetes-management-guideline-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2018-aaha-diabetes-management-guideline-for-dogs-and-cats/",
  "priority":"P1","verified_on":VON,"integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-d4016d86e691","v-70a09a4982ea","v-750c3fbd78f2","v-a3f8ca1d4070"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "superseded_by_source_id":"aaha_feline_diabetes_management_2026","supersession_scope":"feline-diabetes-management",
  "target_sections":["TRATTAMENTO","FARMACI_SCELTA","MONITORAGGIO_PAZIENTE","DIETA"],
  "title_prefixes":["diabet","glicem","insulin","chetoacid"],
  "require_name_patterns_any":["diabete mellito","paziente diabetico","chetoacidosi diabetica"],
  "exclude_name_patterns":["diabete insipido","insulinoma"],
  "keywords":["diabete mellito","insulina","glicemia","fruttosamina","chetoacidosi diabetica","curva glicemica"],
  "weighted_terms":{"diabete":10.0,"insulina":9.0,"glicemia":8.0,"chetoacidosi":8.0,"fruttosamina":7.0},
  "per_source_top":10,"min_score":10.0,"notes":"Riferimento canino e storico 2018/agg. 2022. Per la gestione felina è superato dalle 2026 AAHA Diabetes Management Guidelines for Cats; nessuna riattribuzione automatica dei mapping esistenti."},

 {"id":"aaha_feline_diabetes_management_2026","title":"2026 AAHA Diabetes Management Guidelines for Cats","category":"endocrinologia","year":2026,
  "url":"https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/","canonical_url":"https://www.aaha.org/resources/2026-aaha-diabetes-management-guidelines-for-cats/",
  "priority":"P1","verified_on":"2026-07-31","integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-750c3fbd78f2"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "supersedes_source_ids":["aaha_diabetes_management_2018_2022"],"supersession_scope":"feline-diabetes-management",
  "target_sections":["TRATTAMENTO","FARMACI_SCELTA","MONITORAGGIO_PAZIENTE","DIETA","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["diabet","glicem","insulin","chetoacid"],
  "require_name_patterns_any":["diabete mellito","paziente diabetico","chetoacidosi diabetica"],
  "exclude_name_patterns":["cani","chetoacidosi","iperglicemico iperosmolare"],
  "keywords":["diabete mellito felino","inibitori SGLT2","monitoraggio continuo del glucosio","CGM","insulina","glicemia"],
  "weighted_terms":{"diabete mellito":10.0,"SGLT2":10.0,"CGM":9.0,"insulina":8.0,"glicemia":8.0},
  "per_source_top":10,"min_score":10.0,"notes":"Fonte AAHA corrente e specifica per il gatto, pubblicata il 26 aprile 2026; include SGLT2 e CGM. Link topic-level esplicito limitato al diabete mellito felino non complicato; non è evidenza claim-level né validazione veterinaria."},

 {"id":"aaha_selected_endocrinopathies_2023","title":"2023 AAHA Selected Endocrinopathies of Dogs and Cats Guidelines","category":"endocrinologia","year":2023,
  "url":"https://www.aaha.org/resources/2023-aaha-selected-endocrinopathies-of-dogs-and-cats-guidelines/","canonical_url":"https://www.aaha.org/resources/2023-aaha-selected-endocrinopathies-of-dogs-and-cats-guidelines/",
  "priority":"P1","verified_on":VON,"integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-dd7f3dfd85ff"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "target_sections":["ESAMI_EMATOCHIMICI_URINE","ALTRI_TEST_LABORATORIO","TRATTAMENTO","DIAGNOSI"],
  "title_prefixes":["tiroid","ipotiroid","ipertiroid","cushing","addison","adrenocortic","endocrin"],
  "require_name_patterns_any":["ipotiroidismo","ipertiroidismo","iperadrenocorticismo","ipoadrenocorticismo","cushing","addison"],
  "exclude_name_patterns":["disturbi ossei metabolici"],
  "keywords":["ipotiroidismo","ipertiroidismo","iperadrenocorticismo","ipoadrenocorticismo","cortisolo","ACTH","tiroxina"],
  "weighted_terms":{"tiroide":8.0,"cushing":8.0,"addison":8.0,"cortisolo":7.0,"adrenocorticismo":8.0},
  "per_source_top":12,"min_score":10.0,"notes":"Tiroide e surrene cane/gatto."},

 {"id":"acvim_mmvd_2019","title":"ACVIM Consensus Guidelines: Myxomatous Mitral Valve Disease in Dogs (2019)","category":"cardiologia","year":2019,
  "url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC6524084/","canonical_url":"https://onlinelibrary.wiley.com/doi/10.1111/jvim.15488",
  "doi":"10.1111/jvim.15488","pmid":"30974015","pmcid":"PMC6524084",
  "priority":"P1","verified_on":VON,"integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-68eb23ca33ac"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "target_sections":["DIAGNOSTICA_IMMAGINI","TRATTAMENTO","FARMACI_SCELTA","MONITORAGGIO_PAZIENTE"],
  "title_prefixes":["mitral","mmvd","endocardios"],
  "require_name_patterns_any":["mixomatosa della valvola mitrale","valvola mitrale mixomatosa","endocardiosi mitrale","mmvd"],
  "exclude_name_patterns":["displasia","stenosi","cardiomiopatia","insufficienza cardiaca","meccanismi"],
  "keywords":["malattia valvolare mitralica","endocardiosi mitralica","soffio cardiaco","scompenso cardiaco congestizio","pimobendan","rimodellamento cardiaco"],
  "weighted_terms":{"mitralica":10.0,"valvolare":9.0,"scompenso":8.0,"pimobendan":8.0,"soffio":7.0},
  "per_source_top":10,"min_score":10.0,"notes":"Stadiazione ACVIM (B1/B2/C/D) e terapia MMVD."},

 {"id":"acvim_pulmonary_hypertension_2020","title":"ACVIM Consensus Statement: Pulmonary Hypertension in Dogs (2020)","category":"cardiologia","year":2020,
  "url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC7097566/","canonical_url":"https://onlinelibrary.wiley.com/doi/10.1111/jvim.15725",
  "doi":"10.1111/jvim.15725","pmid":"32065428","pmcid":"PMC7097566",
  "priority":"P1","verified_on":"2026-07-31","integration_status":"integrated","source_status":"web-curated",
  "mapping_status":"linked-by-explicit-bibliographic-allowlist","mapping_scope":MAPPING_SCOPE,
  "mapping_allowlist_entry_ids":["v-c7921ed43745"],"candidate_entry_ids":[],"allow_zero_mapping":False,
  "target_sections":["DIAGNOSTICA_IMMAGINI","PROCEDURE_DIAGNOSTICHE","TRATTAMENTO","PROGNOSI"],
  "title_prefixes":["ipertension","polmonar"],
  "require_name_patterns_any":["ipertensione polmonare","pulmonary hypertension"],
  "exclude_name_patterns":["portale","sistemica","distress respiratorio","tromboembolia","tromboembolismo"],
  "keywords":["ipertensione polmonare","pressione arteriosa polmonare","ecocardiografia doppler","dirofilariosi","sildenafil"],
  "weighted_terms":{"polmonare":9.0,"ipertensione":8.0,"doppler":7.0,"sildenafil":7.0},
  "per_source_top":8,"min_score":11.0,"notes":"Diagnosi (Doppler) e gestione ipertensione polmonare."},
]


def merge_wave_sources(manifest, wave_sources=WAVE1):
    src = manifest["sources"]
    # Entrambi i lati sono validati prima di append/update: un input duplicato
    # non puo quindi alterare in memoria ne essere scritto su disco.
    validate_unique_source_ids(src, context="manifest esistente")
    validate_unique_source_ids(wave_sources, context="WAVE1")
    existing = {s.get("id"): s for s in src}
    added = []
    updated = []
    for e in wave_sources:
        if e["id"] not in existing:
            src.append(e)
            added.append(e["id"])
        else:
            current = existing[e["id"]]
            if any(current.get(key) != value for key, value in e.items()):
                current.update(e)
                updated.append(e["id"])
    manifest["sources"] = src
    validate_unique_source_ids(src, context="manifest risultante")
    return added, updated


def main():
    with open(M, encoding="utf-8") as handle:
        manifest = json.load(handle)
    added, updated = merge_wave_sources(manifest)
    # Tutti i gate bloccanti precedono la prima scrittura.
    with open(M, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, ensure_ascii=False, indent=1)
    print("manifest: aggiunte", len(added), "fonti ->", added)
    print("manifest: aggiornate", len(updated), "fonti ->", updated)
    print("totale sources:", len(manifest["sources"]))
    print("id univoci OK")


if __name__ == "__main__":
    main()
