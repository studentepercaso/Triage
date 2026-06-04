#!/usr/bin/env python3
"""
Fix 1: Estrai sintomi dal testo completo per le voci prive di SEGNI_CLINICI
Fix 2: Arricchisci specie per le voci con specie sconosciuta
Agisce direttamente sul web JSON.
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

# Sintomi clinici comuni da cercare nel testo
SYMPTOM_PATTERNS = [
    # GI
    (r'\bvomit[oia]\b', 'vomito'),
    (r'\bdiarr[ei]a\b', 'diarrea'),
    (r'\banoressia\b', 'anoressia'),
    (r'\binappetenza\b', 'anoressia'),
    (r'\bmelena\b', 'melena'),
    (r'\bematemesi\b', 'ematemesi'),
    (r'\bcostipazione\b', 'costipazione'),
    (r'\btenesmo\b', 'tenesmo'),
    (r'\bdisfagia\b', 'disfagia'),
    (r'\brigurgito\b', 'rigurgito'),
    (r'\bptialismo\b', 'ptialismo'),
    (r'\bscialorrea\b', 'scialorrea'),
    (r'\bflatulenza\b', 'flatulenza'),
    # Respiratorio
    (r'\btosse\b', 'tosse'),
    (r'\bdispnea\b', 'dispnea'),
    (r'\btachipnea\b', 'tachipnea'),
    (r'\bstarnuti\b', 'starnuti'),
    (r'\bscolo nasale\b', 'scolo nasale'),
    (r'\brinorrea\b', 'scolo nasale'),
    (r'\bcianosi\b', 'cianosi'),
    (r'\bortopnea\b', 'ortopnea'),
    # Cardiaco
    (r'\btachicardia\b', 'tachicardia'),
    (r'\bbradicardia\b', 'bradicardia'),
    (r'\bsoffio\b', 'soffio cardiaco'),
    (r'\bsincope\b', 'sincope'),
    (r'\bascite\b', 'ascite'),
    (r'\bedema\b', 'edema'),
    # Urinario
    (r'\bpoliuria\b', 'poliuria'),
    (r'\bpolidipsia\b', 'polidipsia'),
    (r'\bpu\s*/\s*pd\b', 'poliuria/polidipsia'),
    (r'\bdisuria\b', 'disuria'),
    (r'\bstranguria\b', 'stranguria'),
    (r'\bollakiuria\b', 'pollachiuria'),
    (r'\bpollachiuria\b', 'pollachiuria'),
    (r'\bematuria\b', 'ematuria'),
    (r'\banuria\b', 'anuria'),
    (r'\boliguria\b', 'oliguria'),
    (r'\bincontinenza urinaria\b', 'incontinenza urinaria'),
    (r'\bperiuria\b', 'periuria'),
    # Neurologico
    (r'\bconvulsion[ei]\b', 'convulsioni'),
    (r'\bcrisi convulsiv[ae]\b', 'convulsioni'),
    (r'\batass[iy]a\b', 'atassia'),
    (r'\bparesi\b', 'paresi'),
    (r'\bparalisi\b', 'paralisi'),
    (r'\btremor[ei]\b', 'tremori'),
    (r'\binclinazione della testa\b', 'head tilt'),
    (r'\bhead tilt\b', 'head tilt'),
    (r'\bnistagmo\b', 'nistagmo'),
    (r'\bdisorientamento\b', 'disorientamento'),
    (r'\bcecit[aà]\b', 'cecita'),
    # Generale
    (r'\bletargia\b', 'letargia'),
    (r'\babbattimento\b', 'letargia'),
    (r'\bdepression[ei]\b', 'depressione'),
    (r'\bfebbre\b', 'febbre'),
    (r'\bipertermia\b', 'ipertermia'),
    (r'\bipotermia\b', 'ipotermia'),
    (r'\bperdita di peso\b', 'perdita di peso'),
    (r'\bdimagrimento\b', 'perdita di peso'),
    (r'\bcachessia\b', 'cachessia'),
    (r'\bdisidratazione\b', 'disidratazione'),
    (r'\bdebolezza\b', 'debolezza'),
    (r'\bcollasso\b', 'collasso'),
    # Cute
    (r'\bprurit[oi]\b', 'prurito'),
    (r'\balopecia\b', 'alopecia'),
    (r'\beritema\b', 'eritema'),
    (r'\bpapul[ae]\b', 'papule'),
    (r'\bpustol[ae]\b', 'pustole'),
    (r'\bsquam[ae]\b', 'squame'),
    (r'\bcrost[ae]\b', 'croste'),
    (r'\bulcer[ae]\b', 'ulcere'),
    (r'\bnoduli?\b', 'noduli'),
    (r'\bscolo auricolare\b', 'scolo auricolare'),
    # Oculare
    (r'\bepifora\b', 'epifora'),
    (r'\bblefarospasmo\b', 'blefarospasmo'),
    (r'\biperemia congiuntivale\b', 'iperemia congiuntivale'),
    (r'\bedema corneale\b', 'edema corneale'),
    (r'\banisocoria\b', 'anisocoria'),
    # Muscoloscheletrico
    (r'\bzoppi[acae]\b', 'zoppia'),
    (r'\bclaudicazione\b', 'zoppia'),
    (r'\blamezia\b', 'zoppia'),
    (r'\brigidita\b', 'rigidita'),
    (r'\btumefazione articolare\b', 'tumefazione articolare'),
    # Ematologico
    (r'\bpetecchi[ae]\b', 'petecchie'),
    (r'\becchimos[ie]\b', 'ecchimosi'),
    (r'\bepistassi\b', 'epistassi'),
    (r'\bittero\b', 'ittero'),
    (r'\bpallore\b', 'pallore mucose'),
    (r'\bmucose pallid[ae]\b', 'pallore mucose'),
    (r'\blinfoadeno\w+\b', 'linfoadenopatia'),
    (r'\bsplenomegalia\b', 'splenomegalia'),
    (r'\bepatomegatia\b', 'epatomegalia'),
    # Addominale
    (r'\bdolore addominale\b', 'dolore addominale'),
    (r'\baddome acuto\b', 'addome acuto'),
    (r'\bdistensione addominale\b', 'distensione addominale'),
]

SPECIES_KW_DOG = r'\b(cane|cani|canina|canino|canine|dog|dogs)\b'
SPECIES_KW_CAT = r'\b(gatto|gatti|felina|felino|feline|cat|cats)\b'


def extract_symptoms_from_text(text, limit=600):
    """Estrae sintomi dal testo completo usando pattern matching."""
    text_norm = norm(text[:5000])
    found = []
    seen = set()
    for pattern, label in SYMPTOM_PATTERNS:
        if re.search(pattern, text_norm) and label not in seen:
            found.append(label)
            seen.add(label)
            if len(found) >= limit:
                break
    return found


def detect_species_from_text(nome, testo):
    blob = norm(f"{nome} {testo[:1500]}")
    has_dog = bool(re.search(SPECIES_KW_DOG, blob))
    has_cat = bool(re.search(SPECIES_KW_CAT, blob))
    return has_dog, has_cat


def run():
    print(f"[{datetime.now():%H:%M:%S}] Fix sintomi e specie nel web JSON...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)

    voci = db["voci"]
    signs_keys = {"SEGNI_CLINICI", "SIGNS", "SEGNI_E_SINTOMI"}
    history_keys = {"ANAMNESI", "HISTORICAL FINDINGS"}
    physical_keys = {"ESAME_OBIETTIVO", "PHYSICAL EXAMINATION FINDINGS"}
    symptom_keys = signs_keys | history_keys | physical_keys

    # ═══ FIX 1: Popola SEGNI_CLINICI mancanti ═══
    fixed_symptoms = 0
    for entry in voci:
        sez = entry.get("sezioni", {})
        has_symptoms = any(k in sez and len(str(sez[k]).strip()) > 20 for k in symptom_keys)
        if has_symptoms:
            continue

        # Solo disease
        if entry.get("tipo_contenuto", "") != "disease":
            continue

        text = str(entry.get("testo_completo", "") or entry.get("testo_completo_originale", "") or "")
        if len(text) < 50:
            continue

        symptoms = extract_symptoms_from_text(text)
        if len(symptoms) >= 2:
            # Crea sezione SEGNI_CLINICI
            sez["SEGNI_CLINICI"] = "Segni clinici: " + ", ".join(symptoms) + "."
            entry["sezioni"] = sez

            # Aggiorna testo_completo
            tc = entry.get("testo_completo", "")
            if tc and "[SEGNI_CLINICI]" not in tc:
                entry["testo_completo"] = f"[SEGNI_CLINICI]\n{sez['SEGNI_CLINICI']}\n\n{tc}"

            fixed_symptoms += 1

    print(f"  SEGNI_CLINICI aggiunti: {fixed_symptoms}")

    # ═══ FIX 2: Arricchisci specie sconosciute ═══
    fixed_species = 0
    for entry in voci:
        nome = entry.get("nome", "")
        testo = str(entry.get("testo_completo", "") or "")
        has_dog, has_cat = detect_species_from_text(nome, testo)

        if not has_dog and not has_cat:
            # Prova a inferire dalla voce stessa
            sez = entry.get("sezioni", {})
            all_text = " ".join(str(v) for v in sez.values())[:3000]
            has_dog2, has_cat2 = detect_species_from_text(nome, all_text)

            if not has_dog2 and not has_cat2:
                # Default: aggiungi "Applicabile a cani e gatti" al testo
                first_key = next(iter(sez), None)
                if first_key and sez[first_key]:
                    sez[first_key] = "Applicabile a cani e gatti. " + str(sez[first_key])
                    entry["sezioni"] = sez
                    fixed_species += 1

    print(f"  Specie arricchite: {fixed_species}")

    # Aggiorna metadata
    db["metadata"]["fix_sintomi_aggiunti"] = fixed_symptoms
    db["metadata"]["fix_specie_arricchite"] = fixed_species
    db["metadata"]["data_fix_sintomi"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    print(f"[{datetime.now():%H:%M:%S}] Salvataggio...")
    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"Done. Sintomi: +{fixed_symptoms}, Specie: +{fixed_species}")


if __name__ == "__main__":
    run()
