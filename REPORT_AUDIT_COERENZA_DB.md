# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-02-05T15:01:02Z
- Input: `veterinary_database_tradotto_aggiornato_pulito.json`
- Totale voci: **708**

## Sintesi

- Mismatch strong: **71**
- Mismatch medium: **9**
- Placeholder sezioni (&/N-D/N-A): **293**
- Testo IT 'english-heavy' (euristica): **69**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 605 | 1308 | strong | Adenite sebacea, granulomatosa | mismatch_titolo_testo_en (key anchor mancante: granulomatous); mismatch_titolo_testo_en (… | idx 253 pag 594: Encefalopatia ischemica felina |
| 2 | 606 | 1310 | strong | Adenite sebacea, granulomatosa | mismatch_titolo_testo_en (key anchor mancante: granulomatous); mismatch_titolo_testo_en (… | idx 258 pag 606: Infezioni respiratorie feline (superiori). |
| 3 | 30 | 144 | strong | Aggressione verso i bambini: cani | mismatch_titolo_testo_en (key anchor mancante: aggression); mismatch_titolo_testo_en (0 t… | idx 306 pag 702: Iperplasia nodulare epatica e iperplasia d… |
| 4 | 34 | 152 | strong | Aggressione verso i bambini: cani | mismatch_titolo_testo_en (key anchor mancante: aggression); mismatch_titolo_testo_en (0 t… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 5 | 159 | 406 | strong | Anomalie oculari congenite | mismatch_titolo_testo_en (key anchor mancante: ocular); mismatch_titolo_testo_en (0 token… | idx 524 pag 1144: Ernia perineale di Rondeau (continua) |
| 6 | 181 | 450 | strong | Cisti dentigera | mismatch_titolo_testo_en (key anchor mancante: dentigerous); mismatch_titolo_testo_en (0 … | idx 557 pag 1212: Riproduttore di cani maschi (continua) |
| 7 | 203 | 494 | strong | Colle diisocianiche | mismatch_titolo_testo_en (key anchor mancante: diisocyanate); mismatch_titolo_testo_en (0… | idx 441 pag 976: Meningite/meningoencefalite/meningomielite… |
| 8 | 204 | 496 | strong | Colle diisocianiche | mismatch_titolo_testo_en (key anchor mancante: diisocyanate); mismatch_titolo_testo_en (0… | idx 24 pag 132: Aggressione verso gli esseri umani: gatti (… |
| 9 | 571 | 1240 | strong | Contusioni polmonari | mismatch_titolo_testo_en (key anchor mancante: contusions); mismatch_titolo_testo_en (0 t… | idx 570 pag 1238: Problemi comportamentali del cucciolo (co… |
| 10 | 575 | 1248 | strong | Contusioni polmonari | mismatch_titolo_testo_en (key anchor mancante: contusions); mismatch_titolo_testo_en (0 t… | idx 557 pag 1212: Riproduttore di cani maschi (continua) |
| 11 | 240 | 568 | strong | Disturbi delle ciglia (trichiasi/distichias… | mismatch_titolo_testo_en (key anchor mancante: distichiasis); mismatch_titolo_testo_en (0… | idx 428 pag 950: Tumori delle ghiandole mammarie – Cani (co… |
| 12 | 302 | 694 | strong | Emotorace | mismatch_titolo_testo_en (key anchor mancante: hemothorax); mismatch_titolo_testo_en (0 t… | idx 560 pag 1218: Enteropatia con perdita di proteine |
| 13 | 220 | 528 | strong | Encefalite secondaria a migrazione parassit… | mismatch_titolo_testo_en (key anchor mancante: encephalitis); mismatch_titolo_testo_en (0… | idx 41 pag 166: Anemia immunomediata |
| 14 | 377 | 846 | strong | Enteropatia immunoproliferativa dei Basenji | mismatch_titolo_testo_en (key anchor mancante: immunoproliferative); mismatch_titolo_test… | idx 492 pag 1078: Tossicosi da oppiacei/oppioidi |
| 15 | 378 | 848 | strong | Enteropatia immunoproliferativa dei Basenji | mismatch_titolo_testo_en (key anchor mancante: immunoproliferative); mismatch_titolo_test… | idx 673 pag 1448: Ritenzione urinaria, Funzionale |
| 16 | 380 | 852 | strong | Enteropatia immunoproliferativa dei Basenji | mismatch_titolo_testo_en (key anchor mancante: immunoproliferative); mismatch_titolo_test… | idx 395 pag 882: Cheratocongiuntivite secca |
| 17 | 223 | 534 | strong | Eosinofilia | mismatch_titolo_testo_en (key anchor mancante: eosinophilia); mismatch_titolo_testo_en (0… | idx 611 pag 1320: Disturbi dello sviluppo sessuale |
| 18 | 505 | 1104 | strong | Fallimento ovulatorio | mismatch_titolo_testo_en (key anchor mancante: ovulatory); mismatch_titolo_testo_en (0 to… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 19 | 68 | 222 | strong | Fistola artero-venosa e malformazione arter… | mismatch_titolo_testo_en (key anchor mancante: arteriovenous); mismatch_titolo_testo_en (… | idx 72 pag 230: Blocco atrioventricolare di primo grado |
| 20 | 287 | 664 | strong | Glicosuria | mismatch_titolo_testo_en (key anchor mancante: glucosuria); mismatch_titolo_testo_en (0 t… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 21 | 415 | 924 | strong | Infestazione da trematodi epatici | mismatch_titolo_testo_en (key anchor mancante: infestation); mismatch_titolo_testo_en (0 … | idx 249 pag 586: Malattia idiopatica delle basse vie urinar… |
| 22 | 417 | 928 | strong | Infestazione da trematodi epatici | mismatch_titolo_testo_en (key anchor mancante: infestation); mismatch_titolo_testo_en (0 … | idx 41 pag 166: Anemia immunomediata |
| 23 | 419 | 932 | strong | Infestazione da trematodi epatici | mismatch_titolo_testo_en (key anchor mancante: infestation); mismatch_titolo_testo_en (0 … | idx 260 pag 610: Diarrea dell'intestino crasso sensibile al… |
| 24 | 336 | 764 | strong | Ipercloremia | mismatch_titolo_testo_en (key anchor mancante: hyperchloremia); mismatch_titolo_testo_en … | idx 195 pag 478: Mellito con chetoacidosi (continua) |
| 25 | 337 | 766 | strong | Ipercloremia | mismatch_titolo_testo_en (key anchor mancante: hyperchloremia); mismatch_titolo_testo_en … | idx 534 pag 1164: Versamento pleurico |
| 26 | 339 | 770 | strong | Ipercloremia | mismatch_titolo_testo_en (key anchor mancante: hyperchloremia); mismatch_titolo_testo_en … | idx 344 pag 780: Iperfosfatemia |
| 27 | 83 | 252 | strong | Iperplasia prostatica benigna | mismatch_titolo_testo_en (key anchor mancante: hyperplasia); mismatch_titolo_testo_en (0 … | idx 50 pag 184: Tossicosi da antidepressivi: SSRI e SNRI |
| 28 | 365 | 822 | strong | Ipoparatiroidismo | mismatch_titolo_testo_en (key anchor mancante: hypoparathyroidism); mismatch_titolo_testo… | idx 195 pag 478: Mellito con chetoacidosi (continua) |
| 29 | 368 | 828 | strong | Ipostenuria | mismatch_titolo_testo_en (key anchor mancante: hyposthenuria); mismatch_titolo_testo_en (… | idx 5 pag 94: Acidosi Metabolica |
| 30 | 323 | 736 | strong | Istiocitosi cutanea | mismatch_titolo_testo_en (key anchor mancante: histiocytosis); mismatch_titolo_testo_en (… | idx 557 pag 1212: Riproduttore di cani maschi (continua) |
| 31 | 328 | 746 | strong | La sindrome di Horner | mismatch_titolo_testo_en (key anchor mancante: horner); mismatch_titolo_testo_en (0 token… | idx 550 pag 1198: Acquisita la Manovra Portosistemica (cont… |
| 32 | 427 | 948 | strong | Malocclusioni scheletriche e dentali | mismatch_titolo_testo_en (key anchor mancante: malocclusions); mismatch_titolo_testo_en (… | idx 534 pag 1164: Versamento pleurico |
| 33 | 433 | 960 | strong | Mastite | mismatch_titolo_testo_en (key anchor mancante: mastitis); mismatch_titolo_testo_en (0 tok… | idx 557 pag 1212: Riproduttore di cani maschi (continua) |
| 34 | 435 | 964 | strong | Mastite | mismatch_titolo_testo_en (key anchor mancante: mastitis); mismatch_titolo_testo_en (0 tok… | idx 524 pag 1144: Ernia perineale di Rondeau (continua) |
| 35 | 641 | 1380 | strong | Meningite-arterite sensibile agli steroidi:… | mismatch_titolo_testo_en (key anchor mancante: responsive); mismatch_titolo_testo_en (0 t… | idx 202 pag 492: Dente/Denti scoloriti di Lobprise (continu… |
| 36 | 485 | 1064 | strong | Nocardiosi/actinomicosi—cutanea | mismatch_titolo_testo_en (key anchor mancante: actinomycosis); mismatch_titolo_testo_en (… | idx 542 pag 1180: Terapia dell'avvelenamento (intossicazion… |
| 37 | 490 | 1074 | strong | Odontoma | mismatch_titolo_testo_en (key anchor mancante: odontoma); mismatch_titolo_testo_en (0 tok… | idx 78 pag 242: Azotemia e Uremia (continua) |
| 38 | 498 | 1090 | strong | Osteocondrodisplasia | mismatch_titolo_testo_en (key anchor mancante: osteochondrodysplasia); mismatch_titolo_te… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 39 | 499 | 1092 | strong | Osteocondrodisplasia | mismatch_titolo_testo_en (key anchor mancante: osteochondrodysplasia); mismatch_titolo_te… | idx 449 pag 992: Infezioni multiresistenti Koenig (continua) |
| 40 | 501 | 1096 | strong | Osteocondrodisplasia | mismatch_titolo_testo_en (key anchor mancante: osteochondrodysplasia); mismatch_titolo_te… | idx 441 pag 976: Meningite/meningoencefalite/meningomielite… |
| 41 | 502 | 1098 | strong | Osteocondrodisplasia | mismatch_titolo_testo_en (key anchor mancante: osteochondrodysplasia); mismatch_titolo_te… | idx 395 pag 882: Cheratocongiuntivite secca |
| 42 | 517 | 1130 | strong | Paraproteinemia | mismatch_titolo_testo_en (key anchor mancante: paraproteinemia); mismatch_titolo_testo_en… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 43 | 590 | 1278 | strong | Placenta trattenuta | mismatch_titolo_testo_en (key anchor mancante: retained); mismatch_titolo_testo_en (0 tok… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 44 | 549 | 1196 | strong | Policitemia Vera | mismatch_titolo_testo_en (key anchor mancante: polycythemia); mismatch_titolo_testo_en (0… | idx 193 pag 474: online Diabete insipido (continua) |
| 45 | 544 | 1184 | strong | Polioencefalomielite – Gatti | mismatch_titolo_testo_en (key anchor mancante: polioencephalomyelitis); mismatch_titolo_t… | idx 41 pag 166: Anemia immunomediata |
| 46 | 545 | 1186 | strong | Polioencefalomielite – Gatti | mismatch_titolo_testo_en (key anchor mancante: polioencephalomyelitis); mismatch_titolo_t… | idx 41 pag 166: Anemia immunomediata |
| 47 | 276 | 642 | strong | Reflusso gastroesofageo | mismatch_titolo_testo_en (key anchor mancante: gastroesophageal); mismatch_titolo_testo_e… | idx 269 pag 628: Dilatazione gastrica e sindrome del volvolo |
| 48 | 608 | 1314 | strong | Seminoma | mismatch_titolo_testo_en (key anchor mancante: seminoma); mismatch_titolo_testo_en (0 tok… | idx 51 pag 186: Tossicosi antidepressiva – Triciclici |
| 49 | 610 | 1318 | strong | Seminoma | mismatch_titolo_testo_en (key anchor mancante: seminoma); mismatch_titolo_testo_en (0 tok… | idx 450 pag 994: Soffi, cuore |
| 50 | 355 | 802 | strong | Sindrome da iperviscosità | mismatch_titolo_testo_en (key anchor mancante: hyperviscosity); mismatch_titolo_testo_en … | idx 623 pag 1344: Disbiosi dell'intestino tenue |
| 51 | 657 | 1412 | strong | Tetralogia di Fallot | mismatch_titolo_testo_en (key anchor mancante: tetralogy); mismatch_titolo_testo_en (0 to… | idx 41 pag 166: Anemia immunomediata |
| 52 | 392 | 876 | strong | Tossicosi da ivermectina e altri lattoni ma… | mismatch_titolo_testo_en (key anchor mancante: macrocyclic); mismatch_titolo_testo_en (0 … | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 53 | 439 | 972 | strong | Tumori melanocitici, pelle e dita | mismatch_titolo_testo_en (key anchor mancante: melanocytic); mismatch_titolo_testo_en (0 … | idx 230 pag 548: Corpi estranei esofagei (continua) |
| 54 | 704 | 1512 | strong | Vomito cronico | mismatch_titolo_testo_en (key anchor mancante: vomiting); mismatch_titolo_testo_en (0 tok… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 55 | 239 | 566 | strong | Disturbi delle ciglia (trichiasi/distichias… | mismatch_titolo_testo_en (key anchor mancante: distichiasis); placeholder_sezioni: PRECAU… | idx 395 pag 882: Cheratocongiuntivite secca |
| 56 | 241 | 570 | strong | Disturbi delle ciglia (trichiasi/distichias… | mismatch_titolo_testo_en (key anchor mancante: distichiasis) | idx 41 pag 166: Anemia immunomediata |
| 57 | 613 | 1324 | strong | Sindrome di Shaker/Tremore, sensibile ai co… | mismatch_titolo_testo_en (key anchor mancante: corticosteroid) | idx 534 pag 1164: Versamento pleurico |
| 58 | 154 | 396 | strong | Anomalie oculari congenite | mismatch_titolo_testo_en (key anchor mancante: ocular) | idx 699 pag 1502: Trauma della colonna vertebrale (continua) |
| 59 | 156 | 400 | strong | Anomalie oculari congenite | mismatch_titolo_testo_en (key anchor mancante: ocular) | idx 534 pag 1164: Versamento pleurico |
| 60 | 351 | 794 | strong | Ipertensione arteriosa sistemica | mismatch_titolo_testo_en (key anchor mancante: hypertension); titolo_it_poco_riflesso_nel… | idx 47 pag 178: Deformità della crescita antibrachiale |
| 61 | 247 | 582 | strong | Osteite alveolare felina | mismatch_titolo_testo_en (key anchor mancante: alveolar) | idx 592 pag 1282: Rinite e sinusite (continua) |
| 62 | 686 | 1474 | strong | Sindrome uveodermatologica (VKH) | mismatch_titolo_testo_en (key anchor mancante: uveodermatologic) | idx 644 pag 1386: Subinvoluzione dei siti placentari |
| 63 | 10 | 104 | strong | Addome acuto | mismatch_titolo_testo_en (key anchor mancante: abdomen); titolo_it_poco_riflesso_nel_test… | idx 237 pag 562: Insufficienza pancreatica esocrina |
| 64 | 13 | 110 | strong | Addome acuto | mismatch_titolo_testo_en (key anchor mancante: abdomen); titolo_it_poco_riflesso_nel_test… | idx 269 pag 628: Dilatazione gastrica e sindrome del volvolo |
| 65 | 292 | 674 | strong | Filariosi cardiopolmonare: gatti | mismatch_titolo_testo_en (key anchor mancante: heartworm); titolo_it_poco_riflesso_nel_te… | idx 24 pag 132: Aggressione verso gli esseri umani: gatti (… |
| 66 | 315 | 720 | strong | Sindrome epatocutanea | mismatch_titolo_testo_en (key anchor mancante: hepatocutaneous) | idx 284 pag 658: Epatopatia vacuolare di tipo glicogeno (co… |
| 67 | 705 | 1514 | strong | Vomito cronico | mismatch_titolo_testo_en (key anchor mancante: vomiting); titolo_it_poco_riflesso_nel_tes… | idx 560 pag 1218: Enteropatia con perdita di proteine |
| 68 | 102 | 292 | strong | Infezioni da coronavirus canino | mismatch_titolo_testo_en (key anchor mancante: coronavirus) | idx 557 pag 1212: Riproduttore di cani maschi (continua) |
| 69 | 103 | 294 | strong | Infezioni da coronavirus canino | mismatch_titolo_testo_en (key anchor mancante: coronavirus) | idx 310 pag 710: Epatite canina infettiva (virale). |
| 70 | 136 | 360 | strong | Malattia renale cronica | mismatch_titolo_testo_en (key anchor mancante: kidney) | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 71 | 495 | 1084 | strong | Tumori della cavità orale, tumori maligni i… | mismatch_titolo_testo_en (key anchor mancante: undifferentiated) | idx 464 pag 1022: e miosite extraoculare (continua) |
| 72 | 681 | 1464 | medium | Urolitiasi, pseudo (sangue essiccato, mater… | mismatch_probabile_titolo_testo_en (anchor hit-rate basso) | idx 674 pag 1450: Ostruzione del tratto urinario |
| 73 | 693 | 1490 | medium | Aritmie ventricolari e morte improvvisa nei… | mismatch_probabile_titolo_testo_en (anchor hit-rate basso) | idx 698 pag 1500: online Tachicardia ventricolare (continua) |
| 74 | 695 | 1494 | medium | Aritmie ventricolari e morte improvvisa nei… | mismatch_probabile_titolo_testo_en (anchor hit-rate basso) | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 75 | 697 | 1498 | medium | Aritmie ventricolari e morte improvvisa nei… | mismatch_probabile_titolo_testo_en (anchor hit-rate basso) | idx 403 pag 900: Blocco di branca sinistra |
| 76 | 568 | 1234 | medium | Contusioni polmonari | mismatch_probabile_titolo_testo_en (key anchor mancante: contusions); titolo_it_poco_rifl… | idx 41 pag 166: Anemia immunomediata |
| 77 | 569 | 1236 | medium | Contusioni polmonari | mismatch_probabile_titolo_testo_en (key anchor mancante: contusions); titolo_it_poco_rifl… | idx 450 pag 994: Soffi, cuore |
| 78 | 232 | 552 | medium | Diverticoli esofagei | mismatch_probabile_titolo_testo_en (key anchor mancante: diverticula) | idx 230 pag 548: Corpi estranei esofagei (continua) |
| 79 | 506 | 1108 | medium | Fallimento ovulatorio | mismatch_probabile_titolo_testo_en (key anchor mancante: ovulatory); titolo_it_poco_rifle… | idx 616 pag 1330: e condizioni dei tendini (continua) |
| 80 | 318 | 726 | medium | Terapie epatosupportive | mismatch_probabile_titolo_testo_en (key anchor mancante: hepatosupportive) | idx 542 pag 1180: Terapia dell'avvelenamento (intossicazion… |
| 81 | 6 | 96 | info | Acne: gatti | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 82 | 622 | 1342 | info | Sindrome simile a Sjögren | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 83 | 431 | 956 | info | Tumori mastocitari | placeholder_sezioni: DIETA | — |
| 84 | 692 | 1488 | info | Aritmie ventricolari e morte improvvisa nei… | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 85 | 2 | 88 | info | Aborto, interruzione della gravidanza | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTICHE, RISULTATI_PATOLOG… | — |
| 86 | 213 | 514 | info | Acari dell'orecchio | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 87 | 550 | 1198 | info | Acquisita la Manovra Portosistemica (contin… | testo_it_con_molta_lingua_en | — |
| 88 | 604 | 1306 | info | Adenite sebacea, granulomatosa | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 89 | 17 | 118 | info | Adenocarcinoma renale | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 90 | 312 | 714 | info | Adenoma epatocellulare | placeholder_sezioni: CAUSE | — |
| 91 | 22 | 128 | info | Aggressione verso i bambini: cani | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 92 | 21 | 126 | info | Aggressione verso persone sconosciute e can… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 93 | 256 | 600 | info | Alopecia paraneoplastica felina | placeholder_sezioni: CAUSE | — |
| 94 | 39 | 162 | info | Anemia da malattia renale cronica | placeholder_sezioni: CAUSE | — |
| 95 | 41 | 166 | info | Anemia immunomediata | placeholder_sezioni: CAUSE | — |
| 96 | 40 | 164 | info | Anemia, aplastica | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI, CAUSE | — |
| 97 | 42 | 168 | info | Anemia, carenza di ferro | placeholder_sezioni: CAUSE | — |
| 98 | 35 | 154 | info | Anfetamine e tossicosi da farmaci ADD/ADHD | placeholder_sezioni: INCIDENZA/PREVALENZA, DIAGNOSTICA_IMMAGINI | — |
| 99 | 45 | 174 | info | Anisocoria | placeholder_sezioni: FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 100 | 152 | 392 | info | Anomalie oculari congenite | testo_it_con_molta_lingua_en | — |
| 101 | 46 | 176 | info | Anoressia | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 102 | 107 | 302 | info | Ansia da viaggio in macchina: cani e gatti | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 103 | 533 | 1162 | info | Appestare | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 104 | 691 | 1486 | info | Aritmie ventricolari e morte improvvisa nei… | placeholder_sezioni: CAUSE | — |
| 105 | 694 | 1492 | info | Aritmie ventricolari e morte improvvisa nei… | testo_it_con_molta_lingua_en | — |
| 106 | 3 | 90 | info | Ascesso | placeholder_sezioni: GENETICA | — |
| 107 | 390 | 872 | info | Atrofia dell'iride | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 108 | 16 | 116 | info | BASI | placeholder_sezioni: CAUSE | — |
| 109 | 18 | 120 | info | BASI | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE; testo_it_con_molta_lingua_en | — |
| 110 | 20 | 124 | info | BASI | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 111 | 52 | 188 | info | BASI | testo_it_con_molta_lingua_en | — |
| 112 | 57 | 200 | info | BASI | placeholder_sezioni: GENETICA, DIETA | — |
| 113 | 58 | 202 | info | BASI | placeholder_sezioni: FATTORI_RISCHIO | — |
| 114 | 59 | 204 | info | BASI | placeholder_sezioni: CAUSE | — |
| 115 | 60 | 206 | info | BASI | placeholder_sezioni: DIETA | — |
| 116 | 61 | 208 | info | BASI | placeholder_sezioni: CAUSE | — |
| 117 | 64 | 214 | info | BASI | placeholder_sezioni: CAUSE | — |
| 118 | 66 | 218 | info | BASI | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 119 | 71 | 228 | info | BASI | placeholder_sezioni: CAUSE | — |
| 120 | 80 | 246 | info | BASI | placeholder_sezioni: CAUSE | — |
| 121 | 85 | 256 | info | BASI | placeholder_sezioni: CAUSE | — |
| 122 | 90 | 268 | info | BASI | placeholder_sezioni: CAUSE | — |
| 123 | 94 | 276 | info | BASI | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 124 | 95 | 278 | info | BASI | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 125 | 96 | 280 | info | BASI | placeholder_sezioni: CAUSE | — |
| 126 | 99 | 286 | info | BASI | placeholder_sezioni: CAUSE | — |
| 127 | 100 | 288 | info | BASI | placeholder_sezioni: CAUSE | — |
| 128 | 121 | 330 | info | BASI | placeholder_sezioni: FARMACI_SCELTA, POSSIBILI_INTERAZIONI, CAUSE | — |
| 129 | 163 | 414 | info | BASI | testo_it_con_molta_lingua_en | — |
| 130 | 165 | 418 | info | BASI | placeholder_sezioni: CAUSE | — |
| 131 | 166 | 420 | info | BASI | placeholder_sezioni: CAUSE | — |
| 132 | 168 | 424 | info | BASI | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 133 | 170 | 428 | info | BASI | placeholder_sezioni: CAUSE | — |
| 134 | 186 | 460 | info | BASI | testo_it_con_molta_lingua_en | — |
| 135 | 188 | 464 | info | BASI | testo_it_con_molta_lingua_en | — |
| 136 | 236 | 560 | info | BASI | testo_it_con_molta_lingua_en | — |
| 137 | 265 | 620 | info | BASI | placeholder_sezioni: ASSISTENZA_INFERMIERISTICA, DIETA | — |
| 138 | 266 | 622 | info | BASI | placeholder_sezioni: GENETICA, ESAMI_EMATOCHIMICI_URINE; testo_it_con_molta_lingua_en | — |
| 139 | 270 | 630 | info | BASI | placeholder_sezioni: GENETICA | — |
| 140 | 271 | 632 | info | BASI | placeholder_sezioni: GENETICA | — |
| 141 | 280 | 650 | info | BASI | placeholder_sezioni: CAUSE | — |
| 142 | 282 | 654 | info | BASI | placeholder_sezioni: CAUSE | — |
| 143 | 285 | 660 | info | BASI | placeholder_sezioni: CAUSE | — |
| 144 | 335 | 760 | info | BASI | placeholder_sezioni: CAUSE | — |
| 145 | 362 | 816 | info | BASI | testo_it_con_molta_lingua_en | — |
| 146 | 411 | 916 | info | BASI | placeholder_sezioni: CAUSE | — |
| 147 | 413 | 920 | info | BASI | placeholder_sezioni: RISULTATI_PATOLOGICI | — |
| 148 | 414 | 922 | info | BASI | placeholder_sezioni: CAUSE | — |
| 149 | 416 | 926 | info | BASI | placeholder_sezioni: CAUSE | — |
| 150 | 421 | 936 | info | BASI | placeholder_sezioni: GENETICA | — |
| 151 | 424 | 942 | info | BASI | placeholder_sezioni: CAUSE | — |
| 152 | 426 | 946 | info | BASI | placeholder_sezioni: CAUSE | — |
| 153 | 429 | 952 | info | BASI | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 154 | 491 | 1076 | info | BASI | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 155 | 573 | 1244 | info | BASI | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 156 | 574 | 1246 | info | BASI | placeholder_sezioni: CAUSE | — |
| 157 | 579 | 1256 | info | BASI | testo_it_con_molta_lingua_en | — |
| 158 | 581 | 1260 | info | BASI | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 159 | 582 | 1262 | info | BASI | placeholder_sezioni: CAUSE | — |
| 160 | 583 | 1264 | info | BASI | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 161 | 586 | 1270 | info | BASI | placeholder_sezioni: CAUSE | — |
| 162 | 618 | 1334 | info | BASI | testo_it_con_molta_lingua_en | — |
| 163 | 619 | 1336 | info | BASI | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 164 | 621 | 1340 | info | BASI | placeholder_sezioni: GENETICA | — |
| 165 | 651 | 1400 | info | BASI | placeholder_sezioni: CAUSE | — |
| 166 | 87 | 262 | info | Blastomicosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIETA | — |
| 167 | 72 | 230 | info | Blocco atrioventricolare di primo grado | placeholder_sezioni: GENETICA | — |
| 168 | 73 | 232 | info | Blocco atrioventricolare di secondo grado –… | placeholder_sezioni: GENETICA, DIAGNOSTICA_IMMAGINI | — |
| 169 | 593 | 1284 | info | Blocco di branca destra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZ… | — |
| 170 | 403 | 900 | info | Blocco di branca sinistra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABO… | — |
| 171 | 402 | 898 | info | Blocco fascicolare anteriore sinistro | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ALTRI_TEST_LABORATORIO, CONSIDERAZIONI_CH… | — |
| 172 | 666 | 1432 | info | Carcinoma a cellule di transizione | placeholder_sezioni: GENETICA | — |
| 173 | 636 | 1370 | info | Carcinoma a cellule squamose del piano nasa… | placeholder_sezioni: CAUSE | — |
| 174 | 637 | 1372 | info | Carcinoma a cellule squamose, lingua | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 175 | 634 | 1366 | info | Carcinoma a cellule squamose, orecchio | placeholder_sezioni: CAUSE | — |
| 176 | 635 | 1368 | info | Carcinoma a cellule squamose, polmone | placeholder_sezioni: CAUSE | — |
| 177 | 115 | 318 | info | Cardiomiopatia ipertrofica – Gatti (continu… | testo_it_con_molta_lingua_en | — |
| 178 | 116 | 320 | info | Cardiomiopatia ipertrofica: cani | placeholder_sezioni: CAUSE | — |
| 179 | 110 | 308 | info | Cardiomiopatia, ventricolo destro aritmogen… | placeholder_sezioni: CAUSE | — |
| 180 | 140 | 368 | info | Carenza del fattore della coagulazione | testo_it_con_molta_lingua_en | — |
| 181 | 142 | 372 | info | Carenza di cobalamina | placeholder_sezioni: CAUSE | — |
| 182 | 532 | 1160 | info | Carenza di fosfofruttochinasi | placeholder_sezioni: CAUSE | — |
| 183 | 179 | 446 | info | Carie dentale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 184 | 125 | 338 | info | Chemodectoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 185 | 395 | 882 | info | Cheratocongiuntivite secca | placeholder_sezioni: CAUSE | — |
| 186 | 180 | 448 | info | Cisti dentigera | placeholder_sezioni: CAUSE | — |
| 187 | 175 | 438 | info | Citauxzoonosi | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 188 | 126 | 340 | info | Clamidiosi: gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 189 | 141 | 370 | info | Coagulopatia della malattia epatica | placeholder_sezioni: CAUSE | — |
| 190 | 143 | 374 | info | Coccidioidomicosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 191 | 144 | 376 | info | Coccidiosi | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 192 | 146 | 380 | info | Colibacillosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 193 | 201 | 490 | info | Colle diisocianiche | placeholder_sezioni: CAUSE | — |
| 194 | 192 | 472 | info | Comportamento distruttivo di Landsberg: can… | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 195 | 191 | 470 | info | Comportamento distruttivo e di graffio: gat… | placeholder_sezioni: CAUSE | — |
| 196 | 132 | 352 | info | Condrosarcoma, seni nasali e paranasali | placeholder_sezioni: CAUSE | — |
| 197 | 566 | 1230 | info | Contusioni polmonari | placeholder_sezioni: CAUSE | — |
| 198 | 230 | 548 | info | Corpi estranei esofagei (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 199 | 171 | 430 | info | Cristalluria | testo_it_con_molta_lingua_en | — |
| 200 | 47 | 178 | info | Deformità della crescita antibrachiale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 201 | 202 | 492 | info | Dente/Denti scoloriti di Lobprise (continua) | placeholder_sezioni: DIETA, FARMACI_SCELTA, CAUSE | — |
| 202 | 7 | 98 | info | Dermatite da leccamento acrale | placeholder_sezioni: CAUSE | — |
| 203 | 645 | 1388 | info | Dermatite necrolitica superficiale | placeholder_sezioni: CAUSE | — |
| 204 | 182 | 452 | info | Dermatofitosi | testo_it_con_molta_lingua_en | — |
| 205 | 184 | 456 | info | Dermatosi erosive o ulcerative | testo_it_con_molta_lingua_en | — |
| 206 | 189 | 466 | info | Dermatosi indotte dal sole | placeholder_sezioni: CAUSE | — |
| 207 | 472 | 1038 | info | Dermatosi nasali: canine | testo_it_con_molta_lingua_en | — |
| 208 | 187 | 462 | info | Dermatosi papulonodulari | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 209 | 183 | 454 | info | Dermatosi, disturbi depigmentanti | testo_it_con_molta_lingua_en | — |
| 210 | 185 | 458 | info | Dermatosi, esfoliativa | testo_it_con_molta_lingua_en | — |
| 211 | 260 | 610 | info | Diarrea dell'intestino crasso sensibile all… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 212 | 198 | 484 | info | Diarrea, reattiva agli antibiotici | placeholder_sezioni: CAUSE | — |
| 213 | 208 | 504 | info | Disfagia | testo_it_con_molta_lingua_en | — |
| 214 | 630 | 1358 | info | Disrafismo spinale | placeholder_sezioni: CAUSE | — |
| 215 | 238 | 564 | info | Disturbi delle ciglia (trichiasi/distichias… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 216 | 460 | 1014 | info | Disturbi mieloproliferativi | placeholder_sezioni: CAUSE | — |
| 217 | 212 | 512 | info | Disuria, Pollachiuria e Stranguria | testo_it_con_molta_lingua_en | — |
| 218 | 229 | 546 | info | Diverticoli esofagei | placeholder_sezioni: ALTRI_TEST_LABORATORIO, POSSIBILI_INTERAZIONI, CAUSE | — |
| 219 | 295 | 680 | info | Emangiosarcoma, Milza e Fegato | placeholder_sezioni: GENETICA, DIETA, EDUCAZIONE_PROPRIETARIO, CAUSE, ATTIVITA | — |
| 220 | 293 | 676 | info | Emangiosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 221 | 294 | 678 | info | Emangiosarcoma, pelle | placeholder_sezioni: CAUSE | — |
| 222 | 296 | 682 | info | Ematemesi | placeholder_sezioni: GENETICA | — |
| 223 | 174 | 436 | info | Emopoiesi ciclica | placeholder_sezioni: CAUSE | — |
| 224 | 299 | 688 | info | Emotorace | placeholder_sezioni: CAUSE | — |
| 225 | 219 | 526 | info | Encefalite secondaria a migrazione parassit… | placeholder_sezioni: CAUSE | — |
| 226 | 560 | 1218 | info | Enteropatia con perdita di proteine | testo_it_con_molta_lingua_en | — |
| 227 | 376 | 844 | info | Enteropatia immunoproliferativa dei Basenji | placeholder_sezioni: CAUSE | — |
| 228 | 139 | 366 | info | Enterotossicosi da clostridi | titolo_it_poco_riflesso_nel_testo_it; testo_it_con_molta_lingua_en | — |
| 229 | 222 | 532 | info | Eosinofilia | placeholder_sezioni: CAUSE | — |
| 230 | 310 | 710 | info | Epatite canina infettiva (virale). | placeholder_sezioni: CAUSE | — |
| 231 | 309 | 708 | info | Epatite granulomatosa | placeholder_sezioni: CAUSE | — |
| 232 | 311 | 712 | info | Epatite, suppurativa e ascesso epatico | placeholder_sezioni: CAUSE | — |
| 233 | 225 | 538 | info | Epifora | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO; testo_it_con_molta… | — |
| 234 | 226 | 540 | info | Episclerite | placeholder_sezioni: CAUSE | — |
| 235 | 527 | 1150 | info | Ernia diaframmatica peritoneopericardica | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 236 | 319 | 728 | info | Ernia iatale | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 237 | 172 | 432 | info | Eruzioni cutanee da farmaci | placeholder_sezioni: CAUSE | — |
| 238 | 504 | 1102 | info | Fallimento ovulatorio | placeholder_sezioni: TRATTAMENTO, CAUSE | — |
| 239 | 580 | 1258 | info | Febbre Q | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 240 | 594 | 1286 | info | Febbre maculosa delle Montagne Rocciose | placeholder_sezioni: GENETICA | — |
| 241 | 603 | 1304 | info | Fenomeno Schiff-Sherrington | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 242 | 531 | 1158 | info | Feocromocitoma | testo_it_con_molta_lingua_en | — |
| 243 | 262 | 614 | info | Fibrosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 244 | 289 | 668 | info | Filariosi cardiopolmonare: gatti | placeholder_sezioni: CAUSE | — |
| 245 | 55 | 194 | info | Fistola artero-venosa e malformazione arter… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 246 | 274 | 638 | info | Gastroenterite eosinofila | placeholder_sezioni: FATTORI_RISCHIO | — |
| 247 | 352 | 796 | info | Gastropatia ipertrofica del piloro, cronica | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 248 | 277 | 644 | info | Giardiasi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNO… | — |
| 249 | 291 | 672 | info | Ictus e ipertermia (continua) | placeholder_sezioni: PRECAUZIONI, POSSIBILI_INTERAZIONI | — |
| 250 | 373 | 838 | info | Ileo | placeholder_sezioni: CAUSE | — |
| 251 | 624 | 1346 | info | Inalazione di fumo | placeholder_sezioni: CAUSE | — |
| 252 | 683 | 1468 | info | Inerzia uterina | placeholder_sezioni: CAUSE | — |
| 253 | 412 | 918 | info | Infestazione da trematodi epatici | placeholder_sezioni: CAUSE | — |
| 254 | 553 | 1204 | info | Infezione da poxvirus: gatti | placeholder_sezioni: CAUSE | — |
| 255 | 706 | 1516 | info | Infezione da virus del Nilo occidentale | placeholder_sezioni: CAUSE | — |
| 256 | 254 | 596 | info | Infezione da virus della leucemia felina (F… | placeholder_sezioni: GENETICA | — |
| 257 | 250 | 588 | info | Infezione da virus dell’immunodeficienza fe… | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE | — |
| 258 | 37 | 158 | info | Infezioni anaerobiche | placeholder_sezioni: CAUSE | — |
| 259 | 101 | 290 | info | Infezioni da coronavirus canino | placeholder_sezioni: CAUSE | — |
| 260 | 638 | 1374 | info | Infezioni da stafilococco | placeholder_sezioni: CAUSE | — |
| 261 | 455 | 1004 | info | Infezioni micobatteriche | placeholder_sezioni: CAUSE | — |
| 262 | 449 | 992 | info | Infezioni multiresistenti Koenig (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 263 | 258 | 606 | info | Infezioni respiratorie feline (superiori). | placeholder_sezioni: GENETICA | — |
| 264 | 237 | 562 | info | Insufficienza pancreatica esocrina | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE; testo_it_con_molta_lingua_en | — |
| 265 | 383 | 858 | info | Insulinoma | testo_it_con_molta_lingua_en | — |
| 266 | 389 | 870 | info | Intussuscezione | placeholder_sezioni: GENETICA | — |
| 267 | 344 | 780 | info | Iperfosfatemia | placeholder_sezioni: GENETICA | — |
| 268 | 341 | 774 | info | Iperosmolarità | testo_it_con_molta_lingua_en | — |
| 269 | 343 | 778 | info | Iperparatiroidismo renale secondario | placeholder_sezioni: CAUSE | — |
| 270 | 306 | 702 | info | Iperplasia nodulare epatica e iperplasia di… | placeholder_sezioni: CAUSE | — |
| 271 | 82 | 250 | info | Iperplasia prostatica benigna | placeholder_sezioni: CAUSE | — |
| 272 | 345 | 782 | info | Ipersomatotropismo/Acromegalia nei gatti | placeholder_sezioni: CAUSE | — |
| 273 | 358 | 808 | info | Ipocloremia | placeholder_sezioni: GENETICA, INCIDENZA/PREVALENZA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTI… | — |
| 274 | 366 | 824 | info | Ipopione e riacutizzazione dei lipidi | placeholder_sezioni: CAUSE | — |
| 275 | 324 | 738 | info | La sindrome di Horner | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, CAUSE | — |
| 276 | 405 | 904 | info | Leiomioma, Stomaco, Intestino Tenue e Crasso | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 277 | 406 | 906 | info | Leishmaniosi | placeholder_sezioni: CAUSE | — |
| 278 | 407 | 908 | info | Leishmaniosi | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE; testo_it_con_molta_lingua_en | — |
| 279 | 408 | 910 | info | Leptospirosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 280 | 217 | 522 | info | Lesioni al cavo elettrico | placeholder_sezioni: CAUSE | — |
| 281 | 409 | 912 | info | Leucemia Linfocitica Cronica | placeholder_sezioni: CAUSE | — |
| 282 | 410 | 914 | info | Leucocitosi di Camus (continua) | placeholder_sezioni: FARMACI | — |
| 283 | 423 | 940 | info | Linfoma cutaneo epiteliotropico | placeholder_sezioni: CAUSE | — |
| 284 | 700 | 1504 | info | Malattia Vestibolare, Geriatria-Cani | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 285 | 600 | 1298 | info | Malattia da avvelenamento da salmone | placeholder_sezioni: CAUSE | — |
| 286 | 387 | 866 | info | Malattia del disco intervertebrale, toracol… | testo_it_con_molta_lingua_en | — |
| 287 | 385 | 862 | info | Malattia del disco intervertebrale: gatti | placeholder_sezioni: CAUSE | — |
| 288 | 388 | 868 | info | Malattia del disco toracolombare (continua) | testo_it_con_molta_lingua_en | — |
| 289 | 522 | 1140 | info | Malattia del pericardio | placeholder_sezioni: GENETICA | — |
| 290 | 470 | 1034 | info | Malattia della valvola mitrale (continua) | testo_it_con_molta_lingua_en | — |
| 291 | 124 | 336 | info | Malattia di Chagas (tripanosomiasi american… | placeholder_sezioni: CAUSE | — |
| 292 | 404 | 902 | info | Malattia di Legg-Calvé-Perthes | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 293 | 321 | 732 | info | Malattie istiocitiche: cani e gatti | placeholder_sezioni: CAUSE | — |
| 294 | 151 | 390 | info | Malattie renali congenite e dello sviluppo | testo_it_con_molta_lingua_en | — |
| 295 | 205 | 498 | info | Malformazione della placca duttale (fibrosi… | placeholder_sezioni: CAUSE | — |
| 296 | 425 | 944 | info | Malocclusioni scheletriche e dentali | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 297 | 432 | 958 | info | Mastite | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 298 | 436 | 966 | info | Megaesofago (continua) | testo_it_con_molta_lingua_en | — |
| 299 | 639 | 1376 | info | Meningite-arterite sensibile agli steroidi:… | placeholder_sezioni: CAUSE | — |
| 300 | 441 | 976 | info | Meningite/meningoencefalite/meningomielite … | testo_it_con_molta_lingua_en | — |
| 301 | 442 | 978 | info | Meningoencefalomielite eosinofila | placeholder_sezioni: CAUSE | — |
| 302 | 446 | 986 | info | Metaemoglobinemia | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 303 | 447 | 988 | info | Metrite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 304 | 177 | 442 | info | Micosi cutanee profonde | placeholder_sezioni: GENETICA | — |
| 305 | 457 | 1008 | info | Micotossicosi: aflatossina | placeholder_sezioni: CAUSE | — |
| 306 | 261 | 612 | info | Mielopatia embolica fibrocartilaginea | placeholder_sezioni: GENETICA | — |
| 307 | 459 | 1012 | info | Mielopatia—Paresi/Paralisi—Gatti | testo_it_con_molta_lingua_en | — |
| 308 | 462 | 1018 | info | Miocardite (continua) | testo_it_con_molta_lingua_en | — |
| 309 | 466 | 1026 | info | Miopatia non infiammatoria: miotonia eredit… | placeholder_sezioni: CAUSE | — |
| 310 | 467 | 1028 | info | Miopatia, non infiammatoria-metabolica | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 311 | 463 | 1020 | info | Miopatia: distrofia muscolare ereditaria le… | placeholder_sezioni: CAUSE | — |
| 312 | 469 | 1032 | info | Mixedema e coma mixedema | placeholder_sezioni: CAUSE | — |
| 313 | 268 | 626 | info | Mucocele della cistifellea | placeholder_sezioni: CAUSE | — |
| 314 | 599 | 1296 | info | Mucocele salivare | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 315 | 448 | 990 | info | Mucopolisaccaridosi | placeholder_sezioni: CAUSE | — |
| 316 | 354 | 800 | info | Myrna Ifema (continua) | testo_it_con_molta_lingua_en | — |
| 317 | 471 | 1036 | info | Narcolessia e Cataplessia | placeholder_sezioni: CAUSE | — |
| 318 | 481 | 1056 | info | Nefrotossicità indotta da farmaci | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI; testo_it_con_molta_lin… | — |
| 319 | 598 | 1294 | info | Nematodi (Ascariasis) | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 320 | 669 | 1440 | info | Neurite del trigemino, idiopatica | placeholder_sezioni: CAUSE | — |
| 321 | 486 | 1066 | info | Nistagmo | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 322 | 484 | 1062 | info | Nocardiosi/actinomicosi—cutanea | placeholder_sezioni: CAUSE | — |
| 323 | 487 | 1068 | info | Obesità | placeholder_sezioni: ALTRI_TEST_LABORATORIO, RISULTATI_PATOLOGICI | — |
| 324 | 489 | 1072 | info | Odontoma | placeholder_sezioni: CAUSE | — |
| 325 | 246 | 580 | info | Osteite alveolare felina | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 326 | 497 | 1088 | info | Osteocondrodisplasia | placeholder_sezioni: CAUSE | — |
| 327 | 255 | 598 | info | Panleucopenia felina | placeholder_sezioni: GENETICA | — |
| 328 | 510 | 1116 | info | Panosteite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CONSID… | — |
| 329 | 513 | 1122 | info | Paralisi | testo_it_con_molta_lingua_en | — |
| 330 | 516 | 1128 | info | Paraproteinemia | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 331 | 675 | 1452 | info | Parassiti delle vie urinarie | placeholder_sezioni: CAUSE | — |
| 332 | 244 | 576 | info | Paure, fobie e ansie: gatti | placeholder_sezioni: CAUSE | — |
| 333 | 399 | 892 | info | Perforazione laringea e tracheale | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 334 | 519 | 1134 | info | Petto escavato | placeholder_sezioni: CAUSE | — |
| 335 | 588 | 1274 | info | Placenta trattenuta | placeholder_sezioni: CAUSE | — |
| 336 | 535 | 1166 | info | Pneumocistosi | placeholder_sezioni: CAUSE | — |
| 337 | 541 | 1178 | info | Pododermite | titolo_it_poco_riflesso_nel_testo_it | — |
| 338 | 546 | 1188 | info | Policitemia Vera | placeholder_sezioni: CAUSE | — |
| 339 | 543 | 1182 | info | Polioencefalomielite – Gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 340 | 537 | 1170 | info | Polmonite eosinofila | placeholder_sezioni: GENETICA | — |
| 341 | 556 | 1210 | info | Proptosi | placeholder_sezioni: CAUSE | — |
| 342 | 654 | 1406 | info | Protrusione della terza palpebra (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 343 | 563 | 1224 | info | Prurito | testo_it_con_molta_lingua_en | — |
| 344 | 565 | 1228 | info | Ptialismo | placeholder_sezioni: GENETICA | — |
| 345 | 275 | 640 | info | Reflusso gastroesofageo | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 346 | 477 | 1048 | info | Rianimazione neonatale e assistenza neonata… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 347 | 372 | 836 | info | Ritmo idioventricolare | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 348 | 451 | 996 | info | Rottura muscolare (strappo muscolare) | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 349 | 607 | 1312 | info | Seminoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 350 | 614 | 1326 | info | Shock di Aherne, ipovolemico (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |

Mostrate 350 righe su 407. Vedi il JSON per la lista completa e i top‑3 suggerimenti.

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
