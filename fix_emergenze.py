#!/usr/bin/env python3
"""
Fix 6: Crea voci di emergenza mancanti e un indice emergenze rapido.
"""
import json
from datetime import datetime

WEB_JSON = "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"

EMERGENCY_ENTRIES = [
    {
        "nome": "EMERGENZE: Protocollo di pronto soccorso",
        "tipo_contenuto": "procedure",
        "nome_originale": "Emergency Triage Protocol",
        "sezioni": {
            "DEFINIZIONE": (
                "Protocollo rapido di triage in pronto soccorso veterinario. "
                "Valutazione in <60 secondi per classificare il paziente e avviare il trattamento."
            ),
            "ASSISTENZA_SANITARIA": (
                "TRIAGE PRIMARIO (ABC):\n"
                "A — Airway (vie aeree): pervie? Ostruzione? Intubazione necessaria?\n"
                "B — Breathing (respiro): frequenza, pattern, sforzo, auscultazione bilaterale.\n"
                "C — Circulation: FC, polso femorale, TRC, colore mucose, PA se disponibile.\n"
                "D — Disability: stato mentale (AVPU: Alert, Verbal, Pain, Unresponsive).\n\n"
                "CLASSIFICAZIONE:\n"
                "• ROSSO (critico): arresto respiratorio/cardiaco, shock, emorragia massiva, ostruzione uretrale, GDV → trattare subito.\n"
                "• GIALLO (urgente): dispnea moderata, fratture esposte, convulsioni cessate, intossicazione → entro 15 min.\n"
                "• VERDE (non urgente): ferite minori, vomito isolato, zoppia cronica → entro 1-2 ore.\n\n"
                "ACCESSO VENOSO: cateterizzare vena cefalica o giugulare. "
                "Prelievo ematico basale (PCV/TS, lattato, glicemia, elettroliti, emogas).\n\n"
                "FLUIDOTERAPIA D'EMERGENZA:\n"
                "• Shock ipovolemico cane: cristalloidi 60-90 mL/kg/h (bolo 20 mL/kg in 15 min, rivalutare).\n"
                "• Shock ipovolemico gatto: cristalloidi 40-60 mL/kg/h (bolo 10-15 mL/kg in 15 min).\n"
                "• Colloidi (se disponibili): 5-10 mL/kg bolo lento.\n"
                "• Obiettivo: TRC <2 sec, FC normalizzata, PA media >60 mmHg, lattato in calo."
            ),
            "FARMACI_SCELTA": (
                "FARMACI DI EMERGENZA — DOSI RAPIDE:\n"
                "• Adrenalina (arresto cardiaco): 0,01 mg/kg IV ogni 3-5 min.\n"
                "• Atropina (bradicardia): 0,02-0,04 mg/kg IV.\n"
                "• Diazepam (convulsioni): 0,5-1 mg/kg IV, ripetibile.\n"
                "• Lidocaina (tachicardia ventricolare cane): 2 mg/kg IV bolo, poi CRI 50-80 µg/kg/min.\n"
                "• Calcio gluconato 10% (iperkaliemia): 50-100 mg/kg IV lento in 10-15 min con monitoraggio ECG.\n"
                "• Desametasone (shock anafilattico): 0,5-1 mg/kg IV.\n"
                "• Furosemide (edema polmonare): 1-4 mg/kg IV.\n"
                "• Naloxone (overdose oppioidi): 0,01-0,04 mg/kg IV.\n"
                "• Vitamina K1 (avvelenamento rodenticidi): 2,5-5 mg/kg PO/SC.\n"
                "• Maropitant (vomito): 1 mg/kg IV/SC.\n"
                "• Metoclopramide (vomito, procinesi): 0,2-0,5 mg/kg IV/SC o 1-2 mg/kg/24h CRI."
            ),
            "MONITORAGGIO_PAZIENTE": (
                "• FC, FR, PA ogni 5-15 minuti nella fase acuta.\n"
                "• SpO2 (pulsossimetria): target >95%.\n"
                "• Lattato seriale: calo >50% in 6h = buon prognostico.\n"
                "• Diuresi: target 1-2 mL/kg/h (cateterismo se necessario).\n"
                "• Temperatura: rischio ipotermia in shock; riscaldare attivamente se <37°C.\n"
                "• ECG continuo se aritmie o intossicazione cardiaca."
            ),
        },
    },
    {
        "nome": "Ostruzione uretrale",
        "tipo_contenuto": "disease",
        "nome_originale": "Urethral Obstruction",
        "sezioni": {
            "DEFINIZIONE": (
                "Applicabile a cani e gatti. Impossibilità di urinare per ostruzione meccanica dell'uretra. "
                "Emergenza potenzialmente fatale (gatto maschio: causa più comune). "
                "Morte per iperkaliemia e arresto cardiaco in 24-72h se non trattata."
            ),
            "SEGNI_CLINICI": (
                "• Tentativi ripetuti e infruttuosi di urinare (stranguria). "
                "• Vocalizzazione durante la minzione. "
                "• Leccamento del pene/vulva. "
                "• Distensione vescicale (globo vescicale palpabile, duro, dolente). "
                "• Depressione, letargia, vomito (segni di uremia/iperkaliemia). "
                "• Bradicardia (iperkaliemia). "
                "• Ipotermia nelle fasi avanzate. "
                "• Collasso."
            ),
            "FARMACI_SCELTA": (
                "STABILIZZAZIONE PRE-CATETERISMO:\n"
                "• Se iperkaliemia (K+ >7 mEq/L o bradicardia):\n"
                "  - Calcio gluconato 10%: 50-100 mg/kg IV lento in 10 min (cardio-protettore).\n"
                "  - Insulina regolare 0,25-0,5 U/kg IV + Destrosio 50% 1-2 g/U insulina.\n"
                "  - NaCl 0,9% bolo 10-20 mL/kg per diluizione.\n"
                "• Analgesia: buprenorfina 0,01-0,02 mg/kg IV o metadone 0,1-0,3 mg/kg IV.\n"
                "• Sedazione per cateterismo: alfaxalone 1-2 mg/kg IV o ketamina 2-5 mg/kg + midazolam 0,2 mg/kg IV.\n\n"
                "CATETERISMO URETRALE:\n"
                "• Gatto: catetere 3,5 Fr, flushing retrogrado con NaCl sterile tiepida.\n"
                "• Cane: catetere 5-8 Fr.\n"
                "• Lasciare catetere a dimora 24-48h con sistema chiuso.\n\n"
                "POST-CATETERISMO:\n"
                "• Fluidoterapia IV per diuresi post-ostruttiva (2-3× mantenimento).\n"
                "• Monitorare K+, creatinina, BUN ogni 6-12h.\n"
                "• Prazosin (gatto): 0,25-0,5 mg/gatto PO q8-12h (rilassante uretrale).\n"
                "• Buprenorfina: 0,01-0,02 mg/kg q6-8h per analgesia."
            ),
            "MONITORAGGIO_PAZIENTE": (
                "• ECG continuo finché K+ non normalizzato. "
                "• Diuresi: quantificare output; diuresi post-ostruttiva può essere massiva. "
                "• Elettroliti ogni 6-12h per 48h. "
                "• Rimuovere catetere dopo 24-48h; monitorare capacità di minzione spontanea."
            ),
            "PROGNOSI": (
                "• Buona se trattata rapidamente. "
                "• Tasso di recidiva gatto: 30-50%. "
                "• Uretrostomia perineale se recidive multiple."
            ),
        },
    },
    {
        "nome": "Arresto cardiopolmonare e rianimazione (CPR)",
        "tipo_contenuto": "procedure",
        "nome_originale": "Cardiopulmonary Arrest and CPR (RECOVER)",
        "sezioni": {
            "DEFINIZIONE": (
                "Applicabile a cani e gatti. Cessazione dell'attività cardiaca e/o respiratoria efficace. "
                "Linee guida RECOVER 2024."
            ),
            "SEGNI_CLINICI": (
                "• Assenza di polso palpabile. • Apnea o gasping. "
                "• Assenza di battito cardiaco all'auscultazione. "
                "• Mucose grigie/cianotiche. • Pupille dilatate fisse. "
                "• Perdita di coscienza."
            ),
            "ASSISTENZA_SANITARIA": (
                "PROTOCOLLO RECOVER CPR:\n\n"
                "1. BLS — Basic Life Support:\n"
                "• Compressioni toraciche: 100-120/min, profondità 1/3-1/2 del torace.\n"
                "  - Cane medio/grande: decubito laterale, compressione parete toracica.\n"
                "  - Cane torace a botte (Bulldog): decubito dorsale, compressione sternale.\n"
                "  - Gatto e cane <10 kg: tecnica a una mano o circumferenziale.\n"
                "• Ventilazione: 10 respiri/min (1 respiro ogni 6 secondi).\n"
                "• Rapporto: compressioni continue, ventilazione intercalata (no pause).\n"
                "• Cicli di 2 minuti, poi rivalutare ECG/polso.\n\n"
                "2. ALS — Advanced Life Support:\n"
                "• Intubazione endotracheale appena possibile.\n"
                "• Accesso IV o IO (intraosseo se IV impossibile).\n"
                "• Adrenalina: 0,01 mg/kg IV ogni 3-5 min (basse dosi).\n"
                "  - Alte dosi (0,1 mg/kg) solo dopo 10 min di CPR senza risposta.\n"
                "• Atropina: 0,04 mg/kg IV se asistolia o PEA con bradicardia.\n"
                "• Vasopressina: 0,8 U/kg IV può sostituire 1a o 2a dose di adrenalina.\n\n"
                "3. Ritmi defibrillabili (VF/pVT):\n"
                "• Defibrillatore esterno: 2-4 J/kg (monofasico) o 2 J/kg (bifasico).\n"
                "• Se no defibrillatore: precordial thump.\n"
                "• Amiodarone: 2,5-5 mg/kg IV per VF refrattaria.\n"
                "• Lidocaina: 2 mg/kg IV per VT.\n\n"
                "4. Post-rianimazione:\n"
                "• Monitoraggio terapia intensiva 24-72h.\n"
                "• Normotermia terapeutica (no riscaldamento aggressivo).\n"
                "• Supporto emodinamico, neuroprotection, trattare causa scatenante."
            ),
            "PROGNOSI": (
                "• Tasso di ROSC (ritorno circolazione spontanea): 35-45%. "
                "• Sopravvivenza alla dimissione: 5-10%. "
                "• Prognosi migliore se: arresto testimoniato, CPR iniziata entro 1 min, "
                "causa reversibile (anestesia, pneumotorace, iperkaliemia)."
            ),
        },
    },
    {
        "nome": "Status epilepticus",
        "tipo_contenuto": "disease",
        "nome_originale": "Status Epilepticus",
        "sezioni": {
            "DEFINIZIONE": (
                "Applicabile a cani e gatti. Attività convulsiva continua >5 minuti o convulsioni ripetute "
                "senza recupero della coscienza tra un episodio e l'altro. "
                "Emergenza neurologica: danno neuronale progressivo."
            ),
            "SEGNI_CLINICI": (
                "• Convulsioni tonico-cloniche generalizzate persistenti. "
                "• Perdita di coscienza. • Movimenti di pedalamento. "
                "• Salivazione profusa. • Minzione/defecazione involontaria. "
                "• Ipertermia (>40°C). • Cianosi. "
                "• Possibile evoluzione in convulsioni sottili (solo movimenti facciali, nistagmo)."
            ),
            "FARMACI_SCELTA": (
                "PROTOCOLLO STEP-BY-STEP (ACVIM 2024):\n\n"
                "STEP 1 — Benzodiazepine (prima linea):\n"
                "• Diazepam: 0,5-1 mg/kg IV bolo (max 20 mg); ripetere 1× dopo 5 min se persiste.\n"
                "• Midazolam: 0,2-0,5 mg/kg IV/IM/IN (intranasale); preferito se no accesso IV.\n"
                "• A casa (proprietario): diazepam rettale 1 mg/kg.\n\n"
                "STEP 2 — Se persiste dopo 2 dosi di BDZ (>10 min):\n"
                "• Levetiracetam: 30-60 mg/kg IV in 5-10 min (non deprime il respiro).\n"
                "• OPPURE Fenobarbital: 2-4 mg/kg IV bolo, ripetere ogni 20 min fino a 24 mg/kg totali. "
                "Attenzione: depressione respiratoria, sedazione epatica.\n\n"
                "STEP 3 — Status epilepticus refrattario (>30 min):\n"
                "• Propofol: 1-2 mg/kg IV bolo, poi CRI 0,1-0,6 mg/kg/min.\n"
                "• OPPURE Ketamina: 5 mg/kg IV bolo, poi CRI 0,5-1 mg/kg/min (neuroprotettiva).\n"
                "• OPPURE Pentobarbital: 2-15 mg/kg IV lento (coma barbiturico, ultima risorsa).\n\n"
                "SUPPORTO:\n"
                "• O2 supplementare; intubazione se necessario.\n"
                "• Fluidoterapia IV. • Monitorare glicemia (ipoglicemia frequente).\n"
                "• Raffreddamento attivo se T >40°C (fluidi freddi IV, ventilatore).\n"
                "• Mannitolo 0,5-1 g/kg IV se sospetto edema cerebrale."
            ),
            "MONITORAGGIO_PAZIENTE": (
                "• Temperatura ogni 15 min (obiettivo <39.5°C). "
                "• Glicemia (destrosio 50%: 0,5-1 mL/kg IV se ipoglicemia). "
                "• Fenobarbitalemia dopo carico: target 20-30 µg/mL. "
                "• Monitoraggio continuo FC, FR, SpO2. "
                "• Livello di coscienza post-ictale."
            ),
        },
    },
    {
        "nome": "Eclampsia (ipocalcemia puerperale)",
        "tipo_contenuto": "disease",
        "nome_originale": "Eclampsia (Puerperal Hypocalcemia)",
        "sezioni": {
            "DEFINIZIONE": (
                "Applicabile a cani e gatti. Ipocalcemia acuta durante la lattazione, "
                "tipicamente 1-4 settimane post-parto. Più comune in cagne di piccola taglia con cucciolate grandi."
            ),
            "SEGNI_CLINICI": (
                "• Irrequietezza, panting, agitazione. "
                "• Rigidità muscolare, atassia, tremori. "
                "• Convulsioni tonico-cloniche. "
                "• Ipertermia (>40°C). "
                "• Tachicardia, polso debole. "
                "• Fascicolazioni facciali. "
                "• Morte se non trattata."
            ),
            "FARMACI_SCELTA": (
                "TRATTAMENTO D'URGENZA:\n"
                "• Calcio gluconato 10%: 0,5-1,5 mL/kg IV lento (in 10-20 min) "
                "con monitoraggio ECG (bradicardia → rallentare/fermare).\n"
                "• Destrosio 50%: 0,5-1 mL/kg IV se ipoglicemia concomitante.\n"
                "• Diazepam: 0,5-1 mg/kg IV se convulsioni attive.\n"
                "• Raffreddamento attivo se T >40°C.\n\n"
                "MANTENIMENTO:\n"
                "• Calcio carbonato PO: 25-50 mg/kg/die diviso in 3-4 dosi.\n"
                "• Vitamina D3 (calcitriol): 20-30 ng/kg/die PO.\n"
                "• Svezzamento cuccioli IMMEDIATO o riduzione significativa dell'allattamento.\n"
                "• Supplementazione alimentare della madre."
            ),
        },
    },
    {
        "nome": "Tromboembolismo aortico felino (FATE)",
        "tipo_contenuto": "disease",
        "nome_originale": "Feline Aortic Thromboembolism (FATE)",
        "sezioni": {
            "DEFINIZIONE": (
                "Occlusione acuta dell'aorta distale (sella aortica) da tromboembolo. "
                "Associato a cardiomiopatia (HCM, DCM, RCM). Emergenza felina."
            ),
            "SEGNI_CLINICI": (
                "• Paresi/paralisi acuta degli arti posteriori (più comune bilaterale). "
                "• Dolore intenso, vocalizzazione. "
                "• Polsi femorali assenti o deboli. "
                "• Arti posteriori freddi, cuscinetti cianotici. "
                "• Muscolatura posteriore rigida e dura. "
                "• Dispnea (edema polmonare concomitante frequente). "
                "• Tachicardia, soffio, ritmo di galoppo."
            ),
            "FARMACI_SCELTA": (
                "TRATTAMENTO ACUTO:\n"
                "• Analgesia aggressiva: metadone 0,1-0,3 mg/kg IV/IM q4h "
                "o fentanil 2-5 µg/kg/h CRI.\n"
                "• O2 supplementare se dispnea.\n"
                "• Furosemide 1-4 mg/kg IV se edema polmonare.\n"
                "• NO trombolitici (non evidenze sufficienti, rischio emorragico).\n"
                "• Clopidogrel: 18,75 mg/gatto PO q24h (prevenzione recidive, studio FAT CAT).\n"
                "• Eparina a basso peso molecolare (dalteparina 150 UI/kg SC q8h) — controverso.\n"
                "• Fluidoterapia cauta (rischio sovraccarico se cardiopatia).\n\n"
                "PROGNOSI:\n"
                "• Mortalità acuta 50-70%. "
                "• Se sopravvive 72h: possibile recupero parziale in 1-6 settimane. "
                "• Tasso di recidiva alto (30-75%). "
                "• Eutanasia da considerare se: ipotermia grave, entrambi gli arti coinvolti + dispnea."
            ),
        },
    },
]


def run():
    print(f"[{datetime.now():%H:%M:%S}] Aggiunta voci emergenza...")

    with open(WEB_JSON, "r", encoding="utf-8") as f:
        db = json.load(f)

    voci = db["voci"]
    added = 0

    for entry in EMERGENCY_ENTRIES:
        # Build testo_completo
        parts = []
        for sk, sv in entry["sezioni"].items():
            parts.append(f"[{sk}]\n{sv}")
        testo = "\n\n".join(parts)

        voci.append({
            "numero_pagina": 0,
            "nome": entry["nome"],
            "tipo_contenuto": entry["tipo_contenuto"],
            "testo_completo_originale": testo,
            "testo_completo": testo,
            "sezioni": dict(entry["sezioni"]),
            "nome_originale": entry["nome_originale"],
        })
        added += 1
        print(f"  + {entry['nome']}")

    db["metadata"]["totale_voci"] = len(voci)
    db["metadata"]["voci_emergenza_aggiunte"] = added

    with open(WEB_JSON, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False)

    print(f"\nDone. Aggiunte: {added}, Totale voci: {len(voci)}")


if __name__ == "__main__":
    run()
