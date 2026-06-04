#!/usr/bin/env python3
"""
Test di accuratezza diagnostica: simula 10 scenari clinici reali
e verifica se il motore trova la diagnosi corretta nei candidati.

Testa sia la ricerca (nome/testo) che il triage (match sintomi).
"""
import json, re, unicodedata, ast
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
PROFILES = "triage_profili_patologie_v7.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


# ═══ 10 SCENARI CLINICI ═══
SCENARIOS = [
    {
        "id": 1,
        "scenario": "Cane adulto con vomito acuto, diarrea emorragica, letargia, disidratazione grave",
        "species": "dog",
        "symptoms": ["vomito", "diarrea", "letargia", "disidratazione"],
        "expected_diagnoses": ["Parvovirosi", "Parvovirus", "Gastroenterite emorragica", "Pancreatite"],
        "expected_search": "parvovirosi",
    },
    {
        "id": 2,
        "scenario": "Gatto maschio 3 anni, stranguria, anuria, distensione vescicale, bradicardia",
        "species": "cat",
        "symptoms": ["stranguria", "anuria", "distensione", "bradicardia"],
        "expected_diagnoses": ["Ostruzione uretrale", "Cistite idiopatica", "Urolitiasi"],
        "expected_search": "ostruzione uretrale",
    },
    {
        "id": 3,
        "scenario": "Cane anziano con poliuria, polidipsia, alopecia simmetrica, addome pendulo",
        "species": "dog",
        "symptoms": ["poliuria", "polidipsia", "alopecia"],
        "expected_diagnoses": ["Iperadrenocorticismo", "Cushing", "Diabete"],
        "expected_search": "cushing",
    },
    {
        "id": 4,
        "scenario": "Gatto 10 anni, perdita di peso, polifagia, tachicardia, massa cervicale palpabile",
        "species": "cat",
        "symptoms": ["perdita di peso", "polifagia", "tachicardia"],
        "expected_diagnoses": ["Ipertiroidismo"],
        "expected_search": "ipertiroidismo",
    },
    {
        "id": 5,
        "scenario": "Cane razza grande con distensione addominale acuta, conati improduttivi, collasso",
        "species": "dog",
        "symptoms": ["distensione addominale", "vomito", "collasso"],
        "expected_diagnoses": ["Dilatazione gastrica", "GDV", "Torsione"],
        "expected_search": "dilatazione gastrica",
    },
    {
        "id": 6,
        "scenario": "Gatto con dispnea acuta, paralisi arti posteriori, dolore, polsi femorali assenti",
        "species": "cat",
        "symptoms": ["dispnea", "paralisi", "dolore"],
        "expected_diagnoses": ["Tromboembolismo", "FATE", "Tromboembolia aortica"],
        "expected_search": "tromboembolismo aortico",
    },
    {
        "id": 7,
        "scenario": "Cane con convulsioni ripetute senza recupero coscienza, ipertermia",
        "species": "dog",
        "symptoms": ["convulsioni", "ipertermia"],
        "expected_diagnoses": ["Status epilepticus", "Epilessia", "Convulsioni"],
        "expected_search": "status epilepticus",
    },
    {
        "id": 8,
        "scenario": "Cane con pallore mucose, ittero, tachicardia, soffio cardiaco, splenomegalia",
        "species": "dog",
        "symptoms": ["pallore", "ittero", "tachicardia", "splenomegalia"],
        "expected_diagnoses": ["IMHA", "Anemia emolitica", "Anemia immunomediata"],
        "expected_search": "anemia immunomediata",
    },
    {
        "id": 9,
        "scenario": "Cagna intera 8 anni con scolo vulvare purulento, poliuria, polidipsia, febbre",
        "species": "dog",
        "symptoms": ["scolo vaginale", "poliuria", "polidipsia", "febbre"],
        "expected_diagnoses": ["Piometra"],
        "expected_search": "piometra",
    },
    {
        "id": 10,
        "scenario": "Gatto con vomito, ittero, anoressia, febbre, versamento addominale",
        "species": "cat",
        "symptoms": ["vomito", "ittero", "anoressia", "febbre", "ascite"],
        "expected_diagnoses": ["Peritonite infettiva", "FIP", "Colangite", "Lipidosi epatica", "Pancreatite"],
        "expected_search": "peritonite infettiva felina",
    },
]


def test_search(voci, scenario):
    """Test: la ricerca per nome/testo trova la diagnosi attesa?"""
    query = norm(scenario["expected_search"])
    results = []
    for i, v in enumerate(voci):
        nome_n = norm(v.get("nome", ""))
        full_n = norm(str(v.get("testo_completo", "") or "")[:5000])
        name_score = 0
        if query in nome_n:
            name_score = 100
            if nome_n.startswith(query):
                name_score = 120
        full_score = 1 if query in full_n else 0
        score = name_score * 3 + full_score
        if score > 0:
            results.append((score, v.get("nome", "")[:60], i))

    results.sort(reverse=True)
    top3 = results[:3]

    # Check if expected is in top 5
    found = False
    for expected in scenario["expected_diagnoses"]:
        exp_norm = norm(expected)
        for score, nome, idx in results[:5]:
            if exp_norm in norm(nome):
                found = True
                break
        if found:
            break

    return found, top3


def test_triage(profiles, voci, scenario):
    """Test: il triage con i sintomi trova la diagnosi attesa?"""
    # Find profiles that match species and have the symptoms
    candidates = []
    for p in profiles:
        # Species check
        sp = p.get("species", {})
        if isinstance(sp, str):
            try: sp = ast.literal_eval(sp)
            except: sp = {}
        if scenario["species"] == "dog" and not sp.get("dog", False) and (sp.get("dog", False) or sp.get("cat", False)):
            continue
        if scenario["species"] == "cat" and not sp.get("cat", False) and (sp.get("dog", False) or sp.get("cat", False)):
            continue

        # Symptom matching
        card = p.get("cardinal_symptoms") or []
        sec = p.get("secondary_symptoms") or []
        if isinstance(card, str):
            try: card = ast.literal_eval(card)
            except: card = []
        if isinstance(sec, str):
            try: sec = ast.literal_eval(sec)
            except: sec = []

        all_symptoms = set()
        for s in card + sec:
            if isinstance(s, dict):
                all_symptoms.add(norm(s.get("norm", s.get("label", ""))))
            else:
                all_symptoms.add(norm(str(s)))

        # Count matching symptoms
        hits = 0
        for q_sym in scenario["symptoms"]:
            q_norm = norm(q_sym)
            for profile_sym in all_symptoms:
                if q_norm in profile_sym or profile_sym in q_norm:
                    hits += 1
                    break

        if hits > 0:
            candidates.append((hits, p.get("name", "")[:60], p.get("idx", 0)))

    candidates.sort(reverse=True)
    top5 = candidates[:5]

    # Check if expected diagnosis is in top 10
    found = False
    for expected in scenario["expected_diagnoses"]:
        exp_norm = norm(expected)
        for hits, nome, idx in candidates[:10]:
            if exp_norm in norm(nome):
                found = True
                break
        if found:
            break

    return found, top5


def run():
    print(f"[{datetime.now():%H:%M:%S}] Test accuratezza diagnostica")
    print(f"{'='*70}")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        voci = json.load(f)["voci"]
    profiles = json.load(open(PROFILES, "r", encoding="utf-8"))

    search_ok = 0
    triage_ok = 0
    total = len(SCENARIOS)

    for sc in SCENARIOS:
        print(f"\n--- Scenario {sc['id']}: {sc['scenario'][:60]}... ---")
        print(f"    Attesa: {', '.join(sc['expected_diagnoses'][:3])}")

        # Test ricerca
        s_found, s_top3 = test_search(voci, sc)
        status_s = "OK" if s_found else "MISS"
        if s_found:
            search_ok += 1
        print(f"    Ricerca [{status_s}]: query='{sc['expected_search']}'")
        for score, nome, idx in s_top3[:3]:
            print(f"      {score:4d} | {nome}")

        # Test triage
        t_found, t_top5 = test_triage(profiles, voci, sc)
        status_t = "OK" if t_found else "MISS"
        if t_found:
            triage_ok += 1
        print(f"    Triage  [{status_t}]: sintomi={sc['symptoms']}")
        for hits, nome, idx in t_top5[:3]:
            print(f"      {hits} hits | {nome}")

    print(f"\n{'='*70}")
    print(f"RICERCA: {search_ok}/{total} ({round(100*search_ok/total)}%)")
    print(f"TRIAGE:  {triage_ok}/{total} ({round(100*triage_ok/total)}%)")
    print(f"{'='*70}")

    return search_ok, triage_ok


if __name__ == "__main__":
    run()
