#!/usr/bin/env python3
"""
AUDIT 1: Completezza patologie — verifica che il DB copra le condizioni veterinarie attese.
Confronta contro una checklist di ~300 patologie organizzate per sistema.
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from audit_utils import *
from datetime import datetime

# ═══════════════════════════════════════════════════════════════════════════════
# CHECKLIST: (nome_IT, nome_EN) per sistema — patologie attese in un DB vet completo
# ═══════════════════════════════════════════════════════════════════════════════

EXPECTED = {
    "Cardiologia": [
        ("Cardiomiopatia dilatativa", "Dilated Cardiomyopathy"),
        ("Cardiomiopatia ipertrofica", "Hypertrophic Cardiomyopathy"),
        ("Insufficienza mitralica", "Mitral Valve Disease"),
        ("Stenosi aortica", "Aortic Stenosis"),
        ("Stenosi polmonare", "Pulmonic Stenosis"),
        ("Dotto arterioso pervio", "Patent Ductus Arteriosus"),
        ("Fibrillazione atriale", "Atrial Fibrillation"),
        ("Tachicardia ventricolare", "Ventricular Tachycardia"),
        ("Blocco atrioventricolare", "Atrioventricular Block"),
        ("Versamento pericardico", "Pericardial Effusion"),
        ("Endocardite", "Endocarditis"),
        ("Insufficienza cardiaca congestizia", "Congestive Heart Failure"),
        ("Ipertensione polmonare", "Pulmonary Hypertension"),
        ("Tromboembolismo aortico", "Aortic Thromboembolism"),
        ("Difetto del setto ventricolare", "Ventricular Septal Defect"),
        ("Tetralogia di Fallot", "Tetralogy of Fallot"),
        ("Miocardite", "Myocarditis"),
        ("Sincope", "Syncope"),
    ],
    "Neurologia": [
        ("Epilessia idiopatica", "Idiopathic Epilepsy"),
        ("Status epilepticus", "Status Epilepticus"),
        ("Ernia del disco intervertebrale", "Intervertebral Disc Disease"),
        ("Meningoencefalite", "Meningoencephalitis"),
        ("Sindrome vestibolare", "Vestibular Syndrome"),
        ("Miastenia grave", "Myasthenia Gravis"),
        ("Idrocefalo", "Hydrocephalus"),
        ("Sindrome di Horner", "Horner Syndrome"),
        ("Trauma cranico", "Head Trauma"),
        ("Neoplasia intracranica", "Intracranial Neoplasia"),
        ("Polineuropatia", "Polyneuropathy"),
        ("Paralisi del nervo facciale", "Facial Nerve Paralysis"),
        ("Sindrome della cauda equina", "Cauda Equina Syndrome"),
        ("Spondilomielopatia cervicale", "Cervical Spondylomyelopathy"),
        ("Cimurro", "Canine Distemper"),
    ],
    "Gastroenterologia": [
        ("Gastroenterite", "Gastroenteritis"),
        ("Pancreatite", "Pancreatitis"),
        ("Epatopatia", "Hepatopathy"),
        ("Shunt portosistemico", "Portosystemic Shunt"),
        ("Malattia infiammatoria intestinale", "Inflammatory Bowel Disease"),
        ("Megaesofago", "Megaesophagus"),
        ("Dilatazione-torsione gastrica", "Gastric Dilatation Volvulus"),
        ("Ostruzione intestinale", "Intestinal Obstruction"),
        ("Intussuscezione", "Intussusception"),
        ("Colite", "Colitis"),
        ("Costipazione", "Constipation"),
        ("Megacolon", "Megacolon"),
        ("Insufficienza pancreatica esocrina", "Exocrine Pancreatic Insufficiency"),
        ("Colangite", "Cholangitis"),
        ("Lipidosi epatica", "Hepatic Lipidosis"),
        ("Ulcera gastrica", "Gastric Ulcer"),
        ("Corpo estraneo gastrico", "Gastric Foreign Body"),
        ("Peritonite", "Peritonitis"),
    ],
    "Urologia/Nefrologia": [
        ("Insufficienza renale cronica", "Chronic Kidney Disease"),
        ("Insufficienza renale acuta", "Acute Kidney Injury"),
        ("Urolitiasi", "Urolithiasis"),
        ("Infezione vie urinarie", "Urinary Tract Infection"),
        ("Cistite idiopatica felina", "Feline Idiopathic Cystitis"),
        ("Ostruzione uretrale", "Urethral Obstruction"),
        ("Glomerulonefrite", "Glomerulonephritis"),
        ("Pielonefrite", "Pyelonephritis"),
        ("Uroaddome", "Uroabdomen"),
        ("Incontinenza urinaria", "Urinary Incontinence"),
        ("Uretere ectopico", "Ectopic Ureter"),
        ("Idronefrosi", "Hydronephrosis"),
        ("Proteinuria", "Proteinuria"),
        ("Rene policistico", "Polycystic Kidney Disease"),
        ("Amiloidosi renale", "Renal Amyloidosis"),
    ],
    "Endocrinologia": [
        ("Diabete mellito", "Diabetes Mellitus"),
        ("Ipertiroidismo", "Hyperthyroidism"),
        ("Ipotiroidismo", "Hypothyroidism"),
        ("Iperadrenocorticismo", "Hyperadrenocorticism"),
        ("Ipoadrenocorticismo", "Hypoadrenocorticism"),
        ("Insulinoma", "Insulinoma"),
        ("Feocromocitoma", "Pheochromocytoma"),
        ("Diabete insipido", "Diabetes Insipidus"),
        ("Iperparatiroidismo", "Hyperparathyroidism"),
        ("Ipoparatiroidismo", "Hypoparathyroidism"),
        ("Acromegalia", "Acromegaly"),
        ("Iperaldosteronismo", "Hyperaldosteronism"),
    ],
    "Dermatologia": [
        ("Dermatite atopica", "Atopic Dermatitis"),
        ("Dermatite allergica da pulci", "Flea Allergy Dermatitis"),
        ("Piodermite", "Pyoderma"),
        ("Demodicosi", "Demodicosis"),
        ("Dermatofitosi", "Dermatophytosis"),
        ("Pemfigo", "Pemphigus"),
        ("Lupus", "Lupus"),
        ("Alopecia", "Alopecia"),
        ("Otite esterna", "Otitis Externa"),
        ("Otite media", "Otitis Media"),
        ("Reazione avversa al cibo", "Adverse Food Reaction"),
        ("Seborrea", "Seborrhea"),
        ("Adenite sebacea", "Sebaceous Adenitis"),
        ("Malassezia", "Malassezia Dermatitis"),
        ("Cellulite giovanile", "Juvenile Cellulitis"),
        ("Dermatite acrale da leccamento", "Acral Lick Dermatitis"),
    ],
    "Oncologia": [
        ("Linfoma", "Lymphoma"),
        ("Emangiosarcoma", "Hemangiosarcoma"),
        ("Mastocitoma", "Mast Cell Tumor"),
        ("Osteosarcoma", "Osteosarcoma"),
        ("Melanoma", "Melanoma"),
        ("Fibrosarcoma", "Fibrosarcoma"),
        ("Carcinoma mammario", "Mammary Carcinoma"),
        ("Carcinoma a cellule squamose", "Squamous Cell Carcinoma"),
        ("Adenocarcinoma", "Adenocarcinoma"),
        ("Feocromocitoma", "Pheochromocytoma"),
        ("Carcinoma tiroideo", "Thyroid Carcinoma"),
        ("Carcinoma epatico", "Hepatocellular Carcinoma"),
        ("Tumore testicolare", "Testicular Tumor"),
        ("Carcinoma nasale", "Nasal Carcinoma"),
        ("Carcinoma vescicale", "Transitional Cell Carcinoma"),
        ("Plasmocitoma", "Plasmacytoma"),
        ("Sarcoma dei tessuti molli", "Soft Tissue Sarcoma"),
        ("Tumore delle ghiandole perianali", "Perianal Gland Tumor"),
    ],
    "Muscoloscheletrico": [
        ("Displasia dell'anca", "Hip Dysplasia"),
        ("Displasia del gomito", "Elbow Dysplasia"),
        ("Rottura del legamento crociato", "Cranial Cruciate Ligament Rupture"),
        ("Lussazione della rotula", "Patellar Luxation"),
        ("Osteoartrite", "Osteoarthritis"),
        ("Panosteite", "Panosteitis"),
        ("Osteocondrite dissecante", "Osteochondritis Dissecans"),
        ("Frattura", "Fracture"),
        ("Miosite", "Myositis"),
        ("Polimiosite", "Polymyositis"),
        ("Poliartrite", "Polyarthritis"),
        ("Legg-Calve-Perthes", "Legg-Calve-Perthes Disease"),
    ],
    "Respiratorio": [
        ("Asma felina", "Feline Asthma"),
        ("Bronchite cronica", "Chronic Bronchitis"),
        ("Polmonite", "Pneumonia"),
        ("Versamento pleurico", "Pleural Effusion"),
        ("Pneumotorace", "Pneumothorax"),
        ("Collasso tracheale", "Tracheal Collapse"),
        ("Paralisi laringea", "Laryngeal Paralysis"),
        ("Piotorace", "Pyothorax"),
        ("Sindrome brachicefalica", "Brachycephalic Syndrome"),
        ("Edema polmonare", "Pulmonary Edema"),
        ("Tromboembolismo polmonare", "Pulmonary Thromboembolism"),
        ("Contusione polmonare", "Pulmonary Contusion"),
        ("Aspergillosi nasale", "Nasal Aspergillosis"),
        ("Rinite", "Rhinitis"),
    ],
    "Oftalmologia": [
        ("Glaucoma", "Glaucoma"),
        ("Cataratta", "Cataract"),
        ("Cheratocongiuntivite secca", "Keratoconjunctivitis Sicca"),
        ("Ulcera corneale", "Corneal Ulcer"),
        ("Uveite", "Uveitis"),
        ("Distacco retinico", "Retinal Detachment"),
        ("Entropion", "Entropion"),
        ("Ectropion", "Ectropion"),
        ("Prolasso della ghiandola di Harder", "Cherry Eye"),
        ("Congiuntivite", "Conjunctivitis"),
        ("Lussazione del cristallino", "Lens Luxation"),
        ("Atrofia retinica progressiva", "Progressive Retinal Atrophy"),
    ],
    "Infettive": [
        ("Parvovirosi", "Parvovirus"),
        ("Leptospirosi", "Leptospirosis"),
        ("Ehrlichiosi", "Ehrlichiosis"),
        ("Anaplasmosi", "Anaplasmosis"),
        ("Babesiosi", "Babesiosis"),
        ("Leishmaniosi", "Leishmaniasis"),
        ("Peritonite infettiva felina", "Feline Infectious Peritonitis"),
        ("Immunodeficienza felina", "Feline Immunodeficiency Virus"),
        ("Leucemia felina", "Feline Leukemia Virus"),
        ("Herpesvirus felino", "Feline Herpesvirus"),
        ("Calicivirus felino", "Feline Calicivirus"),
        ("Bordetella", "Bordetella"),
        ("Toxoplasmosi", "Toxoplasmosis"),
        ("Brucellosi", "Brucellosis"),
        ("Dirofilariosi", "Heartworm Disease"),
        ("Giardiasi", "Giardiasis"),
        ("Rickettsiosi", "Rickettsiosis"),
        ("Coccidiosi", "Coccidiosis"),
        ("Borreliosi", "Lyme Disease"),
    ],
    "Ematologia": [
        ("Anemia emolitica immunomediata", "Immune-Mediated Hemolytic Anemia"),
        ("Trombocitopenia", "Thrombocytopenia"),
        ("Coagulazione intravascolare disseminata", "Disseminated Intravascular Coagulation"),
        ("Anemia aplastica", "Aplastic Anemia"),
        ("Policitemia", "Polycythemia"),
        ("Trombocitosi", "Thrombocytosis"),
        ("Leucemia", "Leukemia"),
        ("Malattia di Von Willebrand", "Von Willebrand Disease"),
        ("Pancitopenia", "Pancytopenia"),
        ("Emofilia", "Hemophilia"),
        ("Mielodisplasia", "Myelodysplasia"),
    ],
    "Tossicologia": [
        ("Intossicazione da cioccolato", "Chocolate Toxicosis"),
        ("Intossicazione da rodenticidi", "Rodenticide Toxicosis"),
        ("Intossicazione da xilitolo", "Xylitol Toxicosis"),
        ("Intossicazione da FANS", "NSAID Toxicosis"),
        ("Intossicazione da paracetamolo", "Acetaminophen Toxicosis"),
        ("Intossicazione da uva/uvetta", "Grape/Raisin Toxicosis"),
        ("Intossicazione da glicole etilenico", "Ethylene Glycol Toxicosis"),
        ("Intossicazione da marijuana", "Marijuana Toxicosis"),
        ("Intossicazione da metalli pesanti", "Heavy Metal Toxicosis"),
        ("Intossicazione da organofosfati", "Organophosphate Toxicosis"),
        ("Avvelenamento da piante", "Plant Toxicosis"),
        ("Morso di serpente", "Snake Bite"),
    ],
    "Riproduttivo": [
        ("Piometra", "Pyometra"),
        ("Iperplasia prostatica", "Prostatic Hyperplasia"),
        ("Prostatite", "Prostatitis"),
        ("Criptorchidismo", "Cryptorchidism"),
        ("Distocia", "Dystocia"),
        ("Eclampsia", "Eclampsia"),
        ("Pseudociesi", "Pseudopregnancy"),
        ("Vaginite", "Vaginitis"),
        ("Mastite", "Mastitis"),
        ("Aborto", "Abortion"),
        ("Torsione testicolare", "Testicular Torsion"),
    ],
    "Comportamentale": [
        ("Ansia da separazione", "Separation Anxiety"),
        ("Aggressione", "Aggression"),
        ("Fobia dei rumori", "Noise Phobia"),
        ("Comportamento compulsivo", "Compulsive Behavior"),
        ("Eliminazione inappropriata", "Inappropriate Elimination"),
        ("Pica", "Pica"),
        ("Sindrome da disfunzione cognitiva", "Cognitive Dysfunction Syndrome"),
    ],
}


def run():
    print(f"[{datetime.now():%H:%M:%S}] AUDIT 1: Completezza patologie")

    master = load_master_db()
    web_entries = load_web_db()

    # Build search pools
    master_names = [(k, v.get("nome",""), v.get("nome_originale",""), v.get("tipo_contenuto",""))
                    for k, v in master.items()]
    web_names = [(i, e.get("nome",""), e.get("nome_originale","")) for i, e in enumerate(web_entries)]

    lines = [
        "# Audit Completezza Patologie",
        f"Data: {utc_now_iso()}",
        f"DB Master: {len(master)} voci | Web: {len(web_entries)} voci",
        "",
    ]

    total_expected = 0
    total_found_master = 0
    total_found_web = 0
    total_missing = 0
    system_rows = []
    missing_all = []

    for system, conditions in EXPECTED.items():
        found_m = 0
        found_w = 0
        missing = []

        for name_it, name_en in conditions:
            total_expected += 1
            in_master = any(
                fuzzy_match_name(name_it, mn) or fuzzy_match_name(name_en, mn) or
                fuzzy_match_name(name_it, mo) or fuzzy_match_name(name_en, mo)
                for _, mn, mo, _ in master_names
            )
            in_web = any(
                fuzzy_match_name(name_it, wn) or fuzzy_match_name(name_en, wn) or
                fuzzy_match_name(name_it, wo) or fuzzy_match_name(name_en, wo)
                for _, wn, wo in web_names
            )
            if in_master:
                found_m += 1
            if in_web:
                found_w += 1
            if not in_master and not in_web:
                missing.append(f"{name_it} ({name_en})")
                missing_all.append((system, name_it, name_en))
                total_missing += 1

        total_found_master += found_m
        total_found_web += found_w
        pct_m = round(100 * found_m / len(conditions)) if conditions else 0
        pct_w = round(100 * found_w / len(conditions)) if conditions else 0
        system_rows.append((system, len(conditions), found_m, f"{pct_m}%", found_w, f"{pct_w}%", len(missing)))

        if missing:
            lines.append(f"\n### {system} — mancanti: {len(missing)}")
            for m in missing:
                lines.append(f"- {m}")

    # Summary table
    lines.insert(4, "## Riepilogo per sistema")
    lines.insert(5, "")
    tbl = render_markdown_table(
        ["Sistema", "Attese", "Master", "% Master", "Web", "% Web", "Mancanti"],
        system_rows
    )
    for i, l in enumerate(tbl):
        lines.insert(6 + i, l)

    lines.insert(6 + len(tbl), "")
    lines.insert(7 + len(tbl), f"**Totale: {total_expected} attese, "
                 f"{total_found_master} in master ({round(100*total_found_master/total_expected)}%), "
                 f"{total_found_web} in web ({round(100*total_found_web/total_expected)}%), "
                 f"{total_missing} mancanti da entrambi**")

    # Voci solo in master (disease) ma non in web
    lines.append("\n\n## Voci disease nel master NON presenti nel web")
    master_disease_names = {normalize_for_search(v.get("nome",""))
                           for v in master.values()
                           if v.get("tipo_contenuto") == "disease"}
    web_norm_names = {normalize_for_search(e.get("nome","")) for e in web_entries}
    only_master = sorted(master_disease_names - web_norm_names)
    lines.append(f"Totale: {len(only_master)} voci disease nel master non servite al web")
    for nm in only_master[:50]:
        lines.append(f"- {nm}")
    if len(only_master) > 50:
        lines.append(f"- ... e altre {len(only_master)-50}")

    write_report("REPORT_AUDIT_COMPLETEZZA_PATOLOGIE.md", lines)
    print(f"  Attese: {total_expected}, Master: {total_found_master}, Web: {total_found_web}, Mancanti: {total_missing}")


if __name__ == "__main__":
    run()
