# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-03-11T15:30:43Z
- Input: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json`
- Totale voci: **708**

## Sintesi

- Mismatch strong: **1**
- Mismatch medium: **0**
- Placeholder sezioni (&/N-D/N-A): **139**
- Testo IT 'english-heavy' (euristica): **1**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 315 | 720 | strong | 1| DDC | mismatch_titolo_testo_en (0 token trovati) | idx 204 pag 496: Coagulazione intravascolare disseminata |
| 2 | 6 | 96 | info | Acne: gatti | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 3 | 622 | 1342 | info | Sindrome simile a Sjögren | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 4 | 431 | 956 | info | Tumori mastocitari | placeholder_sezioni: DIETA | — |
| 5 | 2 | 88 | info | Aborto, interruzione della gravidanza | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTICHE, RISULTATI_PATOLOG… | — |
| 6 | 213 | 514 | info | Acari dell'orecchio | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 7 | 550 | 1198 | info | Acquisita la Manovra Portosistemica | titolo_it_poco_riflesso_nel_testo_it | — |
| 8 | 604 | 1306 | info | Adenite sebacea, granulomatosa | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 9 | 18 | 120 | info | Adenocarcinoma della pelle (ghiandole sudor… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 10 | 22 | 128 | info | Aggressione verso i bambini: cani | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 11 | 95 | 278 | info | Allevamento, tempistica | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 12 | 33 | 150 | info | Alopecia—Cani | placeholder_sezioni: CONTROINDICAZIONI | — |
| 13 | 40 | 164 | info | Anemia, aplastica | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 14 | 35 | 154 | info | Anfetamine e tossicosi da farmaci ADD/ADHD | placeholder_sezioni: INCIDENZA/PREVALENZA, DIAGNOSTICA_IMMAGINI | — |
| 15 | 45 | 174 | info | Anisocoria | placeholder_sezioni: FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 16 | 46 | 176 | info | Anoressia | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 17 | 533 | 1162 | info | Appestare | titolo_it_poco_riflesso_nel_testo_it | — |
| 18 | 619 | 1336 | info | Aritmia sinusale | placeholder_sezioni: GENETICA | — |
| 19 | 57 | 200 | info | Artrite, settico | placeholder_sezioni: GENETICA, DIETA | — |
| 20 | 3 | 90 | info | Ascesso | placeholder_sezioni: GENETICA | — |
| 21 | 58 | 202 | info | Ascite | placeholder_sezioni: FATTORI_RISCHIO | — |
| 22 | 60 | 206 | info | Aspergillosi nasale | placeholder_sezioni: DIETA | — |
| 23 | 390 | 872 | info | Atrofia dell'iride | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 24 | 87 | 262 | info | Blastomicosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIETA | — |
| 25 | 72 | 230 | info | Blocco atrioventricolare di primo grado | placeholder_sezioni: GENETICA | — |
| 26 | 73 | 232 | info | Blocco atrioventricolare di secondo grado –… | placeholder_sezioni: GENETICA, DIAGNOSTICA_IMMAGINI | — |
| 27 | 593 | 1284 | info | Blocco di branca destra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZ… | — |
| 28 | 403 | 900 | info | Blocco di branca sinistra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABO… | — |
| 29 | 402 | 898 | info | Blocco fascicolare anteriore sinistro | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ALTRI_TEST_LABORATORIO, CONSIDERAZIONI_CH… | — |
| 30 | 100 | 288 | info | Campilobatteriosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 31 | 666 | 1432 | info | Carcinoma a cellule di transizione | placeholder_sezioni: GENETICA | — |
| 32 | 179 | 446 | info | Carie dentale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 33 | 125 | 338 | info | Chemodectoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 34 | 175 | 438 | info | Citauxzoonosi | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 35 | 126 | 340 | info | Clamidiosi: gatti | titolo_it_poco_riflesso_nel_testo_it | — |
| 36 | 144 | 376 | info | Coccidiosi | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI | — |
| 37 | 146 | 380 | info | Colibacillosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 38 | 291 | 672 | info | Colpo di calore e ipertermia | placeholder_sezioni: PRECAUZIONI | — |
| 39 | 68 | 222 | info | Complessi atriali prematuri | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 40 | 192 | 472 | info | Comportamento distruttivo: cani | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 41 | 230 | 548 | info | Corpi estranei esofagei | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 42 | 236 | 560 | info | Debolezza/collasso indotto dall'esercizio f… | testo_it_con_molta_lingua_en | — |
| 43 | 47 | 178 | info | Deformità della crescita antibrachiale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 44 | 589 | 1276 | info | Degenerazione retinica | placeholder_sezioni: CONTROINDICAZIONI | — |
| 45 | 202 | 492 | info | Dente/Denti scoloriti | placeholder_sezioni: DIETA, FARMACI_SCELTA | — |
| 46 | 181 | 450 | info | Dermatomiosite | placeholder_sezioni: DIETA | — |
| 47 | 187 | 462 | info | Dermatosi papulonodulari | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 48 | 194 | 476 | info | Diabete Mellito Con Stato Iperglicemico Ipe… | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI | — |
| 49 | 200 | 488 | info | Diarrea cronica—Cani | placeholder_sezioni: PRECAUZIONI | — |
| 50 | 506 | 1108 | info | Difetti palatali | placeholder_sezioni: PRECAUZIONI | — |
| 51 | 270 | 630 | info | Disturbi della motilità gastrica | placeholder_sezioni: GENETICA | — |
| 52 | 238 | 564 | info | Disturbi delle ciglia (trichiasi/distichias… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 53 | 460 | 1014 | info | Disturbi mieloproliferativi | titolo_it_poco_riflesso_nel_testo_it | — |
| 54 | 229 | 546 | info | Diverticoli esofagei | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 55 | 295 | 680 | info | Emangiosarcoma, Milza e Fegato | placeholder_sezioni: GENETICA, DIETA, EDUCAZIONE_PROPRIETARIO, CAUSE | — |
| 56 | 296 | 682 | info | Ematemesi | placeholder_sezioni: GENETICA | — |
| 57 | 139 | 366 | info | Enterotossicosi da clostridi | titolo_it_poco_riflesso_nel_testo_it | — |
| 58 | 225 | 538 | info | Epifora | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 59 | 527 | 1150 | info | Ernia diaframmatica peritoneopericardica | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 60 | 319 | 728 | info | Ernia iatale | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 61 | 504 | 1102 | info | Fallimento ovulatorio | placeholder_sezioni: TRATTAMENTO | — |
| 62 | 580 | 1258 | info | Febbre Q | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 63 | 594 | 1286 | info | Febbre maculosa delle Montagne Rocciose | placeholder_sezioni: GENETICA | — |
| 64 | 603 | 1304 | info | Fenomeno Schiff-Sherrington | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 65 | 66 | 218 | info | Fibrillazione atriale e flutter atriale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 66 | 692 | 1488 | info | Fibrillazione ventricolare | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 67 | 55 | 194 | info | Fistola artero-venosa e malformazione arter… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOSTICHE | — |
| 68 | 271 | 632 | info | Gastrite cronica | placeholder_sezioni: GENETICA | — |
| 69 | 274 | 638 | info | Gastroenterite eosinofila | placeholder_sezioni: FATTORI_RISCHIO | — |
| 70 | 352 | 796 | info | Gastropatia ipertrofica del piloro, cronica | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 71 | 277 | 644 | info | Giardiasi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNO… | — |
| 72 | 329 | 748 | info | Idronefrosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 73 | 254 | 596 | info | Infezione da virus della leucemia felina (F… | placeholder_sezioni: GENETICA | — |
| 74 | 250 | 588 | info | Infezione da virus dell’immunodeficienza fe… | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE | — |
| 75 | 413 | 920 | info | Infezione del tratto urinario inferiore, ba… | placeholder_sezioni: RISULTATI_PATOLOGICI | — |
| 76 | 449 | 992 | info | Infezioni multiresistenti | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 77 | 258 | 606 | info | Infezioni respiratorie feline (superiori). | placeholder_sezioni: GENETICA | — |
| 78 | 237 | 562 | info | Insufficienza pancreatica esocrina | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 79 | 389 | 870 | info | Intussuscezione | placeholder_sezioni: GENETICA | — |
| 80 | 344 | 780 | info | Iperfosfatemia | placeholder_sezioni: GENETICA | — |
| 81 | 265 | 620 | info | Ipersensibilità al morso delle pulci e cont… | placeholder_sezioni: ASSISTENZA_INFERMIERISTICA, DIETA | — |
| 82 | 358 | 808 | info | Ipocloremia | placeholder_sezioni: GENETICA, INCIDENZA/PREVALENZA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTI… | — |
| 83 | 121 | 330 | info | Ipoplasia cerebellare | placeholder_sezioni: FARMACI_SCELTA | — |
| 84 | 368 | 828 | info | Ipotermia | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 85 | 323 | 736 | info | Istoplasmosi | placeholder_sezioni: DIETA | — |
| 86 | 324 | 738 | info | La sindrome di Horner | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 87 | 405 | 904 | info | Leiomioma, Stomaco, Intestino Tenue e Crasso | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 88 | 407 | 908 | info | Leishmaniosi cutanea | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 89 | 408 | 910 | info | Leptospirosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 90 | 410 | 914 | info | Leucocitosi | placeholder_sezioni: FARMACI | — |
| 91 | 419 | 932 | info | Linfangectasia | placeholder_sezioni: CONTROINDICAZIONI | — |
| 92 | 421 | 936 | info | Linfoma: gatti | placeholder_sezioni: GENETICA | — |
| 93 | 168 | 424 | info | Malattia Del Legamento Crociato, Craniale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 94 | 700 | 1504 | info | Malattia Vestibolare, Geriatria-Cani | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 95 | 522 | 1140 | info | Malattia del pericardio | placeholder_sezioni: GENETICA | — |
| 96 | 404 | 902 | info | Malattia di Legg-Calvé-Perthes | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 97 | 432 | 958 | info | Mastite | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 98 | 446 | 986 | info | Metaemoglobinemia | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 99 | 447 | 988 | info | Metrite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 100 | 177 | 442 | info | Micosi cutanee profonde | placeholder_sezioni: GENETICA | — |
| 101 | 261 | 612 | info | Mielopatia embolica fibrocartilaginea | placeholder_sezioni: GENETICA | — |
| 102 | 467 | 1028 | info | Miopatia, non infiammatoria-metabolica | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 103 | 599 | 1296 | info | Mucocele salivare | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 104 | 481 | 1056 | info | Nefrotossicità indotta da farmaci | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI | — |
| 105 | 598 | 1294 | info | Nematodi (Ascariasis) | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI | — |
| 106 | 486 | 1066 | info | Nistagmo | placeholder_sezioni: GENETICA | — |
| 107 | 487 | 1068 | info | Obesità | placeholder_sezioni: ALTRI_TEST_LABORATORIO, RISULTATI_PATOLOGICI | — |
| 108 | 491 | 1076 | info | Oftalmia neonatale | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 109 | 498 | 1090 | info | Osteocondrosi | placeholder_sezioni: ASSISTENZA_SANITARIA | — |
| 110 | 255 | 598 | info | Panleucopenia felina | placeholder_sezioni: GENETICA | — |
| 111 | 510 | 1116 | info | Panosteite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CONSID… | — |
| 112 | 516 | 1128 | info | Paraproteinemia | titolo_it_poco_riflesso_nel_testo_it | — |
| 113 | 239 | 566 | info | Paresi e paralisi dei nervi facciali | placeholder_sezioni: PRECAUZIONI | — |
| 114 | 573 | 1244 | info | Piodermite | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 115 | 541 | 1178 | info | Pododermite | titolo_it_poco_riflesso_nel_testo_it | — |
| 116 | 543 | 1182 | info | Polioencefalomielite – Gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 117 | 583 | 1264 | info | Polipi rettoanali | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI | — |
| 118 | 537 | 1170 | info | Polmonite eosinofila | placeholder_sezioni: GENETICA | — |
| 119 | 287 | 664 | info | Pressatura della testa | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CONTROINDICAZIONI | — |
| 120 | 654 | 1406 | info | Protrusione della terza palpebra | placeholder_sezioni: PRECAUZIONI | — |
| 121 | 565 | 1228 | info | Ptialismo | placeholder_sezioni: GENETICA | — |
| 122 | 581 | 1260 | info | Rabbia | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 123 | 266 | 622 | info | Reazioni alimentari, dermatologiche | placeholder_sezioni: GENETICA, ESAMI_EMATOCHIMICI_URINE | — |
| 124 | 275 | 640 | info | Reflusso gastroesofageo | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 125 | 477 | 1048 | info | Rianimazione neonatale e assistenza neonata… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 126 | 585 | 1268 | info | Rigurgito | placeholder_sezioni: CONTROINDICAZIONI | — |
| 127 | 372 | 836 | info | Ritmo idioventricolare | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 128 | 601 | 1300 | info | Salmonellosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 129 | 607 | 1312 | info | Seminoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 130 | 614 | 1326 | info | Shock, ipovolemico | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 131 | 615 | 1328 | info | Shock, settico | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 132 | 450 | 994 | info | Soffi, cuore | placeholder_sezioni: FARMACI_SCELTA, CONTROINDICAZIONI | — |
| 133 | 123 | 334 | info | Spondilomielopatia cervicale (sindrome di W… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 134 | 327 | 744 | info | Sporcare la casa: cani | titolo_it_poco_riflesso_nel_testo_it | — |
| 135 | 326 | 742 | info | Sporcare la casa: gatti | titolo_it_poco_riflesso_nel_testo_it | — |
| 136 | 626 | 1350 | info | Starnuti, starnuti inversi, conati di vomito | placeholder_sezioni: GENETICA | — |
| 137 | 415 | 924 | info | Stenosi lombosacrale e sindrome della cauda… | placeholder_sezioni: CONTROINDICAZIONI | — |
| 138 | 474 | 1042 | info | Stenosi rinofaringea | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 139 | 621 | 1340 | info | Tachicardia sinusale | placeholder_sezioni: GENETICA | — |
| 140 | 317 | 724 | info | Terapie epatosupportive | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSI | — |
| 141 | 51 | 186 | info | Tossicosi antidepressiva – Triciclici | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CONSIDERAZIONI_CHIRURGICHE | — |
| 142 | 83 | 252 | info | Tossicosi da benzodiazepine e altri aiuti p… | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE, PRECAUZIONI | — |
| 143 | 391 | 874 | info | Tossicosi da ivermectina e altri lattoni ma… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 144 | 4 | 92 | info | Tossicosi da paracetamolo (APAP). | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE, CONSIDERAZIONI_CHIRURG… | — |
| 145 | 401 | 896 | info | Tossicosi da piombo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 146 | 629 | 1356 | info | Tossicosi da veleno di ragno: vedova nera | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 147 | 707 | 1518 | info | Tossicosi da xilitolo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE | — |
| 148 | 664 | 1428 | info | Toxoplasmosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 149 | 54 | 192 | info | Tromboembolia aortica | placeholder_sezioni: CONTROINDICAZIONI | — |
| 150 | 568 | 1234 | info | Tromboembolia polmonare | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI | — |
| 151 | 667 | 1434 | info | Tumore venereo trasmissibile | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 152 | 94 | 276 | info | Tumori al cervello | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 153 | 494 | 1082 | info | Tumori della cavità orale, tumori maligni i… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 154 | 688 | 1478 | info | Tumori vaginali | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 155 | 672 | 1446 | info | Ureterilitiasi | titolo_it_poco_riflesso_nel_testo_it | — |
| 156 | 235 | 558 | info | Vocalizzazione eccessiva e risvegli notturn… | placeholder_sezioni: GENETICA, RISULTATI_PATOLOGICI | — |
| 157 | 661 | 1420 | info | Zecche e controllo delle zecche | placeholder_sezioni: DIAGNOSI_DIFFERENZIALE | — |

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
