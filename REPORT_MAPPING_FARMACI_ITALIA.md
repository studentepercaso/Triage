# REPORT MAPPING FARMACI ITALIA

- Data analisi: 2026-02-06 16:14:11
- Database analizzato: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5_inline.json`
- Fonte Italia (medicinali veterinari): `medicinali_veterinari_it.json`

## Sintesi
- Candidati farmaco analizzati: **468**
- Disponibili in IT (match diretto): **125**
- Mappati da nome estero (RxNorm -> IT): **6**
- Non disponibili nel dataset veterinario IT: **42**
- Non verificabili automaticamente: **295**

Nota: il report verifica disponibilita nel dataset ufficiale dei medicinali veterinari; non copre automaticamente eventuale uso off-label di farmaci umani.

## Sostituzioni Proposte

| Termine nel DB | Principio attivo IT | Esempi medicinali veterinari IT | Occorrenze |
|---|---|---|---:|
| Atopica | CICLOSPORINA | ATOPLUS CAPSULE MOLLI PER CANI, ATOPLUS SOLUZIONE ORALE, CYCLAVANCE, MODULIS 100 MG/ML SOLUZIONE ORALE | 3 |
| Clavamox | acido clavulanico, amoxicillina, amoxicillina triidrato, potassio clavulanato | SYNULOX- 250 MG (A.I.P, SYNULOX- 50 MG (A.I.P, SYNULOX-500 MG (A.I.P | 2 |
| Cyclosporine | CICLOSPORINA | ATOPLUS CAPSULE MOLLI PER CANI, ATOPLUS SOLUZIONE ORALE, CYCLAVANCE, MODULIS 100 MG/ML SOLUZIONE ORALE | 2 |
| Suprelorin | DESLORELINA ACETATO | SUPRELORIN - IMPIANTI PER CANI E FURETTI | 2 |
| Lyrica | Pregabalin | BONQAT | 1 |
| Regu-Mate | ALTRENOGEST | ALTRESYN 4MG/ML, REGUMATE EQUINI, REGUMATE SUINI, SUIFERTIL | 1 |

## Non Disponibili Nel Dataset Veterinario IT

| Termine nel DB | Principi trovati (RxNorm) | Occorrenze |
|---|---|---:|
| Prednisone | prednisone | 12 |
| enalapril | enalapril, enalapril maleate | 10 |
| SAMe | S-adenosylmethionine | 6 |
| fenobarbital | phenobarbital, phenobarbital sodium | 5 |
| Gabapentin | gabapentin, gabapentin enacarbil | 4 |
| Accutane | isotretinoin | 3 |
| Doxorubicina | doxorubicin, doxorubicin hydrochloride, doxorubicin hydrochloride liposome, doxorubicin liposome | 3 |
| Mitoxantrone | mitoxantrone, mitoxantrone hydrochloride | 3 |
| Claritromicina | clarithromycin | 2 |
| Clopidogrel | clopidogrel, clopidogrel bisulfate | 2 |
| fluocinolone | fluocinolone, fluocinolone acetonide | 2 |
| hCG | chorionic gonadotropin, human chorionic gonadotropin | 2 |
| minociclina | minocycline, minocycline hydrochloride | 2 |
| Miralax | polyethylene glycol 3350 | 2 |
| Sotalolo | sotalol, sotalol hydrochloride | 2 |
| Abelcet | amphotericin B, amphotericin B lipid complex | 1 |
| Allis | orlistat | 1 |
| amfotericina B | amphotericin B, amphotericin B colloidal dispersion, amphotericin B lipid complex, amphotericin B liposomal | 1 |
| Antivert | meclizine, meclizine hydrochloride | 1 |
| Anzemet | dolasetron, dolasetron mesylate | 1 |
| Aranesp | darbepoetin alfa | 1 |
| Azitromicina | azithromycin, azithromycin anhydrous, azithromycin dihydrate, azithromycin monohydrate | 1 |
| Bell | belladonna extract, USP | 1 |
| Bonine | meclizine, meclizine hydrochloride | 1 |
| Cefoxitina | cefoxitin, cefoxitin sodium | 1 |
| Colace | docusate, docusate sodium | 1 |
| Colestiramina | cholestyramine resin | 1 |
| Digoxin Immune Fab | digoxin antibodies Fab fragments, ovine digoxin immune fab | 1 |
| Dolasetron | dolasetron, dolasetron mesylate | 1 |
| Dramamine | dimenhydrinate | 1 |
| Eliquis | apixaban | 1 |
| Eparina | heparin, heparin calcium, heparin sodium, heparin sodium, bovine | 1 |
| Famciclovir | famciclovir | 1 |
| Fenossibenzamina | phenoxybenzamine, phenoxybenzamine hydrochloride | 1 |
| Finasteride | finasteride | 1 |
| Flovent | fluticasone, fluticasone furoate, fluticasone propionate | 1 |
| Idralazina | hydralazine, hydralazine hydrochloride | 1 |
| Nexterone | amiodarone, amiodarone hydrochloride | 1 |
| Parlodel | bromocriptine | 1 |
| Protopam | pralidoxime, pralidoxime cation, pralidoxime chloride, pralidoxime iodide | 1 |
| Retin-A | tretinoin | 1 |
| SAM-e | S-adenosylmethionine | 1 |

## Match Diretti Piu Frequenti

| Termine nel DB | Match | Occorrenze |
|---|---|---:|
| Furosemide | atc_inglese, principio_attivo | 19 |
| Clindamicina | principio_attivo | 13 |
| amoxicillina | principio_attivo | 10 |
| Metronidazolo | principio_attivo | 10 |
| pimobendan | atc_inglese, principio_attivo | 10 |
| ciclosporina | atc_inglese, principio_attivo | 9 |
| desametasone | principio_attivo | 9 |
| prednisolone | atc_inglese, principio_attivo | 8 |
| ketoconazolo | principio_attivo | 7 |
| omeprazolo | principio_attivo | 7 |
| ampicillina | principio_attivo | 6 |
| Cloramfenicolo | principio_attivo | 6 |
| itraconazolo | principio_attivo | 6 |
| propofol | atc_inglese, principio_attivo | 6 |
| spironolattone | principio_attivo | 6 |
| benazepril | atc_inglese, principio_attivo | 5 |
| cimetidina | principio_attivo | 5 |
| enrofloxacina | principio_attivo | 5 |
| fenbendazolo | principio_attivo | 5 |
| meloxicam | atc_inglese, principio_attivo | 5 |
| neomicina | principio_attivo | 5 |
| triamcinolone | atc_inglese | 5 |
| amikacina | principio_attivo | 4 |
| bacitracina | principio_attivo | 4 |
| diazepam | atc_inglese, principio_attivo | 4 |
| doxiciclina | principio_attivo | 4 |
| eritromicina | principio_attivo | 4 |
| gentamicina | principio_attivo | 4 |
| tetraciclina | principio_attivo | 4 |
| acido clavulanico | principio_attivo | 3 |
| betametasone | principio_attivo | 3 |
| cabergolina | principio_attivo | 3 |
| clomipramina | principio_attivo | 3 |
| desametasone sodio fosfato | principio_attivo | 3 |
| fluoxetina | principio_attivo | 3 |
| lattulosio | principio_attivo | 3 |
| maropitant | atc_inglese, principio_attivo | 3 |
| Palladia | medicinale_veterinario | 3 |
| Pentobarbital | atc_inglese | 3 |
| pirantel | principio_attivo | 3 |
| selegilina | atc_inglese, principio_attivo | 3 |
| tramadolo | principio_attivo | 3 |
| vitamina E | principio_attivo | 3 |
| Acepromazina | principio_attivo | 2 |
| amlodipina | principio_attivo | 2 |
| antinfiammatorio | medicinale_veterinario | 2 |
| Butorfanolo | principio_attivo | 2 |
| cefazolina | atc_inglese, principio_attivo | 2 |
| Deslorelina acetato | principio_attivo | 2 |
| diclofenac | atc_inglese, principio_attivo | 2 |
| ferro | principio_attivo | 2 |
| hydrocortisone | atc_inglese | 2 |
| insulina | principio_attivo | 2 |
| ivermectina | principio_attivo | 2 |
| lidocaina | principio_attivo | 2 |
| magnesio | principio_attivo | 2 |
| metilprednisolone | principio_attivo | 2 |
| Naxcel | medicinale_veterinario | 2 |
| piroxicam | atc_inglese, principio_attivo | 2 |
| praziquantel | atc_inglese, principio_attivo | 2 |
| Ranitidina | principio_attivo | 2 |
| terbinafina | principio_attivo | 2 |
| tiabendazolo | principio_attivo | 2 |
| tilosina | principio_attivo | 2 |
| acido borico | principio_attivo | 1 |
| adrenalina | principio_attivo | 1 |
| Advantage Multi/Advocate | medicinale_veterinario | 1 |
| albendazolo | principio_attivo | 1 |
| amitraz | atc_inglese, principio_attivo | 1 |
| amoxicillina e ampicillina | principio_attivo | 1 |
| amoxicillina triidrato | principio_attivo | 1 |
| ampicillin | atc_inglese | 1 |
| antimoniato di meglumina | principio_attivo | 1 |
| atropina | principio_attivo | 1 |
| Baytril | medicinale_veterinario | 1 |
| buprenorphine | atc_inglese, principio_attivo | 1 |
| carprofen | atc_inglese, principio_attivo | 1 |
| Cefovecina | principio_attivo | 1 |
| Cerenia | medicinale_veterinario | 1 |
| chlorhexidine | atc_inglese | 1 |
