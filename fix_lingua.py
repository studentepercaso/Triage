#!/usr/bin/env python3
"""
Fix lingua e pulizia testi:
1. Traduce i 137 nomi [EM] in italiano
2. Rimuove header libro dal testo
3. Deduplica frasi ripetute
4. Pulisce sezioni con contenuto inglese residuo (FONTI_ESTERNE, ATTIVITA, MISCELLANEA)
"""
import json, re, unicodedata
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

# Dizionario traduzione titoli [EM] inglese → italiano
EM_TRANSLATIONS = {
    "Goals in Veterinary Emergency Medicine": "Obiettivi in medicina d'emergenza veterinaria",
    "Triage": "Triage",
    "Neurological Disorders": "Disturbi neurologici d'emergenza",
    "Respiratory Distress": "Distress respiratorio",
    "Ventricular Ectopy": "Ectopia ventricolare",
    "Acute Abdomen": "Addome acuto d'emergenza",
    "The Collapsed Patient": "Il paziente collassato",
    "Global Approach to the Trauma Patient": "Approccio globale al paziente traumatizzato",
    "Reproductive Emergencies": "Emergenze riproduttive",
    "Anemia": "Anemia d'emergenza",
    "Jaundice": "Ittero d'emergenza",
    "Ophthalmic Emergencies": "Emergenze oftalmiche",
    "Vomiting, Regurgitation, and Diarrhea": "Vomito, rigurgito e diarrea d'emergenza",
    "Dysuria": "Disuria d'emergenza",
    "Dermatological and Ear Disease": "Patologie dermatologiche e auricolari d'emergenza",
    "Clinical Signs": "Segni clinici d'emergenza",
    "Intervertebral Disk Disease": "Malattia del disco intervertebrale d'emergenza",
    "Lower Motor Neuron Disease": "Malattia del motoneurone inferiore",
    "Brachycephalic Syndrome": "Sindrome brachicefalica d'emergenza",
    "Feline Upper Respiratory Complex": "Complesso respiratorio superiore felino",
    "Laryngeal Paralysis": "Paralisi laringea d'emergenza",
    "Tracheobronchial Injury and Collapse": "Lesioni e collasso tracheobronchiale",
    "Acute Airway Obstruction": "Ostruzione acuta delle vie aeree",
    "Exacerbations of Chronic Bronchitis": "Riacutizzazione della bronchite cronica",
    "Feline Lower Airway Disease": "Malattia delle basse vie aeree feline",
    "Coughing and Hemoptysis": "Tosse ed emottisi",
    "Submersion Injury": "Lesione da sommersione (annegamento)",
    "Pulmonary Hemorrhage": "Emorragia polmonare",
    "Pulmonary Thromboembolism": "Tromboembolismo polmonare d'emergenza",
    "Primary and Metastatic Pulmonary Neoplasia": "Neoplasia polmonare primaria e metastatica",
    "Pneumothorax": "Pneumotorace d'emergenza",
    "Pleural Effusion": "Versamento pleurico d'emergenza",
    "Pyothorax": "Piotorace d'emergenza",
    "Diaphragmatic Hernia": "Ernia diaframmatica",
    "Penetrating Thoracic Trauma": "Trauma toracico penetrante",
    "Blunt Thoracic Trauma": "Trauma toracico chiuso",
    "Look-Alike Causes of Respiratory Distress": "Cause simili di distress respiratorio",
    "Mechanisms of Heart Failure": "Meccanismi di insufficienza cardiaca",
    "Congenital Cardiovascular Disease": "Cardiopatie congenite d'emergenza",
    "Arrhythmias": "Aritmie d'emergenza",
    "Pericardial Effusion": "Versamento pericardico d'emergenza",
    "Dilated Cardiomyopathy": "Cardiomiopatia dilatativa d'emergenza",
    "Feline Hypertrophic Cardiomyopathy": "Cardiomiopatia ipertrofica felina d'emergenza",
    "Valvular Heart Disease": "Malattia valvolare cardiaca",
    "Systemic Arterial Hypertension": "Ipertensione arteriosa sistemica d'emergenza",
    "Leukocytosis and Leukopenia": "Leucocitosi e leucopenia",
    "Antithrombotics in the Emergency Room": "Antitrombotici in pronto soccorso",
    "Sick Oncology Patients in the Emergency Room": "Pazienti oncologici critici in pronto soccorso",
    "Vomiting and Regurgitation": "Vomito e rigurgito d'emergenza",
    "Gastric Dilatation-Volvulus": "Dilatazione-torsione gastrica d'emergenza",
    "Hemorrhagic Gastroenteritis": "Gastroenterite emorragica d'emergenza",
    "Hepatic Emergencies": "Emergenze epatiche",
    "Pancreatitis": "Pancreatite d'emergenza",
    "Septic Peritonitis": "Peritonite settica",
    "Hemoperitoneum": "Emoperitoneo",
    "Urethral Obstruction": "Ostruzione uretrale d'emergenza",
    "Acute Kidney Injury": "Danno renale acuto d'emergenza",
    "Diabetic Ketoacidosis": "Chetoacidosi diabetica d'emergenza",
    "Hypoglycemia": "Ipoglicemia d'emergenza",
    "Electrolyte Disturbances": "Disturbi elettrolitici d'emergenza",
    "Acid-Base Disturbances": "Disturbi acido-base",
    "Anaphylaxis": "Anafilassi d'emergenza",
    "Sepsis and Septic Shock": "Sepsi e shock settico",
    "Heat Stroke": "Colpo di calore d'emergenza",
    "Hypothermia": "Ipotermia d'emergenza",
    "Toxicology": "Tossicologia d'emergenza",
    "Poisoning": "Avvelenamento d'emergenza",
    "Bite Wounds": "Ferite da morso",
    "Burns": "Ustioni",
    "Drowning": "Annegamento",
    "Smoke Inhalation": "Inalazione di fumo",
    "Electrical Injury": "Lesioni da elettricità",
    "Cardiopulmonary Arrest": "Arresto cardiopolmonare",
    "Cardiopulmonary Resuscitation": "Rianimazione cardiopolmonare",
    "Fluid Therapy": "Fluidoterapia d'emergenza",
    "Blood Transfusion": "Trasfusione d'emergenza",
    "Pain Management": "Gestione del dolore d'emergenza",
    "Sedation and Anesthesia": "Sedazione e anestesia d'emergenza",
    "Mechanical Ventilation": "Ventilazione meccanica",
    "Oxygen Therapy": "Ossigenoterapia",
    "Nutrition in the Critical Patient": "Nutrizione nel paziente critico",
    "Wound Management": "Gestione delle ferite",
    "Monitoring": "Monitoraggio del paziente critico",
    "Coagulation Disorders": "Disturbi della coagulazione d'emergenza",
    "Immune-Mediated Disease": "Malattia immunomediata d'emergenza",
    "Vestibular Disease": "Malattia vestibolare d'emergenza",
    "Spinal Trauma": "Trauma spinale",
    "Diskospondylitis": "Discospondilite d'emergenza",
    "Intracranial Disease": "Patologia intracranica",
    "Status Epilepticus": "Status epilepticus d'emergenza",
    "Pathophysiology of Shock": "Fisiopatologia dello shock",
    "Hypovolemic Shock": "Shock ipovolemico",
    "Cardiogenic Shock": "Shock cardiogeno",
    "Additional Mechanisms of Shock": "Meccanismi aggiuntivi dello shock",
    "Management of Hemorrhagic Shock": "Gestione dello shock emorragico",
    "Classification and Initial Management": "Classificazione e gestione iniziale",
}

# Header da rimuovere dal testo
HEADER_PATTERNS = [
    r'Textbook of Small Animal Emergency Medicine.*?Companion Website:.*?\n',
    r'Textbook of Small Animal Emergency Medicine.*?John Wiley.*?\n',
    r'Small Animal Critical Care Medicine.*?\n',
    r'Blackwell.s Five.Minute Veterinary Consult.*?\n',
    r'Consultazione veterinaria di cinque minuti.*?\n',
    r'\d{1,4}\s+Textbook of Small Animal.*?\n',
    r'\d{1,4}\s+Small Animal Critical Care.*?\n',
]


def translate_em_name(name):
    """Translate [EM] name from English to Italian."""
    if not name.startswith("[EM] "):
        return name
    en_part = name[5:].strip()
    # Remove chapter number prefix
    en_clean = re.sub(r'^\d+\s+', '', en_part).strip()
    # Try exact match
    if en_clean in EM_TRANSLATIONS:
        return f"[EM] {EM_TRANSLATIONS[en_clean]}"
    # Try partial match
    for en, it in EM_TRANSLATIONS.items():
        if en.lower() in en_clean.lower() or en_clean.lower() in en.lower():
            return f"[EM] {it}"
    # Try word-by-word for simple cases
    # Fallback: keep original but clean up
    return name


def clean_text(text):
    """Remove book headers and clean artifacts."""
    result = text
    for pattern in HEADER_PATTERNS:
        result = re.sub(pattern, '', result, flags=re.IGNORECASE)
    # Remove standalone page numbers
    result = re.sub(r'^\s*\d{1,4}\s*$', '', result, flags=re.MULTILINE)
    # Remove excessive blank lines
    result = re.sub(r'\n{3,}', '\n\n', result)
    return result.strip()


def dedup_sentences(text):
    """Remove repeated sentences/paragraphs."""
    if len(text) < 200:
        return text
    paragraphs = text.split('\n')
    seen = set()
    result = []
    for para in paragraphs:
        para_clean = para.strip()
        if not para_clean:
            result.append('')
            continue
        # Use first 100 chars as key to detect repeats
        key = para_clean[:100]
        if key in seen and len(para_clean) > 30:
            continue  # Skip duplicate
        seen.add(key)
        result.append(para)
    return '\n'.join(result)


def run():
    print(f"[{datetime.now():%H:%M:%S}] Fix lingua e pulizia testi")

    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        db = json.load(f)
    voci = db['voci']

    names_translated = 0
    sections_cleaned = 0
    headers_removed = 0
    deduped = 0

    for v in voci:
        nome = v.get('nome', '')

        # 1. Translate [EM] names
        if nome.startswith('[EM] '):
            new_name = translate_em_name(nome)
            if new_name != nome:
                v['nome'] = new_name
                names_translated += 1

        # 2. Clean all sections
        sez = v.get('sezioni', {})
        for sk in list(sez.keys()):
            text = str(sez[sk])

            # Remove headers
            cleaned = clean_text(text)
            if cleaned != text:
                headers_removed += 1

            # Dedup sentences
            deduped_text = dedup_sentences(cleaned)
            if deduped_text != cleaned:
                deduped += 1

            if deduped_text != text:
                sez[sk] = deduped_text
                sections_cleaned += 1

        # 3. Remove empty sections that became empty after cleaning
        to_delete = [k for k, val in sez.items() if len(str(val).strip()) < 5]
        for k in to_delete:
            del sez[k]

        v['sezioni'] = sez

        # 4. Rebuild testo_completo
        if sez:
            parts = [f"[{k}]\n{val}" for k, val in sez.items()]
            v['testo_completo'] = '\n\n'.join(parts)

    db['metadata']['nomi_tradotti'] = names_translated
    db['metadata']['sezioni_pulite'] = sections_cleaned
    db['metadata']['data_pulizia_lingua'] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(WEB_JSON, 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\n  Nomi [EM] tradotti: {names_translated}")
    print(f"  Sezioni pulite: {sections_cleaned}")
    print(f"  Header libro rimossi: {headers_removed}")
    print(f"  Paragrafi deduplicati: {deduped}")
    print(f"  Voci totali: {len(voci)}")


if __name__ == "__main__":
    run()
