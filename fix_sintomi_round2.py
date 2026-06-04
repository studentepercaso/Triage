#!/usr/bin/env python3
"""
Fix sintomi round 2: arricchisce le 202 voci rimanenti senza profilo triage.
- Voci con SEGNI_CLINICI troppo corti: arricchisce dal testo completo
- Voci senza SEGNI_CLINICI: abbassa soglia e amplia pattern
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

# Pattern ampliati (round 2) — include segni meno comuni
SYMPTOM_PATTERNS = [
    # GI
    (r'\bvomit[oia]\b', 'vomito'), (r'\bdiarr[ei]a\b', 'diarrea'),
    (r'\banoressia\b', 'anoressia'), (r'\binappetenza\b', 'anoressia'),
    (r'\bmelena\b', 'melena'), (r'\bematemesi\b', 'ematemesi'),
    (r'\bcostipazione\b', 'costipazione'), (r'\btenesmo\b', 'tenesmo'),
    (r'\bdisfagia\b', 'disfagia'), (r'\brigurgito\b', 'rigurgito'),
    (r'\bscialorrea\b', 'scialorrea'), (r'\bnausea\b', 'nausea'),
    (r'\bgonfiore addominale\b', 'distensione addominale'),
    (r'\bstipsi\b', 'costipazione'), (r'\bileus\b', 'ileo'),
    # Respiratorio
    (r'\btosse\b', 'tosse'), (r'\bdispnea\b', 'dispnea'),
    (r'\btachipnea\b', 'tachipnea'), (r'\bstarnuti\b', 'starnuti'),
    (r'\bscolo nasale\b', 'scolo nasale'), (r'\bcianosi\b', 'cianosi'),
    (r'\bortopnea\b', 'ortopnea'), (r'\brespiro rumoroso\b', 'stridore'),
    (r'\bstridore\b', 'stridore'), (r'\bapnea\b', 'apnea'),
    # Cardiaco
    (r'\btachicardia\b', 'tachicardia'), (r'\bbradicardia\b', 'bradicardia'),
    (r'\bsoffio\b', 'soffio cardiaco'), (r'\bsincope\b', 'sincope'),
    (r'\bascite\b', 'ascite'), (r'\bedema\b', 'edema'),
    (r'\baritmia\b', 'aritmia'), (r'\bpalpitazioni\b', 'aritmia'),
    (r'\bipotensione\b', 'ipotensione'), (r'\bipertensione\b', 'ipertensione'),
    # Urinario
    (r'\bpoliuria\b', 'poliuria'), (r'\bpolidipsia\b', 'polidipsia'),
    (r'\bdisuria\b', 'disuria'), (r'\bstranguria\b', 'stranguria'),
    (r'\bpollachiuria\b', 'pollachiuria'), (r'\bematuria\b', 'ematuria'),
    (r'\banuria\b', 'anuria'), (r'\boliguria\b', 'oliguria'),
    (r'\bincontinenza\b', 'incontinenza'), (r'\bperiuria\b', 'periuria'),
    (r'\bproteinuria\b', 'proteinuria'),
    # Neurologico
    (r'\bconvulsion[ei]\b', 'convulsioni'), (r'\batass[iy]a\b', 'atassia'),
    (r'\bparesi\b', 'paresi'), (r'\bparalisi\b', 'paralisi'),
    (r'\btremor[ei]\b', 'tremori'), (r'\bnistagmo\b', 'nistagmo'),
    (r'\bdisorientamento\b', 'disorientamento'), (r'\bcecit\w\b', 'cecita'),
    (r'\bhead tilt\b', 'head tilt'), (r'\binclinazione della testa\b', 'head tilt'),
    (r'\bstupore?\b', 'stupor'), (r'\bcoma\b', 'coma'),
    (r'\bmiosi\b', 'miosi'), (r'\bmidriasi\b', 'midriasi'),
    (r'\bstrabism\w\b', 'strabismo'), (r'\bdeficit propriocett\w+\b', 'deficit propriocettivo'),
    (r'\btetraparesi\b', 'tetraparesi'), (r'\bparaparesi\b', 'paraparesi'),
    # Generale
    (r'\bletargia\b', 'letargia'), (r'\babbattimento\b', 'letargia'),
    (r'\bdepression[ei]\b', 'depressione'), (r'\bfebbre\b', 'febbre'),
    (r'\bipertermia\b', 'ipertermia'), (r'\bipotermia\b', 'ipotermia'),
    (r'\bperdita di peso\b', 'perdita di peso'), (r'\bdimagrimento\b', 'perdita di peso'),
    (r'\bcachessia\b', 'cachessia'), (r'\bdisidratazione\b', 'disidratazione'),
    (r'\bdebolezza\b', 'debolezza'), (r'\bcollasso\b', 'collasso'),
    (r'\bshock\b', 'shock'), (r'\bintolleranza all.esercizio\b', 'intolleranza esercizio'),
    (r'\bprostrazione\b', 'prostrazione'), (r'\baffaticamento\b', 'affaticamento'),
    (r'\baumento di peso\b', 'aumento peso'), (r'\bobesit\w\b', 'obesita'),
    (r'\bpolifagia\b', 'polifagia'),
    # Cute
    (r'\bprurit[oi]\b', 'prurito'), (r'\balopecia\b', 'alopecia'),
    (r'\beritema\b', 'eritema'), (r'\bpapul[ae]\b', 'papule'),
    (r'\bpustol[ae]\b', 'pustole'), (r'\bulcer[ae]\b', 'ulcere'),
    (r'\bnoduli?\b', 'noduli'), (r'\bdesquamazione\b', 'desquamazione'),
    (r'\bseborrea\b', 'seborrea'), (r'\biperpigmentazione\b', 'iperpigmentazione'),
    (r'\bscolo auricolare\b', 'scolo auricolare'),
    (r'\bdermatite\b', 'dermatite'), (r'\bpioderm\w+\b', 'piodermite'),
    (r'\bscuotimento della testa\b', 'scuotimento testa'),
    (r'\bgrattamento\b', 'prurito'), (r'\bleccamento\b', 'leccamento'),
    # Oculare
    (r'\bepifora\b', 'epifora'), (r'\bblefarospasmo\b', 'blefarospasmo'),
    (r'\banisocoria\b', 'anisocoria'), (r'\buveite\b', 'uveite'),
    (r'\bedema corneale\b', 'edema corneale'), (r'\bbuftalmia\b', 'buftalmia'),
    (r'\bprocidenza\b', 'procidenza'), (r'\bchemosi\b', 'chemosi'),
    (r'\bscolo oculare\b', 'scolo oculare'),
    # Muscoloscheletrico
    (r'\bzoppi[acae]\b', 'zoppia'), (r'\brigidita\b', 'rigidita'),
    (r'\btumefazione\b', 'tumefazione'), (r'\bcrepitio\b', 'crepitio'),
    (r'\bdolore\b', 'dolore'), (r'\balgia\b', 'dolore'),
    # Ematologico
    (r'\bpetecchi[ae]\b', 'petecchie'), (r'\becchimos[ie]\b', 'ecchimosi'),
    (r'\bepistassi\b', 'epistassi'), (r'\bittero\b', 'ittero'),
    (r'\bpallore\b', 'pallore mucose'), (r'\blinfoaden\w+\b', 'linfoadenopatia'),
    (r'\bsplenomegalia\b', 'splenomegalia'), (r'\bepatomegatia\b', 'epatomegalia'),
    (r'\bemorragia\b', 'emorragia'), (r'\btrombocitopenia\b', 'trombocitopenia'),
    (r'\banemia\b', 'anemia'),
    # Addominale
    (r'\bdolore addominale\b', 'dolore addominale'),
    (r'\bdistensione addominale\b', 'distensione addominale'),
    (r'\bmassa addominale\b', 'massa addominale'),
    (r'\bmassa palpabile\b', 'massa palpabile'),
    # Riproduttivo
    (r'\bscolo vaginale\b', 'scolo vaginale'), (r'\bscolo vulvare\b', 'scolo vaginale'),
    (r'\bdistocia\b', 'distocia'), (r'\bgalattorrea\b', 'galattorrea'),
    (r'\bginecomastia\b', 'ginecomastia'),
    # Comportamentale
    (r'\baggressivit\w\b', 'aggressivita'), (r'\bansia\b', 'ansia'),
    (r'\bfobia\b', 'fobia'), (r'\bcompulsiv\w\b', 'comportamento compulsivo'),
    (r'\bvocalizzazione\b', 'vocalizzazione'), (r'\bautomutilazione\b', 'automutilazione'),
    (r'\bpica\b', 'pica'), (r'\bcoprofagia\b', 'coprofagia'),
    (r'\bminzione inappropriata\b', 'minzione inappropriata'),
    (r'\belimin\w+ inappropriat\w\b', 'eliminazione inappropriata'),
    (r'\bmarcatura\b', 'marcatura'),
]


def extract_symptoms(text):
    text_norm = norm(text[:8000])
    found = []
    seen = set()
    for pattern, label in SYMPTOM_PATTERNS:
        if re.search(pattern, text_norm) and label not in seen:
            found.append(label)
            seen.add(label)
    return found


def run():
    print(f"[{datetime.now():%H:%M:%S}] Fix sintomi round 2...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)

    voci = db["voci"]
    symptom_keys = {"SEGNI_CLINICI", "SIGNS", "SEGNI_E_SINTOMI", "ANAMNESI", "ESAME_OBIETTIVO"}
    fixed = 0

    for entry in voci:
        if entry.get("tipo_contenuto", "") != "disease":
            continue

        sez = entry.get("sezioni", {})
        text = str(entry.get("testo_completo", "") or entry.get("testo_completo_originale", "") or "")

        # Check if SEGNI_CLINICI exists but is too short
        existing_segni = str(sez.get("SEGNI_CLINICI", ""))
        has_segni = len(existing_segni.strip()) > 20

        # Check all symptom sections
        all_symptom_text = " ".join(str(sez.get(k, "")) for k in symptom_keys)
        total_symptom_chars = len(all_symptom_text.strip())

        # If good symptoms already exist, skip
        if total_symptom_chars > 200:
            continue

        # Extract from full text + all sections
        all_text = text + " " + " ".join(str(v) for v in sez.values())
        symptoms = extract_symptoms(all_text)

        if not symptoms:
            continue

        # Build enriched SEGNI_CLINICI
        new_content = ", ".join(symptoms) + "."
        if has_segni and len(existing_segni.strip()) < 200:
            # Merge with existing
            # Extract existing symptom list
            existing_symptoms = set()
            for p, label in SYMPTOM_PATTERNS:
                if re.search(p, norm(existing_segni)):
                    existing_symptoms.add(label)
            # Add new ones not already there
            added = [s for s in symptoms if s not in existing_symptoms]
            if added:
                sez["SEGNI_CLINICI"] = existing_segni.rstrip(". ") + ". Inoltre: " + ", ".join(added) + "."
                fixed += 1
        elif not has_segni:
            sez["SEGNI_CLINICI"] = "Segni clinici: " + new_content
            # Also update testo_completo
            tc = entry.get("testo_completo", "")
            if tc and "[SEGNI_CLINICI]" not in tc:
                entry["testo_completo"] = f"[SEGNI_CLINICI]\n{sez['SEGNI_CLINICI']}\n\n{tc}"
            fixed += 1

        entry["sezioni"] = sez

    print(f"  Voci arricchite: {fixed}")

    db["metadata"]["fix_sintomi_round2"] = fixed
    db["metadata"]["data_fix_sintomi_r2"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ")

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print("Done.")


if __name__ == "__main__":
    run()
