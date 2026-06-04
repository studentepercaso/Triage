# Fix campione 10% repair_full - seed 20260312

- Data: `2026-03-11`
- Dataset: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Campione casuale: `71` voci su `708`
- Seed: `20260312`

## Esito finale del campione

- Major: `0`
- Minor: `11`
- OK: `60`

Nota: gli `11` casi `minor` residui sono falsi positivi dell'euristica locale su acronimi o terminologia clinica internazionale (`CrCL`, `DJD`, `DPM`, `TLI`, `SAMe`, `OCDP`, `IGF-I`) e non corrispondono più a errori strutturali o a frasi inglesi residue chiaramente da correggere.

## Correzioni applicate al dataset

- rimossi `164` marker di sezione riconosciuti ancora inglobati nel testo di altre sezioni
- promosse `24` sezioni target ancora in inglese o peggiori, sostituendole con il testo italiano corretto già presente nel leak della sezione precedente
- create `5` sezioni target mancanti quando il contenuto era presente solo come leak inline
- applicate `25` sostituzioni lessicali mirate emerse dal campione:
  - `reinserindo` -> `reinserendo`
  - `sgradevoli proprietari ai se` -> `sgradevoli ai proprietari se`
  - `Cage rest for CHF patients.` -> frase tradotta in italiano
  - `No restriction.` / `No restrictions.` -> `Nessuna restrizione.`
  - `See Client Education.` -> `Vedere educazione del proprietario.`
  - `Based on concurrent conditions.` -> `In base alle condizioni concomitanti.`
  - `gold standard` -> `standard di riferimento`
  - correzione grammaticale finale `il standard di riferimento` -> `lo standard di riferimento`
  - `spot on (permetrina)` -> `in pipetta topica (permetrina)`
- riallineato `testo_completo` alle sezioni correnti dopo i fix

## Verifiche tecniche

- marker sezione riconosciuti residui nel dataset: `0`
- controllo integrità locale: `0` sezioni sospette, `0` righe inglesi sospette, `0` titoli sospetti
- verifica importazione campione 50 voci:
  - page mancanti nel PDF: `0`
  - duplicati `page_number`: `0`
  - mismatch token-set `full_text` vs PDF: `0`
  - mismatch tipo contenuto: `0`

Report collegati:

- `tmp_audit_repair_full_sample_seed20260312_final.md`
- `REPORT_TMP_VERIFY_REPAIR_FULL_SAMPLE10_20260312_FINAL.md`

## Spot-check contenutistico

Ho verificato un sottoinsieme rappresentativo delle voci del campione su fonti veterinarie ufficiali.

- Cardiomiopatia restrittiva nei gatti: confermato che i segni e il trattamento dell'insufficienza cardiaca sono sovrapponibili a quelli della cardiomiopatia ipertrofica.
  - https://www.merckvetmanual.com/circulatory-system/cardiomyopathy-in-dogs-and-cats/restrictive-cardiomyopathy-in-dogs-and-cats
- Insufficienza pancreatica esocrina: confermato che il test sierico TLI e il test diagnostico di scelta in cani e gatti, con rilevanza anche di cobalamina e folati.
  - https://www.merckvetmanual.com/digestive-system/the-exocrine-pancreas/exocrine-pancreatic-insufficiency-in-dogs-and-cats
- Ipotiroidismo: confermato che il test di stimolazione con TSH e accurato ma limitato dalla disponibilita del TSH; il T4 totale resta utile come screening iniziale.
  - https://www.merckvetmanual.com/endocrine-system/the-thyroid-gland/hypothyroidism-in-animals
- Leishmaniosi del cane: confermato l'uso preventivo di piretroidi topici/collari e la disponibilita di vaccini in Europa e Brasile.
  - https://www.merckvetmanual.com/infectious-diseases/leishmaniosis/leishmaniosis-in-dogs

Conclusione operativa: il problema emerso da questo secondo campione non era piu la correttezza clinica di base, ma residui di segmentazione e localizzazione del testo. Quei pattern sono stati corretti in modo globale nel dataset.
