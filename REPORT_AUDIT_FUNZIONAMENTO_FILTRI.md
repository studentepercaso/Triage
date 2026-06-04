# Audit Funzionamento Filtri
Data: 2026-03-26T15:10:34Z
Master: 1616 | Web: 708 | Triage: 708

## 3.1 Filtro tipo_contenuto
- Web entries non-disease o con tipo inferito diverso: **4**
| idx | Nome | Dichiarato | Nota |
|---|---|---|---|
| 260 | Diarrea dell'intestino crasso sensibile alle fibre | disease | inferito: lab_test |
| 267 | Reazioni alimentari (gastrointestinali), avverse | disease | inferito: lab_test |
| 405 | Leiomioma, Stomaco, Intestino Tenue e Crasso | disease | inferito: lab_test |
| 623 | Disbiosi dell'intestino tenue | disease | inferito: lab_test |

Distribuzione tipo nel master:
- disease: 863
- lab_test: 7
- procedure: 746

## 3.2 Filtro specie
- Solo cane: 122
- Solo gatto: 68
- Entrambi: 402
- **Sconosciuto (falsi positivi): 116**
- Mismatch nome↔detect: **2**
| idx | Nome | Problema |
|---|---|---|
| 430 | Comportamento di marcatura, vagabondaggio e monta:… | nome dice gatto, detect no |
| 464 | Miopatia: miosite masticatoria ed extraoculare | nome dice gatto, detect no |

## 3.3 Query di test (20 query × modo 'all')
| Query | #Risultati | Status | Top 3 |
|---|---|---|---|
| vomito | 208 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - C… |
| diarrea | 138 | **MISS** | Aborto spontaneo (interruzione precoce della gravidanza) - C… |
| tosse | 65 | OK | Adenocarcinoma della tiroide: cani, Fistola artero-venosa e … |
| zoppia | 43 | OK | Tromboembolia aortica, Fistola artero-venosa e malformazione… |
| anemia | 146 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| diabete | 67 | **MISS** | Ascesso, Acidosi Metabolica, Alopecia—Gatti |
| insufficienza renale | 80 | OK | Ascesso, Acidosi Metabolica, Addome acuto |
| epilessia | 6 | OK | Epilessia genetica (idiopatica): cani, Ipoparatiroidismo, To… |
| dermatite | 50 | OK | Acne: gatti, Dermatite da leccamento acrale, Alopecia—Gatti |
| tumore | 84 | **MISS** | Adenocarcinoma del sacco anale, Adenocarcinoma, Pancreas, Ad… |
| piometra | 18 | **MISS** | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| parvovirosi | 0 | **MISS** | nessuno |
| FIP | 26 | OK | Aborto spontaneo (interruzione precoce della gravidanza) - G… |
| pancreatite | 56 | **MISS** | Ascesso, Addome acuto, Addome acuto |
| linfoma | 79 | **MISS** | Adenocarcinoma nasale, Adenocarcinoma renale, Alopecia—Gatti |
| cushing | 22 | **MISS** | Iperfosfatasemia alcalina nei cani, Alopecia—Gatti, Alopecia… |
| addison | 10 | OK | Acidosi Metabolica, Alopecia non infiammatoria: cani, Artrit… |
| ipertiroidismo | 39 | **MISS** | Adenocarcinoma della tiroide: cani, Alopecia—Gatti, Blocco a… |
| glaucoma | 25 | **MISS** | Anisocoria, Uveite anteriore: gatti, Uveite anteriore: cani |
| otite | 22 | **MISS** | Ascesso, Anisocoria, Colibacillosi |

**11/20 query senza risultato atteso**

## 3.4 Voci legittime bloccate da isSearchBlockedEntry
- Voci bloccate con ≥3 sezioni reali (probabili falsi positivi): **0**

## 3.5 Matrice filtri triage (specie × età × sesso)
| Specie | Età | Sesso | Candidati | Alert |
|---|---|---|---|---|
| dog | young | male | 607 |  |
| dog | young | female | 590 |  |
| dog | adult | male | 607 |  |
| dog | adult | female | 590 |  |
| dog | senior | male | 607 |  |
| dog | senior | female | 590 |  |
| cat | young | male | 553 |  |
| cat | young | female | 547 |  |
| cat | adult | male | 553 |  |
| cat | adult | female | 547 |  |
| cat | senior | male | 553 |  |
| cat | senior | female | 547 |  |

**Combinazioni con <50 candidati: 0/12**