#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fase 8a - Aggiunge le fonti Wave 1 al manifest web curate (campi estesi)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
M = "fonti_web_curate_manifest.json"
VON = "2026-06-01"

WAVE1 = [
 {"id":"wsava_vaccination_guidelines_2024","title":"WSAVA Vaccination Guidelines 2024","category":"vaccinazioni","year":2024,
  "url":"https://doi.org/10.1111/jsap.13718","canonical_url":"https://onlinelibrary.wiley.com/doi/10.1111/jsap.13718",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "replaces":"guidelines_for_the_vaccination_of_dogs_and_cats",
  "target_sections":["PREVENZIONE","EDUCAZIONE_PROPRIETARIO","FOLLOW_UP"],
  "title_prefixes":["vaccin","immuniz","richiam","core"],
  "keywords":["vaccinazione","vaccino core","vaccino non core","richiamo vaccinale","protocollo vaccinale","immunita"],
  "weighted_terms":{"vaccinazione":10.0,"vaccino":9.0,"richiamo":7.0,"immunizzazione":7.0},
  "per_source_top":20,"min_score":10.0,"notes":"WSAVA VGG 2024, JSAP 65(5):277-316, PMID 38568777. Aggiorna la 2016."},

 {"id":"aaha_anesthesia_monitoring_2020","title":"2020 AAHA Anesthesia and Monitoring Guidelines for Dogs and Cats","category":"anestesia/monitoraggio","year":2020,
  "url":"https://www.aaha.org/resources/2020-aaha-anesthesia-and-monitoring-guidelines-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2020-aaha-anesthesia-and-monitoring-guidelines-for-dogs-and-cats/",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["CONSIDERAZIONI_CHIRURGICHE","MONITORAGGIO_PAZIENTE","PROCEDURE_DIAGNOSTICHE","TRATTAMENTO"],
  "title_prefixes":["anestes","sedaz","chirurg","perioper"],
  "keywords":["anestesia","monitoraggio anestesiologico","capnografia","pulsossimetria","sedazione","premedicazione"],
  "weighted_terms":{"anestesia":10.0,"monitoraggio":8.0,"sedazione":8.0,"capnografia":7.0},
  "per_source_top":15,"min_score":10.0,"notes":"Standard di anestesia e monitoraggio perioperatorio."},

 {"id":"aafp_isfm_cat_friendly_environment_2022","title":"2022 AAFP/ISFM Cat Friendly Veterinary Environment Guidelines","category":"cat-friendly/ambiente","year":2022,
  "url":"https://journals.sagepub.com/doi/10.1177/1098612X221128763","canonical_url":"https://catvets.com/guidelines/practice-guidelines/cat-friendly-veterinary-environment-guidelines",
  "priority":"P2","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["EDUCAZIONE_PROPRIETARIO","ASSISTENZA_INFERMIERISTICA","PREVENZIONE"],
  "title_prefixes":["stress","comportament","ambient","felin"],
  "keywords":["ambiente felino","stress felino","arricchimento ambientale","lettiera","gatto indoor","risorse ambientali"],
  "weighted_terms":{"arricchimento":8.0,"stress":7.0,"ambiente":7.0,"lettiera":7.0},
  "per_source_top":8,"min_score":12.0,"notes":"Distinta dalla Cat Friendly Interaction 2022 (handling)."},

 {"id":"aaha_senior_care_2023","title":"2023 AAHA Senior Care Guidelines for Dogs and Cats","category":"geriatria","year":2023,
  "url":"https://www.aaha.org/resources/2023-aaha-senior-care-guidelines-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2023-aaha-senior-care-guidelines-for-dogs-and-cats/",
  "priority":"P2","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["FOLLOW_UP","MONITORAGGIO_PAZIENTE","PREVENZIONE","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["senior","anzian","geriatr","cognit"],
  "keywords":["paziente anziano","geriatria","screening senior","qualita di vita","declino cognitivo"],
  "weighted_terms":{"anziano":8.0,"geriatria":9.0,"senior":8.0,"cognitivo":7.0},
  "per_source_top":10,"min_score":11.0,"notes":"Cura del paziente geriatrico cane/gatto."},

 {"id":"aaha_canine_life_stage_2019","title":"2019 AAHA Canine Life Stage Guidelines","category":"prevenzione","year":2019,
  "url":"https://www.aaha.org/resources/2019-aaha-canine-life-stage-guidelines/","canonical_url":"https://www.aaha.org/resources/2019-aaha-canine-life-stage-guidelines/",
  "priority":"P2","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["PREVENZIONE","FOLLOW_UP","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["prevenz","screening","benessere","cucciol"],
  "keywords":["fasi della vita","prevenzione","visita di benessere","screening","cure del cucciolo"],
  "weighted_terms":{"prevenzione":7.0,"screening":7.0,"benessere":7.0},
  "per_source_top":6,"min_score":12.0,"notes":"Piano di cure per fasi di vita del cane."},

 {"id":"aaha_aafp_feline_life_stage_2021","title":"2021 AAHA/AAFP Feline Life Stage Guidelines","category":"prevenzione","year":2021,
  "url":"https://journals.sagepub.com/doi/10.1177/1098612X21993657","canonical_url":"https://catvets.com/guidelines/practice-guidelines/life-stage-guidelines",
  "priority":"P2","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["PREVENZIONE","FOLLOW_UP","EDUCAZIONE_PROPRIETARIO"],
  "title_prefixes":["prevenz","screening","benessere","gattin","felin"],
  "keywords":["fasi della vita felina","prevenzione","visita di benessere","screening","cure del gattino"],
  "weighted_terms":{"prevenzione":7.0,"screening":7.0,"felino":6.0},
  "per_source_top":6,"min_score":12.0,"notes":"Piano di cure per fasi di vita del gatto."},

 {"id":"aaha_diabetes_management_2018_2022","title":"AAHA Diabetes Management Guidelines for Dogs and Cats (2018, agg. 2022)","category":"endocrinologia","year":2018,
  "url":"https://www.aaha.org/resources/2018-aaha-diabetes-management-guideline-for-dogs-and-cats/","canonical_url":"https://www.aaha.org/resources/2018-aaha-diabetes-management-guideline-for-dogs-and-cats/",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["TRATTAMENTO","FARMACI_SCELTA","MONITORAGGIO_PAZIENTE","DIETA"],
  "title_prefixes":["diabet","glicem","insulin","chetoacid"],
  "keywords":["diabete mellito","insulina","glicemia","fruttosamina","chetoacidosi diabetica","curva glicemica"],
  "weighted_terms":{"diabete":10.0,"insulina":9.0,"glicemia":8.0,"chetoacidosi":8.0,"fruttosamina":7.0},
  "per_source_top":10,"min_score":10.0,"notes":"Gestione del diabete mellito; update 2022."},

 {"id":"aaha_selected_endocrinopathies_2023","title":"2023 AAHA Selected Endocrinopathies of Dogs and Cats Guidelines","category":"endocrinologia","year":2023,
  "url":"https://www.aaha.org/resources/2023-aaha-selected-endocrinopathies-of-dogs-and-cats-guidelines/","canonical_url":"https://www.aaha.org/resources/2023-aaha-selected-endocrinopathies-of-dogs-and-cats-guidelines/",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["ESAMI_EMATOCHIMICI_URINE","ALTRI_TEST_LABORATORIO","TRATTAMENTO","DIAGNOSI"],
  "title_prefixes":["tiroid","ipotiroid","ipertiroid","cushing","addison","adrenocortic","endocrin"],
  "keywords":["ipotiroidismo","ipertiroidismo","iperadrenocorticismo","ipoadrenocorticismo","cortisolo","ACTH","tiroxina"],
  "weighted_terms":{"tiroide":8.0,"cushing":8.0,"addison":8.0,"cortisolo":7.0,"adrenocorticismo":8.0},
  "per_source_top":12,"min_score":10.0,"notes":"Tiroide e surrene cane/gatto."},

 {"id":"acvim_mmvd_2019","title":"ACVIM Consensus Guidelines: Myxomatous Mitral Valve Disease in Dogs (2019)","category":"cardiologia","year":2019,
  "url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC6524084/","canonical_url":"https://onlinelibrary.wiley.com/doi/10.1111/jvim.15488",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["DIAGNOSTICA_IMMAGINI","TRATTAMENTO","FARMACI_SCELTA","MONITORAGGIO_PAZIENTE"],
  "title_prefixes":["mitral","valvol","endocardios","soffio","scompenso","cardiac","insufficienza card"],
  "keywords":["malattia valvolare mitralica","endocardiosi mitralica","soffio cardiaco","scompenso cardiaco congestizio","pimobendan","rimodellamento cardiaco"],
  "weighted_terms":{"mitralica":10.0,"valvolare":9.0,"scompenso":8.0,"pimobendan":8.0,"soffio":7.0},
  "per_source_top":10,"min_score":10.0,"notes":"Stadiazione ACVIM (B1/B2/C/D) e terapia MMVD."},

 {"id":"acvim_pulmonary_hypertension_2020","title":"ACVIM Consensus Statement: Pulmonary Hypertension in Dogs (2020)","category":"cardiologia","year":2020,
  "url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC7517858/","canonical_url":"https://onlinelibrary.wiley.com/doi/10.1111/jvim.15725",
  "priority":"P1","verified_on":VON,"integration_status":"to-integrate","source_status":"web-curated",
  "target_sections":["DIAGNOSTICA_IMMAGINI","PROCEDURE_DIAGNOSTICHE","TRATTAMENTO","PROGNOSI"],
  "title_prefixes":["ipertension","polmonar","dirofilar","cuore polmonar","respir"],
  "keywords":["ipertensione polmonare","pressione arteriosa polmonare","ecocardiografia doppler","dirofilariosi","sildenafil"],
  "weighted_terms":{"polmonare":9.0,"ipertensione":8.0,"doppler":7.0,"sildenafil":7.0},
  "per_source_top":8,"min_score":11.0,"notes":"Diagnosi (Doppler) e gestione ipertensione polmonare."},
]


def main():
    m = json.load(open(M, encoding="utf-8"))
    src = m["sources"]
    existing = {s.get("id") for s in src}
    added = []
    for e in WAVE1:
        if e["id"] not in existing:
            src.append(e)
            added.append(e["id"])
    m["sources"] = src
    json.dump(m, open(M, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("manifest: aggiunte", len(added), "fonti ->", added)
    print("totale sources:", len(src))
    ids = [s.get("id") for s in src]
    assert len(ids) == len(set(ids)), "id duplicati nel manifest!"
    print("id univoci OK")


if __name__ == "__main__":
    main()
