#!/usr/bin/env python3
"""
Test su 50 casi clinici reali — verifica se il triage trova la diagnosi corretta.
Simula il flusso: sintomi presenti + assenti → ranking candidati.
"""
import json, re, unicodedata, ast, collections
from datetime import datetime

PROFILES = "triage_profili_patologie_v7.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s_]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

# ═══════════════════════════════════════════════════════════════
# 50 CASI CLINICI — variegati per sistema, specie, gravità
# ═══════════════════════════════════════════════════════════════

CASES = [
    # ── GASTROENTEROLOGIA ──
    {"id": 1, "name": "Parvovirosi cucciolo", "species": "dog",
     "present": ["vomito", "diarrea", "letargia", "disidratazione", "febbre", "anoressia"],
     "absent": ["tosse", "zoppia", "prurito", "convulsioni"],
     "target": "Parvovirus"},
    {"id": 2, "name": "Pancreatite acuta cane", "species": "dog",
     "present": ["vomito", "dolore_addominale", "anoressia", "letargia", "disidratazione"],
     "absent": ["diarrea", "tosse", "zoppia", "convulsioni"],
     "target": "Pancreatite"},
    {"id": 3, "name": "Pancreatite gatto", "species": "cat",
     "present": ["anoressia", "letargia", "vomito", "disidratazione"],
     "absent": ["diarrea", "tosse", "prurito"],
     "target": "Pancreatite"},
    {"id": 4, "name": "GDV cane grande", "species": "dog",
     "present": ["distensione", "vomito", "collasso", "tachicardia", "salivazione"],
     "absent": ["diarrea", "febbre", "zoppia", "prurito"],
     "target": "Dilatazione gastrica"},
    {"id": 5, "name": "Corpo estraneo GI", "species": "dog",
     "present": ["vomito", "anoressia", "letargia", "dolore_addominale"],
     "absent": ["diarrea", "febbre", "tosse"],
     "target": "Ostruzione"},
    {"id": 6, "name": "IBD cane", "species": "dog",
     "present": ["vomito", "diarrea", "perdita_peso", "anoressia"],
     "absent": ["febbre", "zoppia", "convulsioni"],
     "target": "infiammatoria intestinale"},
    {"id": 7, "name": "Lipidosi epatica gatto", "species": "cat",
     "present": ["anoressia", "ittero", "letargia", "perdita_peso", "vomito"],
     "absent": ["diarrea", "tosse", "prurito"],
     "target": "Lipidosi"},
    {"id": 8, "name": "Shunt portosistemico cucciolo", "species": "dog",
     "present": ["vomito", "letargia", "convulsioni", "perdita_peso"],
     "absent": ["diarrea", "tosse", "prurito"],
     "target": "Shunt"},
    # ── UROLOGIA / NEFROLOGIA ──
    {"id": 9, "name": "Ostruzione uretrale gatto", "species": "cat",
     "present": ["stranguria", "anuria", "bradicardia", "letargia", "vomito"],
     "absent": ["diarrea", "tosse", "zoppia"],
     "target": "Ostruzione uretrale"},
    {"id": 10, "name": "CKD gatto anziano", "species": "cat",
     "present": ["poliuria", "polidipsia", "perdita_peso", "vomito", "anoressia"],
     "absent": ["diarrea", "tosse", "convulsioni"],
     "target": "renale cronica"},
    {"id": 11, "name": "AKI cane", "species": "dog",
     "present": ["vomito", "anoressia", "letargia", "oliguria", "disidratazione"],
     "absent": ["diarrea", "tosse", "zoppia"],
     "target": "renale acuta"},
    {"id": 12, "name": "Cistite idiopatica felina", "species": "cat",
     "present": ["pollachiuria", "ematuria", "periuria", "stranguria"],
     "absent": ["vomito", "diarrea", "letargia"],
     "target": "idiopatica delle basse vie"},
    {"id": 13, "name": "UTI cane femmina", "species": "dog",
     "present": ["pollachiuria", "disuria", "ematuria"],
     "absent": ["vomito", "diarrea", "letargia", "febbre"],
     "target": "Infezione del tratto urinario"},
    # ── ENDOCRINOLOGIA ──
    {"id": 14, "name": "Cushing cane", "species": "dog",
     "present": ["poliuria", "polidipsia", "polifagia", "alopecia", "distensione"],
     "absent": ["vomito", "diarrea", "convulsioni", "zoppia"],
     "target": "Iperadrenocorticismo"},
    {"id": 15, "name": "Addison cane", "species": "dog",
     "present": ["vomito", "diarrea", "letargia", "debolezza", "collasso", "bradicardia"],
     "absent": ["tosse", "prurito", "zoppia"],
     "target": "Ipoadrenocorticismo"},
    {"id": 16, "name": "Ipertiroidismo gatto", "species": "cat",
     "present": ["perdita_peso", "polifagia", "tachicardia", "poliuria", "polidipsia"],
     "absent": ["letargia", "convulsioni", "zoppia"],
     "target": "Ipertiroidismo"},
    {"id": 17, "name": "Diabete mellito cane", "species": "dog",
     "present": ["poliuria", "polidipsia", "perdita_peso", "polifagia"],
     "absent": ["vomito", "diarrea", "convulsioni"],
     "target": "Diabete mellito"},
    {"id": 18, "name": "DKA gatto", "species": "cat",
     "present": ["vomito", "anoressia", "letargia", "disidratazione", "tachipnea"],
     "absent": ["diarrea", "convulsioni", "zoppia"],
     "target": "Diabete mellito con chetoacidosi"},
    {"id": 19, "name": "Ipotiroidismo cane", "species": "dog",
     "present": ["letargia", "alopecia", "obesita", "debolezza"],
     "absent": ["vomito", "diarrea", "convulsioni", "poliuria"],
     "target": "Ipotiroidismo"},
    # ── CARDIOLOGIA ──
    {"id": 20, "name": "CHF cane MVD", "species": "dog",
     "present": ["tosse", "dispnea", "intolleranza_esercizio", "tachicardia", "soffio"],
     "absent": ["vomito", "diarrea", "zoppia"],
     "target": "Degenerativa valvolare"},
    {"id": 21, "name": "HCM gatto", "species": "cat",
     "present": ["dispnea", "tachicardia", "soffio", "letargia"],
     "absent": ["vomito", "diarrea", "convulsioni"],
     "target": "Cardiomiopatia ipertrofica"},
    {"id": 22, "name": "FATE gatto", "species": "cat",
     "present": ["paralisi", "dispnea", "tachicardia"],
     "absent": ["vomito", "diarrea", "febbre", "convulsioni"],
     "target": "Tromboembolismo"},
    {"id": 23, "name": "Versamento pericardico cane", "species": "dog",
     "present": ["ascite", "debolezza", "sincope", "tachicardia"],
     "absent": ["vomito", "tosse", "convulsioni"],
     "target": "pericardio"},
    # ── NEUROLOGIA ──
    {"id": 24, "name": "Status epilepticus cane", "species": "dog",
     "present": ["convulsioni", "ipertermia", "salivazione"],
     "absent": ["vomito", "diarrea", "zoppia"],
     "target": "epilep"},
    {"id": 25, "name": "Ernia discale cane", "species": "dog",
     "present": ["paralisi", "dolore_addominale", "paresi"],
     "absent": ["vomito", "diarrea", "febbre", "tosse"],
     "target": "disco intervertebrale"},
    {"id": 26, "name": "Sindrome vestibolare cane anziano", "species": "dog",
     "present": ["head_tilt", "nistagmo", "atassia", "vomito"],
     "absent": ["diarrea", "febbre", "zoppia"],
     "target": "vestibolare"},
    {"id": 27, "name": "Meningoencefalite cane", "species": "dog",
     "present": ["convulsioni", "letargia", "febbre", "atassia"],
     "absent": ["diarrea", "zoppia", "prurito"],
     "target": "Meningoencel"},
    # ── EMATOLOGIA ──
    {"id": 28, "name": "IMHA cane", "species": "dog",
     "present": ["ittero", "pallore", "tachicardia", "letargia", "splenomegalia"],
     "absent": ["vomito", "tosse", "convulsioni"],
     "target": "Anemia immunomediata"},
    {"id": 29, "name": "ITP cane", "species": "dog",
     "present": ["petecchie", "ecchimosi", "epistassi", "letargia"],
     "absent": ["vomito", "diarrea", "tosse"],
     "target": "Trombocitopenia"},
    {"id": 30, "name": "DIC cane", "species": "dog",
     "present": ["petecchie", "emorragia", "pallore", "tachicardia", "collasso"],
     "absent": ["vomito", "tosse", "convulsioni"],
     "target": "Coagulazione intravascolare"},
    # ── RESPIRATORIO ──
    {"id": 31, "name": "Asma felina", "species": "cat",
     "present": ["tosse", "dispnea", "tachipnea"],
     "absent": ["vomito", "diarrea", "letargia"],
     "target": "Asma"},
    {"id": 32, "name": "Piotorace gatto", "species": "cat",
     "present": ["dispnea", "febbre", "letargia", "anoressia"],
     "absent": ["vomito", "diarrea", "convulsioni"],
     "target": "Piotorace"},
    {"id": 33, "name": "Pneumotorace cane", "species": "dog",
     "present": ["dispnea", "tachipnea", "cianosi"],
     "absent": ["vomito", "diarrea", "febbre"],
     "target": "Pneumotorace"},
    {"id": 34, "name": "Collasso tracheale cane", "species": "dog",
     "present": ["tosse", "dispnea", "stridore"],
     "absent": ["vomito", "diarrea", "febbre", "zoppia"],
     "target": "Collasso tracheale"},
    {"id": 35, "name": "Polmonite cane", "species": "dog",
     "present": ["tosse", "febbre", "dispnea", "tachipnea", "letargia"],
     "absent": ["vomito", "diarrea", "zoppia"],
     "target": "Polmonite"},
    # ── DERMATOLOGIA ──
    {"id": 36, "name": "Dermatite atopica cane", "species": "dog",
     "present": ["prurito", "eritema", "alopecia", "piodermite"],
     "absent": ["vomito", "diarrea", "letargia"],
     "target": "atopica"},
    {"id": 37, "name": "Demodicosi cucciolo", "species": "dog",
     "present": ["alopecia", "eritema", "pustole", "squame"],
     "absent": ["prurito", "vomito", "diarrea"],
     "target": "Demodicosi"},
    {"id": 38, "name": "Otite esterna cane", "species": "dog",
     "present": ["scolo_auricolare", "prurito", "eritema"],
     "absent": ["vomito", "diarrea", "letargia"],
     "target": "Otite esterna"},
    # ── RIPRODUTTIVO ──
    {"id": 39, "name": "Piometra cagna", "species": "dog",
     "present": ["scolo_vaginale", "poliuria", "polidipsia", "letargia", "febbre", "anoressia"],
     "absent": ["tosse", "convulsioni", "zoppia"],
     "target": "Piometra"},
    {"id": 40, "name": "Eclampsia post-parto", "species": "dog",
     "present": ["tremori", "convulsioni", "ipertermia", "tachicardia"],
     "absent": ["vomito", "diarrea", "zoppia"],
     "target": "Eclampsia"},
    # ── INFETTIVE ──
    {"id": 41, "name": "FIP gatto", "species": "cat",
     "present": ["ittero", "ascite", "febbre", "anoressia", "letargia"],
     "absent": ["tosse", "convulsioni", "zoppia"],
     "target": "Peritonite Infettiva"},
    {"id": 42, "name": "Leptospirosi cane", "species": "dog",
     "present": ["vomito", "ittero", "febbre", "letargia", "poliuria", "polidipsia"],
     "absent": ["tosse", "convulsioni", "zoppia"],
     "target": "Leptospirosi"},
    {"id": 43, "name": "Ehrlichiosi cane", "species": "dog",
     "present": ["febbre", "letargia", "anoressia", "petecchie", "epistassi", "linfoadenopatia"],
     "absent": ["vomito", "diarrea", "tosse"],
     "target": "Ehrlichiosi"},
    {"id": 44, "name": "Leishmaniosi cane", "species": "dog",
     "present": ["perdita_peso", "alopecia", "ulcere", "linfoadenopatia", "epistassi"],
     "absent": ["vomito", "diarrea", "convulsioni"],
     "target": "Leishmani"},
    # ── TOSSICOLOGIA ──
    {"id": 45, "name": "Avvelenamento rodenticidi", "species": "dog",
     "present": ["emorragia", "pallore", "debolezza", "dispnea", "epistassi"],
     "absent": ["vomito", "diarrea", "convulsioni"],
     "target": "rodenticid"},
    {"id": 46, "name": "Intossicazione cioccolato", "species": "dog",
     "present": ["vomito", "diarrea", "tachicardia", "tremori", "convulsioni"],
     "absent": ["zoppia", "prurito", "ittero"],
     "target": "cioccolato"},
    # ── ONCOLOGIA ──
    {"id": 47, "name": "Linfoma cane", "species": "dog",
     "present": ["linfoadenopatia", "perdita_peso", "letargia", "anoressia"],
     "absent": ["vomito", "diarrea", "tosse"],
     "target": "Linfoma"},
    # ── EMERGENZE ──
    {"id": 48, "name": "Shock ipovolemico", "species": "dog",
     "present": ["collasso", "pallore", "tachicardia", "ipotermia", "debolezza"],
     "absent": ["vomito", "convulsioni", "prurito"],
     "target": "Shock"},
    {"id": 49, "name": "Colpo di calore", "species": "dog",
     "present": ["ipertermia", "collasso", "tachipnea", "tachicardia", "vomito"],
     "absent": ["diarrea", "convulsioni", "zoppia"],
     "target": "Colpo di calore"},
    {"id": 50, "name": "Anafilassi", "species": "dog",
     "present": ["collasso", "vomito", "edema", "dispnea", "tachicardia"],
     "absent": ["diarrea", "convulsioni", "zoppia"],
     "target": "Anafilassi"},
]


def run():
    print(f"[{datetime.now():%H:%M:%S}] Test su 50 casi clinici")
    print("=" * 75)

    profiles = json.load(open(PROFILES, 'r', encoding='utf-8'))

    ok = 0
    warn = 0
    miss = 0
    results_by_system = collections.defaultdict(lambda: {"ok": 0, "total": 0})

    for case in CASES:
        # Determine system
        cid = case["id"]
        if cid <= 8: system = "GI"
        elif cid <= 13: system = "Uro/Nefro"
        elif cid <= 19: system = "Endocrino"
        elif cid <= 23: system = "Cardio"
        elif cid <= 27: system = "Neuro"
        elif cid <= 30: system = "Ematol"
        elif cid <= 35: system = "Resp"
        elif cid <= 38: system = "Derma"
        elif cid <= 40: system = "Riprod"
        elif cid <= 44: system = "Infett"
        elif cid <= 46: system = "Tossic"
        elif cid <= 47: system = "Onco"
        else: system = "Emerg"

        results_by_system[system]["total"] += 1

        candidates = []
        for p in profiles:
            sp = p.get('species', {})
            if isinstance(sp, str):
                try: sp = ast.literal_eval(sp)
                except: sp = {}
            if case["species"] == "dog" and sp.get("cat") and not sp.get("dog"):
                continue
            if case["species"] == "cat" and sp.get("dog") and not sp.get("cat"):
                continue

            toks = set()
            for item in (p.get('cardinal_symptoms') or []) + (p.get('secondary_symptoms') or []):
                if isinstance(item, dict):
                    toks.add(item.get('norm', ''))
                else:
                    toks.add(str(item))
            toks.discard('')

            ph = sum(1 for t in case["present"] if t in toks)
            ah = sum(1 for t in case["absent"] if t in toks)
            score = ph * 2 - ah
            if ph > 0:
                candidates.append((score, ph, ah, p.get('name', '')))

        candidates.sort(reverse=True)

        rank = -1
        matched_name = ""
        for i, (s, ph, ah, n) in enumerate(candidates):
            if case["target"].lower() in n.lower():
                rank = i + 1
                matched_name = n
                break

        if rank >= 1 and rank <= 5:
            status = f"OK  #{rank}"
            ok += 1
            results_by_system[system]["ok"] += 1
        elif rank >= 1 and rank <= 15:
            status = f"WARN#{rank:2d}"
            warn += 1
        elif rank >= 1:
            status = f"LOW #{rank:3d}"
            warn += 1
        else:
            status = "MISS   "
            miss += 1

        top_name = candidates[0][3][:35] if candidates else "nessuno"
        print(f"  [{status}] {case['id']:2d}. {case['name']:<35s} → top: {top_name}")

    print(f"\n{'='*75}")
    print(f"RISULTATI GLOBALI: {ok} OK + {warn} WARN + {miss} MISS = {len(CASES)} casi")
    print(f"  OK (rank 1-5):    {ok}/{len(CASES)} ({round(100*ok/len(CASES))}%)")
    print(f"  WARN (rank 6-15): {warn}/{len(CASES)} ({round(100*warn/len(CASES))}%)")
    print(f"  MISS:             {miss}/{len(CASES)} ({round(100*miss/len(CASES))}%)")

    print(f"\nPer sistema:")
    for system in sorted(results_by_system):
        d = results_by_system[system]
        print(f"  {system:12s}: {d['ok']}/{d['total']} OK")


if __name__ == "__main__":
    run()
