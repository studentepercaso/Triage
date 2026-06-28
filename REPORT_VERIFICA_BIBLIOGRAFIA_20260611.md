# Verifica bibliografia — 2026-06-11

Verifica multi-agente (13 agenti): coerenza interna doc↔dati↔file + raggiungibilità e
accuratezza delle citazioni (URL/PMID/DOI/PMC) via web. Sola lettura sui dati.

## Verdetto: bibliografia in buono stato

- **Coerenza interna: perfetta.** Nessuna discrepanza tra `BIBLIOGRAFIA_LINEE_GUIDA.md` e dataset/filesystem.
- **Citazioni integrate (catalogo/manifest): 30/32 corrette.** 2 problemi reali da correggere.
- **Wave 2 (shortlist da integrare): 44/45 reali e raggiungibili.** Tutti i riferimenti datati 2026 / con PMC molto alti sono risultati **autentici**.

## Coerenza interna — tutto confermato
- Catalogo: **33 fonti**, **0 `fonte_id` orfani** (32 id distinti usati, tutti a catalogo; `aaha_canine_life_stage_2019` a 0 voci, coerente).
- Manifest: **27 sources** (10 Wave 1 con campi estesi + 17 storiche), i 10 id Wave 1 coincidono col documento.
- Voci `[EM]`: **273**, tutte con `origine` corretta.
- Conteggi "voci collegate": verificate **tutte e 33 le righe** (non a campione) — nessun mismatch (SAMDD 60, WSAVA Liver 16, MMVD 10, GI Endoscopic 12, Vaccination 2016 12, ecc.).
- Correzioni di catalogo dichiarate: confermate. `ACVIM-GI-Endoscopic-Biopsy-Guidelines-2010.json` esiste, `WSAVA-Vaccination-guidelines-2024.json` non esiste più, `integra_libri.py` referenzia il nome corretto, i 5 `fonte_id` "orfani risolti" sono a catalogo, `Book 1.indb` = Veterinary Clinical Pathology (metadato fuorviante confermato).

## Problemi reali da correggere (2)

| # | Fonte | Problema | Correzione consigliata |
|---|---|---|---|
| 1 | `acvim_pulmonary_hypertension_2020` | **Citazione errata**: l'URL `pmc.ncbi.nlm.nih.gov/articles/PMC7517858/` nel catalogo punta a un articolo **diverso** (BVDV, diarrea virale bovina — PMID 32633084), NON all'ipertensione polmonare | Sostituire l'URL con il DOI verificato corretto: `https://doi.org/10.1111/jvim.15725` (Reinero & Visser, J Vet Intern Med 2020;34(2):549-573). È lo stesso DOI già presente — corretto — nel manifest. |
| 2 | `aaha_canine_life_stage_2019` | **Link morto (404)**: `aaha.org/resources/2019-aaha-canine-life-stage-guidelines/` restituisce 404 (la linea guida esiste, l'URL è cambiato). Impatto basso: 0 voci collegate | Aggiornare l'URL alla pagina AAHA corrente, oppure rimuovere la fonte (non usata da alcuna voce). |

Nota: il PMC errato (#1) non incide sul triage (è solo metadato di fonte) e nel manifest il DOI è già corretto; la correzione riguarda l'allineamento del catalogo.

## Wave 2 — i "sospetti" sono risultati autentici
I riferimenti che sembravano inventati/futuri sono stati verificati **reali** (oggi è 2026-06-11, quindi articoli di inizio 2026 sono legittimamente pubblicati):
- PMID 41742497 — ACVIM CIE (2026), J Vet Intern Med 2026;40(1), pubbl. 21/01/2026 ✓
- PMC12846567 — ALIVE definizioni endocrine (2026), Vet Sci 13(1) ✓
- PMC13120026 — FIP ABCD (2026), Viruses 18(4), pubbl. 09/04/2026 ✓
- PMC12498955 — Osteosarcoma appendicolare cane (2025), Front Vet Sci ✓

**1 voce senza riferimento puntuale**: "ABCD felini: Bordetella, Calicivirus, Mycoplasma, Chlamydia felis, Sarcoma sito d'iniezione" — è un raggruppamento generico di linee guida ABCD; serviranno URL puntuali se/quando integrata.

## Cosa è risultato corretto
30/32 citazioni catalogo/manifest valide e raggiungibili (alcune dietro paywall Wiley/blocco anti-bot AAHA, ma con identificativo reale verificato via PubMed/CrossRef); 44/45 voci Wave 2 confermate; tutte le correzioni di catalogo storiche reali; integrità referenziale del dataset intatta.
