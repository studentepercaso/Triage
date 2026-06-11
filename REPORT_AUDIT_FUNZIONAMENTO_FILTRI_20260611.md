# Audit Funzionamento Filtri
Data: 2026-06-11T13:30:30Z
Master: 1616 | Web: 1733 | Triage: 923

## 3.1 Filtro tipo_contenuto
- Web entries non-disease o con tipo inferito diverso: **814**
| idx | Nome | Dichiarato | Nota |
|---|---|---|---|
| 245 | Diarrea dell'intestino crasso sensibile alle fibre | disease | inferito: lab_test |
| 252 | Reazioni alimentari (gastrointestinali), avverse | disease | inferito: lab_test |
| 381 | Leiomioma, Stomaco, Intestino Tenue e Crasso | disease | inferito: lab_test |
| 592 | Disbiosi dell'intestino tenue | disease | inferito: lab_test |
| 673 | Emocromo completo (CBC) | lab_test | non-disease nel web |
| 674 | Profilo biochimico sierico | lab_test | non-disease nel web |
| 675 | Profilo coagulativo (PT, aPTT, fibrinogeno) | lab_test | non-disease nel web |
| 676 | Elettroliti sierici | lab_test | non-disease nel web |
| 677 | fPLI / Spec fPL (lipasi pancreatica felina) | lab_test | non-disease nel web |
| 678 | cPLI / Spec cPL (lipasi pancreatica canina) | lab_test | non-disease nel web |
| 679 | TLI (Trypsin-Like Immunoreactivity) | lab_test | non-disease nel web |
| 680 | SDMA (dimetilarginina simmetrica) | lab_test | non-disease nel web |
| 681 | NT-proBNP (peptide natriuretico) | lab_test | non-disease nel web |
| 682 | Troponina cardiaca (cTnI) | lab_test | non-disease nel web |
| 683 | D-dimero | lab_test | non-disease nel web |
| 684 | Lattato sierico | lab_test | non-disease nel web |
| 685 | Proteina C-reattiva (CRP) | lab_test | non-disease nel web |
| 686 | Calprotectina fecale e S100A12 | lab_test | non-disease nel web |
| 687 | T4 totale e fT4 (ormoni tiroidei) | lab_test | non-disease nel web |
| 688 | TSH canino | lab_test | non-disease nel web |

Distribuzione tipo nel master:
- disease: 863
- lab_test: 7
- procedure: 746

## 3.2 Filtro specie
- Solo cane: 219
- Solo gatto: 108
- Entrambi: 787
- **Sconosciuto (falsi positivi): 619**
- Mismatch nome↔detect: **7**
| idx | Nome | Problema |
|---|---|---|
| 406 | Comportamento di marcatura, vagabondaggio e monta:… | nome dice gatto, detect no |
| 896 | Farmaco: Canfora Cristalli Naturali | nome dice cane, detect no |
| 1091 | Farmaco: Glicosaminoglicano Polisolfato | nome dice cane, detect no |
| 1191 | Farmaco: Microsporum Canis Inattivato | nome dice cane, detect no |
| 1414 | Farmaco: Virus Del Vaiolo Canarino Ricombinante In… | nome dice cane, detect no |
| 1451 | Farmaco: Virus Vaiolo Canarino Ricombinante Per In… | nome dice cane, detect no |
| 1629 | [EM] Ventilazione meccanica | nome dice cane, detect no |

## 3.3 Query di test (20 query × modo 'all')
| Query | #Risultati | Status | Top 3 |
|---|---|---|---|
| vomito | 263 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - C… |
| diarrea | 170 | **MISS** | Aborto spontaneo (interruzione precoce della gravidanza) - C… |
| tosse | 90 | OK | Adenocarcinoma della tiroide: cani, Fistola artero-venosa e … |
| zoppia | 51 | OK | Tromboembolia aortica, Fistola artero-venosa e malformazione… |
| anemia | 174 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| diabete | 89 | **MISS** | Ascesso, Acidosi Metabolica, Alopecia—Gatti |
| insufficienza renale | 94 | OK | Ascesso, Acidosi Metabolica, Adenocarcinoma del sacco anale |
| epilessia | 17 | OK | Epilessia genetica (idiopatica): cani, Ipoparatiroidismo, To… |
| dermatite | 56 | OK | Acne: gatti, Dermatite da leccamento acrale, Alopecia—Gatti |
| tumore | 100 | **MISS** | Adenocarcinoma del sacco anale, Adenocarcinoma, Pancreas, Ad… |
| piometra | 33 | **MISS** | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| parvovirosi | 2 | OK | Parvovirus canino (parvovirosi), PCR diagnostica veterinaria |
| FIP | 47 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| pancreatite | 79 | **MISS** | Ascesso, Addome acuto, RISULTATI PATOLOGICI Dipende dall'ezi… |
| linfoma | 100 | **MISS** | Adenocarcinoma nasale, Adenocarcinoma renale, Alopecia—Gatti |
| cushing | 25 | **MISS** | Iperfosfatasemia alcalina nei cani, Alopecia—Gatti, Alopecia… |
| addison | 13 | OK | Acidosi Metabolica, Alopecia non infiammatoria: cani, Artrit… |
| ipertiroidismo | 55 | **MISS** | Adenocarcinoma della tiroide: cani, Alopecia—Gatti, Blocco a… |
| glaucoma | 32 | **MISS** | Anisocoria, Uveite anteriore: gatti, Uveite anteriore: cani |
| otite | 28 | **MISS** | Ascesso, Anisocoria, Colibacillosi |

**10/20 query senza risultato atteso**

## 3.4 Voci legittime bloccate da isSearchBlockedEntry
- Voci bloccate con ≥3 sezioni reali (probabili falsi positivi): **0**

## 3.5 Matrice filtri triage (specie × età × sesso)
| Specie | Età | Sesso | Candidati | Alert |
|---|---|---|---|---|
| dog | young | male | 1590 |  |
| dog | young | female | 1570 |  |
| dog | adult | male | 1590 |  |
| dog | adult | female | 1570 |  |
| dog | senior | male | 1590 |  |
| dog | senior | female | 1570 |  |
| cat | young | male | 1480 |  |
| cat | young | female | 1468 |  |
| cat | adult | male | 1480 |  |
| cat | adult | female | 1468 |  |
| cat | senior | male | 1480 |  |
| cat | senior | female | 1468 |  |

**Combinazioni con <50 candidati: 0/12**