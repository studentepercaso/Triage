#!/usr/bin/env python3
"""
Audit completo del triage:
1. Estrae TUTTI i token usati nei profili triage
2. Verifica quanti sono coperti dalla CLINICAL_QUESTION_MAP
3. Per ogni patologia, verifica che abbia almeno 1 token che genera una domanda valida
4. Simula flussi Q&A completi per scenari clinici e traccia le diramazioni
5. Identifica token orfani, domande insensate, patologie irraggiungibili
"""
import json, re, unicodedata, ast, collections
from datetime import datetime

PROFILES = "triage_profili_patologie_v7.json"
WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

def norm(s):
    t = str(s).lower()
    t = unicodedata.normalize('NFD', t)
    t = re.sub(r'[\u0300-\u036f]', '', t)
    t = re.sub(r'[^a-z0-9\s_]', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

# Riproduzione della CLINICAL_QUESTION_MAP dal JS
CLINICAL_MAP = {
    "vomito": "Il paziente vomita?",
    "diarrea": "C'e' diarrea?",
    "melena": "Ci sono feci nere/catramose (melena)?",
    "ematemesi": "C'e' sangue nel vomito (ematemesi)?",
    "ematochezia": "C'e' sangue rosso vivo nelle feci?",
    "anoressia": "Il paziente rifiuta il cibo?",
    "inappetenza": "C'e' riduzione dell'appetito?",
    "polifagia": "C'e' appetito aumentato (polifagia)?",
    "tenesmo": "Ci sono sforzi a defecare (tenesmo)?",
    "rigurgito": "C'e' rigurgito (cibo non digerito)?",
    "scialorrea": "C'e' salivazione eccessiva?",
    "disfagia": "Ha difficolta' a deglutire?",
    "distensione": "L'addome e' disteso/gonfio?",
    "distensione_addominale": "L'addome e' disteso/gonfio?",
    "dolore_addominale": "C'e' dolore alla palpazione addominale?",
    "tosse": "C'e' tosse?",
    "dispnea": "Ha difficolta' respiratorie (dispnea)?",
    "tachipnea": "La frequenza respiratoria e' aumentata?",
    "starnuti": "Ci sono starnuti?",
    "cianosi": "Le mucose sono cianotiche/blu?",
    "stridore": "C'e' rumore respiratorio (stridore)?",
    "tachicardia": "La frequenza cardiaca e' aumentata?",
    "bradicardia": "La frequenza cardiaca e' ridotta?",
    "soffio": "C'e' un soffio cardiaco?",
    "aritmia": "Il ritmo cardiaco e' irregolare?",
    "sincope": "Ci sono stati episodi di svenimento (sincope)?",
    "ascite": "C'e' versamento addominale (ascite)?",
    "poliuria": "La produzione di urina e' aumentata?",
    "polidipsia": "Il paziente beve piu' del solito?",
    "disuria": "Ha difficolta'/dolore a urinare?",
    "stranguria": "Ci sono sforzi a urinare (stranguria)?",
    "pollachiuria": "Urina frequentemente in piccole quantita'?",
    "ematuria": "C'e' sangue nelle urine?",
    "anuria": "Non produce urina (anuria)?",
    "oliguria": "La produzione di urina e' molto ridotta?",
    "periuria": "Urina fuori dalla lettiera/in posti inappropriati?",
    "convulsioni": "Ci sono state convulsioni?",
    "atassia": "C'e' incoordinazione nei movimenti (atassia)?",
    "paresi": "C'e' debolezza degli arti (paresi)?",
    "paralisi": "C'e' paralisi di uno o piu' arti?",
    "tremori": "Ci sono tremori?",
    "nistagmo": "Gli occhi si muovono involontariamente (nistagmo)?",
    "head_tilt": "La testa e' inclinata da un lato?",
    "midriasi": "Le pupille sono dilatate?",
    "cecita": "C'e' perdita della vista?",
    "letargia": "Il paziente e' abbattuto/letargico?",
    "febbre": "C'e' febbre (temperatura >39.5C)?",
    "ipertermia": "La temperatura corporea e' elevata (>40C)?",
    "ipotermia": "La temperatura e' bassa (<37C)?",
    "perdita_peso": "C'e' stata perdita di peso?",
    "disidratazione": "Il paziente e' disidratato?",
    "debolezza": "C'e' debolezza generalizzata?",
    "collasso": "Il paziente e' collassato?",
    "prurito": "C'e' prurito?",
    "alopecia": "C'e' perdita di pelo (alopecia)?",
    "eritema": "C'e' arrossamento cutaneo?",
    "noduli": "Ci sono noduli o masse cutanee?",
    "ulcere": "Ci sono ulcere o erosioni?",
    "epifora": "C'e' lacrimazione eccessiva?",
    "blefarospasmo": "L'occhio e' chiuso/socchiuso per dolore?",
    "anisocoria": "Le pupille sono di dimensioni diverse?",
    "petecchie": "Ci sono puntini rossi sulla pelle/mucose (petecchie)?",
    "ittero": "Le mucose/sclere sono gialle (ittero)?",
    "pallore": "Le mucose sono pallide?",
    "linfoadenopatia": "I linfonodi sono ingrossati?",
    "splenomegalia": "La milza e' ingrossata alla palpazione?",
    "emorragia": "C'e' sanguinamento attivo?",
    "zoppia": "C'e' zoppia?",
    "tumefazione": "C'e' gonfiore articolare?",
    "scolo_vaginale": "C'e' scolo vulvare/vaginale?",
    "distocia": "C'e' difficolta' nel parto?",
    "aggressivita": "Il paziente mostra aggressivita'?",
    "ansia": "Ci sono segni di ansia?",
}

# Token che sono "actionable" nel JS (non stopword, non generic, non bad)
# Riproduco le stopwords/bad dal JS
BAD_TOKENS = {
    "tipo", "sono", "essere", "come", "questo", "quello", "stato", "stati",
    "puo", "deve", "ogni", "altro", "altri", "attraverso", "sopra", "sotto",
    "dopo", "prima", "molto", "poco", "possibile", "possibili", "frequente",
    "frequenti", "comune", "comuni", "grave", "gravi", "lieve", "lievi",
    "acuto", "acuta", "cronico", "cronica", "secondario", "secondaria",
    "primario", "primaria", "normale", "normali", "anormale", "completo",
    "parziale", "bilaterale", "unilaterale", "associato", "associata",
}

BIGRAM_ANCHORS = {
    "perdita", "aumento", "difficolta", "scarico", "sangue", "diminuzione",
    "dolore", "debolezza", "insufficienza", "infezione", "infiammazione",
    "disfunzione", "disturbo", "alterazione", "lesione", "carenza",
    "deficit", "neoplasia", "tumore", "sindrome",
}

STOPWORDS = {
    "anche", "altro", "altri", "alcuni", "alcune", "circa", "come", "con",
    "da", "dai", "dal", "dalla", "dei", "degli", "del", "dell", "della",
    "delle", "dello", "durante", "e", "il", "in", "la", "le", "lo",
    "molto", "nel", "nella", "nelle", "non", "o", "per", "piu", "poi",
    "quando", "se", "si", "su", "tra", "un", "una", "uno", "esame",
    "esami", "diagnosi", "monitorare", "indicazioni", "giorni", "giorno",
    "essere", "frequente", "frequenti", "generale", "generalmente",
    "grave", "gravi", "lieve", "lievi", "molto",
}


def is_actionable_token(t):
    """Simula isActionableQuestionToken del JS."""
    if not t or len(t) < 3:
        return False
    if t in BAD_TOKENS or t in STOPWORDS:
        return False
    if t.isdigit():
        return False
    if t in BIGRAM_ANCHORS:
        return False  # solo come singolo, ok come bigramma
    if "_" in t:
        parts = t.split("_")
        if len(parts) != 2:
            return False
        a, b = parts
        if not a or not b:
            return False
        if a in BAD_TOKENS or b in BAD_TOKENS or a in STOPWORDS or b in STOPWORDS:
            return False
        return True
    return True


def extract_profile_tokens(profile):
    """Estrae tutti i token da un profilo triage."""
    tokens = set()
    for key in ('cardinal_symptoms', 'secondary_symptoms'):
        raw = profile.get(key) or []
        if isinstance(raw, str):
            try:
                raw = ast.literal_eval(raw)
            except:
                raw = []
        for item in (raw or []):
            if isinstance(item, dict):
                n = item.get('norm', item.get('label', ''))
            else:
                n = str(item)
            n = n.strip()
            if n and len(n) >= 3:
                tokens.add(n)
    return tokens


def run():
    print(f"[{datetime.now():%H:%M:%S}] Audit triage completo")
    print("=" * 70)

    profiles = json.load(open(PROFILES, 'r', encoding='utf-8'))
    with open(WEB_JSON, 'r', encoding='utf-8') as f:
        voci = json.load(f)['voci']

    # ═══ 1. TUTTI I TOKEN USATI NEI PROFILI ═══
    print("\n1. ANALISI TOKEN NEI PROFILI TRIAGE")
    all_tokens = collections.Counter()
    tokens_by_profile = {}
    for p in profiles:
        toks = extract_profile_tokens(p)
        name = p.get('name', '')
        tokens_by_profile[name] = toks
        for t in toks:
            all_tokens[t] += 1

    print(f"   Token unici totali: {len(all_tokens)}")
    print(f"   Token totali (con ripetizioni): {sum(all_tokens.values())}")

    # Filtra token actionable
    actionable = {t: c for t, c in all_tokens.items() if is_actionable_token(t)}
    non_actionable = {t: c for t, c in all_tokens.items() if not is_actionable_token(t)}
    print(f"   Token actionable (generano domande): {len(actionable)}")
    print(f"   Token non-actionable (filtrati): {len(non_actionable)}")

    # ═══ 2. COPERTURA CLINICAL_QUESTION_MAP ═══
    print("\n2. COPERTURA CLINICAL_QUESTION_MAP")
    mapped = {t for t in actionable if t in CLINICAL_MAP}
    unmapped = {t: c for t, c in actionable.items() if t not in CLINICAL_MAP}
    print(f"   Token con domanda clinica: {len(mapped)}/{len(actionable)} ({round(100*len(mapped)/max(len(actionable),1))}%)")
    print(f"   Token SENZA domanda clinica: {len(unmapped)}")

    # Top 50 unmapped by frequency
    unmapped_sorted = sorted(unmapped.items(), key=lambda x: -x[1])
    print(f"\n   Top 50 token senza domanda clinica (frequenza):")
    for t, c in unmapped_sorted[:50]:
        print(f"     {c:4d}x | {t}")

    # ═══ 3. PATOLOGIE SENZA TOKEN ACTIONABLE ═══
    print("\n3. PATOLOGIE SENZA TOKEN ACTIONABLE")
    no_actionable = []
    with_actionable = 0
    with_mapped = 0
    for p in profiles:
        name = p.get('name', '')
        toks = tokens_by_profile.get(name, set())
        act_toks = {t for t in toks if is_actionable_token(t)}
        mapped_toks = {t for t in act_toks if t in CLINICAL_MAP}

        if not act_toks:
            no_actionable.append(name)
        else:
            with_actionable += 1
            if mapped_toks:
                with_mapped += 1

    print(f"   Con token actionable: {with_actionable}/{len(profiles)}")
    print(f"   Con almeno 1 token mappato a domanda clinica: {with_mapped}/{len(profiles)}")
    print(f"   SENZA token actionable: {len(no_actionable)}")
    if no_actionable[:20]:
        print(f"   Esempi:")
        for n in no_actionable[:20]:
            print(f"     - {n[:60]}")

    # ═══ 4. ANALISI QUALITA DOMANDE ═══
    print("\n4. ANALISI QUALITA DOMANDE CLINICHE")
    # Check for issues in the map
    issues = []
    for token, question in CLINICAL_MAP.items():
        if not question.endswith("?"):
            issues.append((token, "non termina con ?", question))
        if len(question) > 80:
            issues.append((token, "troppo lunga", question[:60]))
        if len(question) < 10:
            issues.append((token, "troppo corta", question))
        # Check that the question mentions the symptom or is clearly about it
        token_clean = token.replace("_", " ")
        if token_clean not in question.lower() and len(token) > 5:
            # Check if at least a synonym/explanation is there
            pass  # Most are fine, they explain the symptom

    if issues:
        print(f"   Problemi trovati: {len(issues)}")
        for token, issue, q in issues:
            print(f"     [{token}] {issue}: {q}")
    else:
        print(f"   Nessun problema di formato")

    # ═══ 5. SIMULAZIONE FLUSSO Q&A ═══
    print("\n5. SIMULAZIONE FLUSSO Q&A (10 scenari)")

    scenarios = [
        {"name": "Parvovirosi", "species": "dog",
         "present": ["vomito", "diarrea", "letargia", "disidratazione", "febbre", "anoressia"],
         "absent": ["tosse", "zoppia", "prurito", "convulsioni"],
         "target": "Parvovirus"},
        {"name": "Ostruzione uretrale gatto", "species": "cat",
         "present": ["stranguria", "anuria", "bradicardia", "letargia"],
         "absent": ["vomito", "diarrea", "tosse", "zoppia"],
         "target": "Ostruzione uretrale"},
        {"name": "Cushing", "species": "dog",
         "present": ["poliuria", "polidipsia", "alopecia", "polifagia"],
         "absent": ["vomito", "diarrea", "convulsioni", "zoppia"],
         "target": "Iperadrenocorticismo"},
        {"name": "Ipertiroidismo gatto", "species": "cat",
         "present": ["polifagia", "tachicardia", "letargia"],
         "absent": ["vomito", "dispnea", "convulsioni"],
         "target": "Ipertiroidismo"},
        {"name": "GDV", "species": "dog",
         "present": ["distensione", "vomito", "collasso", "tachicardia"],
         "absent": ["diarrea", "febbre", "zoppia"],
         "target": "Dilatazione gastrica"},
        {"name": "FATE felino", "species": "cat",
         "present": ["paralisi", "dispnea", "dolore"],
         "absent": ["vomito", "diarrea", "febbre", "convulsioni"],
         "target": "Tromboembolismo"},
        {"name": "Status epilepticus", "species": "dog",
         "present": ["convulsioni", "ipertermia", "salivazione"],
         "absent": ["vomito", "diarrea", "zoppia"],
         "target": "epilep"},
        {"name": "IMHA", "species": "dog",
         "present": ["ittero", "pallore", "tachicardia", "letargia", "splenomegalia"],
         "absent": ["vomito", "tosse", "convulsioni"],
         "target": "Anemia immunomediata"},
        {"name": "Piometra", "species": "dog",
         "present": ["poliuria", "polidipsia", "letargia", "febbre", "anoressia"],
         "absent": ["tosse", "convulsioni", "zoppia", "prurito"],
         "target": "Piometra"},
        {"name": "FIP", "species": "cat",
         "present": ["ittero", "ascite", "febbre", "anoressia", "letargia"],
         "absent": ["tosse", "convulsioni", "zoppia"],
         "target": "Peritonite Infettiva"},
    ]

    for sc in scenarios:
        # Find matching profiles
        candidates = []
        for p in profiles:
            sp = p.get('species', {})
            if isinstance(sp, str):
                try: sp = ast.literal_eval(sp)
                except: sp = {}
            # Species filter
            if sc['species'] == 'dog' and not sp.get('dog', False) and (sp.get('dog') is not None or sp.get('cat') is not None):
                if sp.get('cat', False) and not sp.get('dog', False):
                    continue
            if sc['species'] == 'cat' and not sp.get('cat', False) and (sp.get('dog') is not None or sp.get('cat') is not None):
                if sp.get('dog', False) and not sp.get('cat', False):
                    continue

            toks = tokens_by_profile.get(p.get('name', ''), set())
            # Score: count present matches
            present_hits = sum(1 for t in sc['present'] if t in toks or
                             any(t in tok or tok in t for tok in toks))
            absent_hits = sum(1 for t in sc['absent'] if t in toks or
                            any(t in tok or tok in t for tok in toks))
            # Bayesian-like: present is positive, absent is negative
            score = present_hits * 2 - absent_hits
            if present_hits > 0:
                candidates.append((score, present_hits, absent_hits, p.get('name', '')))

        candidates.sort(reverse=True)
        target_found = False
        target_rank = -1
        for rank, (score, ph, ah, name) in enumerate(candidates):
            if sc['target'].lower() in name.lower():
                target_found = True
                target_rank = rank + 1
                break

        status = f"OK (rank #{target_rank})" if target_found and target_rank <= 5 else \
                 f"WARN (rank #{target_rank})" if target_found else "MISS"

        print(f"\n   [{status}] {sc['name']}")
        print(f"   Presenti: {sc['present'][:5]} | Assenti: {sc['absent'][:3]}")
        print(f"   Candidati totali: {len(candidates)}")
        for score, ph, ah, name in candidates[:5]:
            marker = " <<<" if sc['target'].lower() in name.lower() else ""
            print(f"     score={score:+3d} (P={ph} A={ah}) | {name[:55]}{marker}")

    # ═══ 6. RIEPILOGO ═══
    print(f"\n{'='*70}")
    print(f"RIEPILOGO AUDIT TRIAGE")
    print(f"  Profili totali: {len(profiles)}")
    print(f"  Token unici: {len(all_tokens)} (actionable: {len(actionable)})")
    print(f"  Token con domanda clinica: {len(mapped)}/{len(actionable)} ({round(100*len(mapped)/max(len(actionable),1))}%)")
    print(f"  Token senza domanda (top freq): {len([t for t,c in unmapped_sorted if c >= 5])}")
    print(f"  Patologie con token actionable: {with_actionable}/{len(profiles)}")
    print(f"  Patologie con domanda mappata: {with_mapped}/{len(profiles)}")
    print(f"  Patologie senza token: {len(no_actionable)}")

    return unmapped_sorted


if __name__ == "__main__":
    unmapped = run()
