#!/usr/bin/env python3
"""
Fix sintomi round 3: arricchisce le ultime 135 voci senza profilo triage.
Usa il nome della voce stessa per inferire sintomi + estrazione aggressiva dal testo.
"""
import json, re, unicodedata
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

# Mapping nome voce → sintomi inferiti (per le voci dove il nome stesso implica i sintomi)
NAME_TO_SYMPTOMS = {
    "anoressia": ["anoressia", "inappetenza", "perdita di peso"],
    "anisocoria": ["anisocoria", "pupille disuguali"],
    "alcalosi metabolica": ["vomito", "debolezza", "aritmia"],
    "acidosi metabolica": ["tachipnea", "letargia", "vomito"],
    "alitosi": ["alitosi", "stomatite"],
    "anemia": ["pallore mucose", "letargia", "tachicardia", "debolezza"],
    "azotemia": ["vomito", "anoressia", "poliuria", "polidipsia", "letargia"],
    "iperfosfatasemia": ["ittero", "vomito", "anoressia"],
    "ipernatremia": ["letargia", "tremori", "convulsioni", "disidratazione"],
    "iponatremia": ["letargia", "vomito", "debolezza", "convulsioni"],
    "iperkaliemia": ["bradicardia", "debolezza", "aritmia"],
    "ipokaliemia": ["debolezza muscolare", "letargia", "aritmia"],
    "ipercalcemia": ["poliuria", "polidipsia", "vomito", "letargia"],
    "ipocalcemia": ["tremori", "convulsioni", "rigidita muscolare"],
    "iperglicemia": ["poliuria", "polidipsia", "perdita di peso"],
    "ipoglicemia": ["debolezza", "tremori", "convulsioni", "collasso"],
    "ittero": ["ittero", "anoressia", "vomito"],
    "ascite": ["ascite", "distensione addominale", "dispnea"],
    "trombocitosi": ["nessun segno specifico", "trombocitosi incidentale"],
    "policitemia": ["mucose iperemiche", "letargia", "convulsioni"],
    "pancitopenia": ["pallore mucose", "febbre", "petecchie", "letargia"],
    "proteinuria": ["edema", "perdita di peso", "possibile asintomatico"],
    "linfoadeno": ["linfoadenopatia", "letargia", "perdita di peso"],
    "splenomegalia": ["distensione addominale", "pallore mucose", "letargia"],
    "epatomegatia": ["distensione addominale", "ittero", "anoressia"],
    "versamento pleurico": ["dispnea", "tachipnea", "tosse", "ortopnea"],
    "versamento pericardico": ["dispnea", "sincope", "ascite", "debolezza"],
    "peritonite": ["dolore addominale", "febbre", "vomito", "distensione addominale"],
    "pneumotorace": ["dispnea acuta", "tachipnea", "cianosi"],
    "edema polmonare": ["dispnea", "tachipnea", "tosse", "cianosi"],
    # Comportamentali
    "aggressione": ["aggressivita", "ringhio", "morso"],
    "aggressivita": ["aggressivita", "ringhio", "morso"],
    "ansia da separazione": ["ansia", "vocalizzazione", "distruzione", "eliminazione inappropriata"],
    "fobia": ["fobia", "ansia", "tremori", "tachicardia", "nascondersi"],
    "compulsiv": ["comportamento ripetitivo", "leccamento eccessivo", "automutilazione"],
    "eliminazione inappropriata": ["minzione inappropriata", "defecazione inappropriata"],
    "sporcare la casa": ["minzione inappropriata", "defecazione inappropriata"],
    "disfunzione cognitiva": ["disorientamento", "alterazione ciclo sonno-veglia", "ansia"],
    "marcatura": ["marcatura urinaria", "comportamento territoriale"],
    # Cardiaco
    "complessi atriali prematuri": ["aritmia", "possibile asintomatico", "sincope"],
    "fibrillazione ventricolare": ["arresto cardiaco", "collasso", "morte improvvisa"],
    "blocco di branca": ["aritmia", "possibile asintomatico", "sincope"],
    "blocco fascicolare": ["aritmia", "possibile asintomatico"],
    # Oncologico
    "adenocarcinoma": ["massa", "perdita di peso", "anoressia", "letargia"],
    "emangiosarcoma": ["distensione addominale", "pallore mucose", "collasso", "debolezza"],
    "osteosarcoma": ["zoppia", "tumefazione ossea", "dolore", "frattura patologica"],
    "melanoma": ["massa pigmentata", "ulcerazione", "sanguinamento"],
    "seminoma": ["tumefazione testicolare", "ginecomastia"],
    "carcinoma": ["massa", "perdita di peso", "anoressia"],
    "sarcoma": ["massa a crescita rapida", "zoppia", "dolore"],
    # Metabolico
    "insufficienza epatica": ["ittero", "vomito", "ascite", "encefalopatia", "coagulopatia"],
    "epatite": ["ittero", "anoressia", "vomito", "letargia"],
    "epatopatia": ["ittero", "anoressia", "vomito", "ascite"],
    "colangite": ["ittero", "febbre", "anoressia", "vomito"],
    "cirrosi": ["ascite", "ittero", "perdita di peso"],
    "shunt portosistemico": ["crescita stentata", "encefalopatia", "vomito", "diarrea"],
    "nefropatia": ["poliuria", "polidipsia", "vomito", "perdita di peso"],
    "glomerulonefrite": ["proteinuria", "edema", "ipertensione"],
    # Altro
    "urolitiasi": ["disuria", "stranguria", "ematuria", "pollachiuria"],
    "disfagia": ["disfagia", "rigurgito", "scialorrea", "perdita di peso"],
    "megaesofago": ["rigurgito", "tosse", "perdita di peso", "polmonite ab ingestis"],
    "colite": ["diarrea", "tenesmo", "ematochezia", "urgenza fecale"],
    "intussuscezione": ["vomito", "diarrea sanguinolenta", "dolore addominale"],
    "torsione splenica": ["distensione addominale", "vomito", "letargia", "pallore mucose"],
}


def infer_symptoms_from_name(nome):
    """Inferisce sintomi dal nome della voce."""
    nome_norm = norm(nome)
    symptoms = []
    for pattern, syms in NAME_TO_SYMPTOMS.items():
        if pattern in nome_norm:
            symptoms.extend(syms)
    return list(dict.fromkeys(symptoms))  # dedup preserving order


def run():
    print(f"[{datetime.now():%H:%M:%S}] Fix sintomi round 3 (name-based)...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)

    voci = db["voci"]
    symptom_keys = {"SEGNI_CLINICI", "SIGNS", "SEGNI_E_SINTOMI", "ANAMNESI", "ESAME_OBIETTIVO"}
    fixed = 0

    for entry in voci:
        if entry.get("tipo_contenuto", "") != "disease":
            continue

        sez = entry.get("sezioni", {})
        # Check if already has good symptoms
        all_symptom_text = " ".join(str(sez.get(k, "")) for k in symptom_keys)
        if len(all_symptom_text.strip()) > 200:
            continue

        nome = entry.get("nome", "")
        symptoms = infer_symptoms_from_name(nome)

        if not symptoms:
            continue

        new_content = ", ".join(symptoms) + "."
        existing = str(sez.get("SEGNI_CLINICI", "")).strip()
        if existing and len(existing) > 20:
            # Merge
            sez["SEGNI_CLINICI"] = existing.rstrip(". ") + ". Inoltre: " + new_content
        else:
            sez["SEGNI_CLINICI"] = "Segni clinici: " + new_content
            tc = entry.get("testo_completo", "")
            if tc and "[SEGNI_CLINICI]" not in tc:
                entry["testo_completo"] = f"[SEGNI_CLINICI]\n{sez['SEGNI_CLINICI']}\n\n{tc}"

        entry["sezioni"] = sez
        fixed += 1

    print(f"  Voci arricchite: {fixed}")

    db["metadata"]["fix_sintomi_round3"] = fixed

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print("Done.")


if __name__ == "__main__":
    run()
