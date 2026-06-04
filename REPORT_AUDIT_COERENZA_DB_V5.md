# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-02-05T18:58:57Z
- Input: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v5.json`
- Totale voci: **708**

## Sintesi

- Mismatch strong: **0**
- Mismatch medium: **0**
- Placeholder sezioni (&/N-D/N-A): **293**
- Testo IT 'english-heavy' (euristica): **68**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 6 | 96 | info | Acne: gatti | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 2 | 622 | 1342 | info | Sindrome simile a Sjögren | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 3 | 431 | 956 | info | Tumori mastocitari | placeholder_sezioni: DIETA | — |
| 4 | 354 | 800 | info | (ad esempio, malattia renale cronica, ipert… | testo_it_con_molta_lingua_en | — |
| 5 | 2 | 88 | info | Aborto, interruzione della gravidanza | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTICHE, RISULTATI_PATOLOG… | — |
| 6 | 213 | 514 | info | Acari dell'orecchio | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 7 | 550 | 1198 | info | Acquisita la Manovra Portosistemica (contin… | testo_it_con_molta_lingua_en | — |
| 8 | 604 | 1306 | info | Adenite sebacea, granulomatosa | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 9 | 18 | 120 | info | Adenocarcinoma della pelle (ghiandole sudor… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE; testo_it_con_molta_lingua_en | — |
| 10 | 17 | 118 | info | Adenocarcinoma renale | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 11 | 16 | 116 | info | Adenocarcinoma, Pancreas | placeholder_sezioni: CAUSE | — |
| 12 | 312 | 714 | info | Adenoma epatocellulare | placeholder_sezioni: CAUSE | — |
| 13 | 22 | 128 | info | Aggressione verso i bambini: cani | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 14 | 21 | 126 | info | Aggressione verso persone sconosciute e can… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 15 | 20 | 124 | info | Aggressione: tra cani in casa | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 16 | 95 | 278 | info | Allevamento, tempistica | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 17 | 256 | 600 | info | Alopecia paraneoplastica felina | placeholder_sezioni: CAUSE | — |
| 18 | 33 | 150 | info | Alopecia—Cani (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 19 | 39 | 162 | info | Anemia da malattia renale cronica | placeholder_sezioni: CAUSE | — |
| 20 | 41 | 166 | info | Anemia immunomediata | placeholder_sezioni: CAUSE | — |
| 21 | 40 | 164 | info | Anemia, aplastica | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI, CAUSE | — |
| 22 | 42 | 168 | info | Anemia, carenza di ferro | placeholder_sezioni: CAUSE | — |
| 23 | 35 | 154 | info | Anfetamine e tossicosi da farmaci ADD/ADHD | placeholder_sezioni: INCIDENZA/PREVALENZA, DIAGNOSTICA_IMMAGINI | — |
| 24 | 45 | 174 | info | Anisocoria | placeholder_sezioni: FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 25 | 152 | 392 | info | Anomalie oculari congenite | testo_it_con_molta_lingua_en | — |
| 26 | 46 | 176 | info | Anoressia | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 27 | 107 | 302 | info | Ansia da viaggio in macchina: cani e gatti | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 28 | 533 | 1162 | info | Appestare | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 29 | 619 | 1336 | info | Aritmia sinusale | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 30 | 691 | 1486 | info | Aritmie ventricolari e morte improvvisa nei… | placeholder_sezioni: CAUSE | — |
| 31 | 618 | 1334 | info | Arresto sinusale e blocco senoatriale | testo_it_con_molta_lingua_en | — |
| 32 | 57 | 200 | info | Artrite, settico | placeholder_sezioni: GENETICA, DIETA | — |
| 33 | 3 | 90 | info | Ascesso | placeholder_sezioni: GENETICA | — |
| 34 | 58 | 202 | info | Ascite | placeholder_sezioni: FATTORI_RISCHIO | — |
| 35 | 60 | 206 | info | Aspergillosi nasale | placeholder_sezioni: DIETA | — |
| 36 | 59 | 204 | info | Aspergillosi, invasiva disseminata | placeholder_sezioni: CAUSE | — |
| 37 | 390 | 872 | info | Atrofia dell'iride | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 38 | 80 | 246 | info | Bartonellosi | placeholder_sezioni: CAUSE | — |
| 39 | 87 | 262 | info | Blastomicosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIETA | — |
| 40 | 71 | 228 | info | Blocco atrioventricolare completo (terzo gr… | placeholder_sezioni: CAUSE | — |
| 41 | 72 | 230 | info | Blocco atrioventricolare di primo grado | placeholder_sezioni: GENETICA | — |
| 42 | 73 | 232 | info | Blocco atrioventricolare di secondo grado –… | placeholder_sezioni: GENETICA, DIAGNOSTICA_IMMAGINI | — |
| 43 | 593 | 1284 | info | Blocco di branca destra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZ… | — |
| 44 | 403 | 900 | info | Blocco di branca sinistra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABO… | — |
| 45 | 402 | 898 | info | Blocco fascicolare anteriore sinistro | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ALTRI_TEST_LABORATORIO, CONSIDERAZIONI_CH… | — |
| 46 | 96 | 280 | info | Bronchiectasie | placeholder_sezioni: CAUSE | — |
| 47 | 100 | 288 | info | Campilobatteriosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 48 | 666 | 1432 | info | Carcinoma a cellule di transizione | placeholder_sezioni: GENETICA | — |
| 49 | 636 | 1370 | info | Carcinoma a cellule squamose del piano nasa… | placeholder_sezioni: CAUSE | — |
| 50 | 637 | 1372 | info | Carcinoma a cellule squamose, lingua | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 51 | 634 | 1366 | info | Carcinoma a cellule squamose, orecchio | placeholder_sezioni: CAUSE | — |
| 52 | 635 | 1368 | info | Carcinoma a cellule squamose, polmone | placeholder_sezioni: CAUSE | — |
| 53 | 115 | 318 | info | Cardiomiopatia ipertrofica – Gatti (continu… | testo_it_con_molta_lingua_en | — |
| 54 | 116 | 320 | info | Cardiomiopatia ipertrofica: cani | placeholder_sezioni: CAUSE | — |
| 55 | 110 | 308 | info | Cardiomiopatia, ventricolo destro aritmogen… | placeholder_sezioni: CAUSE | — |
| 56 | 140 | 368 | info | Carenza del fattore della coagulazione | testo_it_con_molta_lingua_en | — |
| 57 | 142 | 372 | info | Carenza di cobalamina | placeholder_sezioni: CAUSE | — |
| 58 | 532 | 1160 | info | Carenza di fosfofruttochinasi | placeholder_sezioni: CAUSE | — |
| 59 | 179 | 446 | info | Carie dentale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 60 | 125 | 338 | info | Chemodectoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 61 | 395 | 882 | info | Cheratocongiuntivite secca | placeholder_sezioni: CAUSE | — |
| 62 | 180 | 448 | info | Cisti dentigera | placeholder_sezioni: CAUSE | — |
| 63 | 175 | 438 | info | Citauxzoonosi | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 64 | 126 | 340 | info | Clamidiosi: gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 65 | 141 | 370 | info | Coagulopatia della malattia epatica | placeholder_sezioni: CAUSE | — |
| 66 | 143 | 374 | info | Coccidioidomicosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 67 | 144 | 376 | info | Coccidiosi | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 68 | 146 | 380 | info | Colibacillosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 69 | 201 | 490 | info | Colle diisocianiche | placeholder_sezioni: CAUSE | — |
| 70 | 291 | 672 | info | Colpo di calore e ipertermia (continua) | placeholder_sezioni: PRECAUZIONI, POSSIBILI_INTERAZIONI | — |
| 71 | 68 | 222 | info | Complessi atriali prematuri (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 72 | 694 | 1492 | info | Complessi ventricolari prematuri (continua) | testo_it_con_molta_lingua_en | — |
| 73 | 429 | 952 | info | Comportamento di marcatura, vagabondaggio e… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 74 | 191 | 470 | info | Comportamento distruttivo e di graffio: gat… | placeholder_sezioni: CAUSE | — |
| 75 | 192 | 472 | info | Comportamento distruttivo: cani (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 76 | 616 | 1330 | info | Condizioni dell'articolazione della spalla,… | testo_it_con_molta_lingua_en | — |
| 77 | 132 | 352 | info | Condrosarcoma, seni nasali e paranasali | placeholder_sezioni: CAUSE | — |
| 78 | 566 | 1230 | info | Contusioni polmonari | placeholder_sezioni: CAUSE | — |
| 79 | 163 | 414 | info | Coprofagia e Pica | testo_it_con_molta_lingua_en | — |
| 80 | 230 | 548 | info | Corpi estranei esofagei (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 81 | 170 | 428 | info | Criptorchidismo | placeholder_sezioni: CAUSE | — |
| 82 | 171 | 430 | info | Cristalluria | testo_it_con_molta_lingua_en | — |
| 83 | 236 | 560 | info | Debolezza/collasso indotto dall'esercizio f… | testo_it_con_molta_lingua_en | — |
| 84 | 47 | 178 | info | Deformità della crescita antibrachiale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 85 | 589 | 1276 | info | Degenerazione retinica (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 86 | 202 | 492 | info | Dente/Denti scoloriti (continua) | placeholder_sezioni: DIETA, FARMACI_SCELTA, CAUSE | — |
| 87 | 424 | 942 | info | Dermatite da Malassezia | placeholder_sezioni: CAUSE | — |
| 88 | 7 | 98 | info | Dermatite da leccamento acrale | placeholder_sezioni: CAUSE | — |
| 89 | 645 | 1388 | info | Dermatite necrolitica superficiale | placeholder_sezioni: CAUSE | — |
| 90 | 182 | 452 | info | Dermatofitosi | testo_it_con_molta_lingua_en | — |
| 91 | 181 | 450 | info | Dermatomiosite (continua) | placeholder_sezioni: DIETA | — |
| 92 | 184 | 456 | info | Dermatosi erosive o ulcerative | testo_it_con_molta_lingua_en | — |
| 93 | 189 | 466 | info | Dermatosi indotte dal sole | placeholder_sezioni: CAUSE | — |
| 94 | 472 | 1038 | info | Dermatosi nasali: canine | testo_it_con_molta_lingua_en | — |
| 95 | 187 | 462 | info | Dermatosi papulonodulari | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 96 | 186 | 460 | info | Dermatosi, Neoplastiche | testo_it_con_molta_lingua_en | — |
| 97 | 183 | 454 | info | Dermatosi, disturbi depigmentanti | testo_it_con_molta_lingua_en | — |
| 98 | 185 | 458 | info | Dermatosi, esfoliativa | testo_it_con_molta_lingua_en | — |
| 99 | 188 | 464 | info | Dermatosi, nodulari/granulomatose sterili | testo_it_con_molta_lingua_en | — |
| 100 | 194 | 476 | info | Diabete Mellito Con Stato Iperglicemico Ipe… | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI, ATTIVITA | — |
| 101 | 200 | 488 | info | Diarrea cronica—Cani (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 102 | 260 | 610 | info | Diarrea dell'intestino crasso sensibile all… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 103 | 198 | 484 | info | Diarrea, reattiva agli antibiotici | placeholder_sezioni: CAUSE | — |
| 104 | 506 | 1108 | info | Difetti palatali (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 105 | 208 | 504 | info | Disfagia | testo_it_con_molta_lingua_en | — |
| 106 | 630 | 1358 | info | Disrafismo spinale | placeholder_sezioni: CAUSE | — |
| 107 | 270 | 630 | info | Disturbi della motilità gastrica | placeholder_sezioni: GENETICA | — |
| 108 | 238 | 564 | info | Disturbi delle ciglia (trichiasi/distichias… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 109 | 460 | 1014 | info | Disturbi mieloproliferativi | placeholder_sezioni: CAUSE | — |
| 110 | 651 | 1400 | info | Disturbo dell'articolazione temporo-mandibo… | placeholder_sezioni: CAUSE | — |
| 111 | 212 | 512 | info | Disuria, Pollachiuria e Stranguria | testo_it_con_molta_lingua_en | — |
| 112 | 229 | 546 | info | Diverticoli esofagei | placeholder_sezioni: ALTRI_TEST_LABORATORIO, POSSIBILI_INTERAZIONI, CAUSE | — |
| 113 | 505 | 1104 | info | Dolore (acuto, cronico e postoperatorio) (c… | testo_it_con_molta_lingua_en | — |
| 114 | 295 | 680 | info | Emangiosarcoma, Milza e Fegato | placeholder_sezioni: GENETICA, DIETA, EDUCAZIONE_PROPRIETARIO, CAUSE, ATTIVITA | — |
| 115 | 293 | 676 | info | Emangiosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 116 | 294 | 678 | info | Emangiosarcoma, pelle | placeholder_sezioni: CAUSE | — |
| 117 | 296 | 682 | info | Ematemesi | placeholder_sezioni: GENETICA | — |
| 118 | 174 | 436 | info | Emopoiesi ciclica | placeholder_sezioni: CAUSE | — |
| 119 | 299 | 688 | info | Emotorace | placeholder_sezioni: CAUSE | — |
| 120 | 219 | 526 | info | Encefalite secondaria a migrazione parassit… | placeholder_sezioni: CAUSE | — |
| 121 | 560 | 1218 | info | Enteropatia con perdita di proteine | testo_it_con_molta_lingua_en | — |
| 122 | 282 | 654 | info | Enteropatia da glutine nei setter irlandesi | placeholder_sezioni: CAUSE | — |
| 123 | 376 | 844 | info | Enteropatia immunoproliferativa dei Basenji | placeholder_sezioni: CAUSE | — |
| 124 | 139 | 366 | info | Enterotossicosi da clostridi | titolo_it_poco_riflesso_nel_testo_it; testo_it_con_molta_lingua_en | — |
| 125 | 222 | 532 | info | Eosinofilia | placeholder_sezioni: CAUSE | — |
| 126 | 310 | 710 | info | Epatite canina infettiva (virale). | placeholder_sezioni: CAUSE | — |
| 127 | 309 | 708 | info | Epatite granulomatosa | placeholder_sezioni: CAUSE | — |
| 128 | 311 | 712 | info | Epatite, suppurativa e ascesso epatico | placeholder_sezioni: CAUSE | — |
| 129 | 225 | 538 | info | Epifora | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO; testo_it_con_molta… | — |
| 130 | 226 | 540 | info | Episclerite | placeholder_sezioni: CAUSE | — |
| 131 | 527 | 1150 | info | Ernia diaframmatica peritoneopericardica | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 132 | 319 | 728 | info | Ernia iatale | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 133 | 172 | 432 | info | Eruzioni cutanee da farmaci | placeholder_sezioni: CAUSE | — |
| 134 | 504 | 1102 | info | Fallimento ovulatorio | placeholder_sezioni: TRATTAMENTO, CAUSE | — |
| 135 | 580 | 1258 | info | Febbre Q | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 136 | 594 | 1286 | info | Febbre maculosa delle Montagne Rocciose | placeholder_sezioni: GENETICA | — |
| 137 | 603 | 1304 | info | Fenomeno Schiff-Sherrington | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 138 | 531 | 1158 | info | Feocromocitoma | testo_it_con_molta_lingua_en | — |
| 139 | 66 | 218 | info | Fibrillazione atriale e flutter atriale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 140 | 692 | 1488 | info | Fibrillazione ventricolare (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 141 | 262 | 614 | info | Fibrosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 142 | 289 | 668 | info | Filariosi cardiopolmonare: gatti | placeholder_sezioni: CAUSE | — |
| 143 | 55 | 194 | info | Fistola artero-venosa e malformazione arter… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 144 | 271 | 632 | info | Gastrite cronica | placeholder_sezioni: GENETICA | — |
| 145 | 274 | 638 | info | Gastroenterite eosinofila | placeholder_sezioni: FATTORI_RISCHIO | — |
| 146 | 352 | 796 | info | Gastropatia ipertrofica del piloro, cronica | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 147 | 277 | 644 | info | Giardiasi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNO… | — |
| 148 | 280 | 650 | info | Glucagonoma | placeholder_sezioni: CAUSE | — |
| 149 | 292 | 674 | info | Helicobacter spp. (continua) | testo_it_con_molta_lingua_en | — |
| 150 | 373 | 838 | info | Ileo | placeholder_sezioni: CAUSE | — |
| 151 | 624 | 1346 | info | Inalazione di fumo | placeholder_sezioni: CAUSE | — |
| 152 | 683 | 1468 | info | Inerzia uterina | placeholder_sezioni: CAUSE | — |
| 153 | 412 | 918 | info | Infestazione da trematodi epatici | placeholder_sezioni: CAUSE | — |
| 154 | 553 | 1204 | info | Infezione da poxvirus: gatti | placeholder_sezioni: CAUSE | — |
| 155 | 706 | 1516 | info | Infezione da virus del Nilo occidentale | placeholder_sezioni: CAUSE | — |
| 156 | 254 | 596 | info | Infezione da virus della leucemia felina (F… | placeholder_sezioni: GENETICA | — |
| 157 | 250 | 588 | info | Infezione da virus dell’immunodeficienza fe… | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE | — |
| 158 | 413 | 920 | info | Infezione del tratto urinario inferiore, ba… | placeholder_sezioni: RISULTATI_PATOLOGICI | — |
| 159 | 414 | 922 | info | Infezione del tratto urinario inferiore, fu… | placeholder_sezioni: CAUSE | — |
| 160 | 37 | 158 | info | Infezioni anaerobiche | placeholder_sezioni: CAUSE | — |
| 161 | 101 | 290 | info | Infezioni da coronavirus canino | placeholder_sezioni: CAUSE | — |
| 162 | 638 | 1374 | info | Infezioni da stafilococco | placeholder_sezioni: CAUSE | — |
| 163 | 455 | 1004 | info | Infezioni micobatteriche | placeholder_sezioni: CAUSE | — |
| 164 | 449 | 992 | info | Infezioni multiresistenti (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 165 | 258 | 606 | info | Infezioni respiratorie feline (superiori). | placeholder_sezioni: GENETICA | — |
| 166 | 64 | 214 | info | Instabilità atlantoassiale | placeholder_sezioni: CAUSE | — |
| 167 | 237 | 562 | info | Insufficienza pancreatica esocrina | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE; testo_it_con_molta_lingua_en | — |
| 168 | 383 | 858 | info | Insulinoma | testo_it_con_molta_lingua_en | — |
| 169 | 389 | 870 | info | Intussuscezione | placeholder_sezioni: GENETICA | — |
| 170 | 344 | 780 | info | Iperfosfatemia | placeholder_sezioni: GENETICA | — |
| 171 | 341 | 774 | info | Iperosmolarità | testo_it_con_molta_lingua_en | — |
| 172 | 343 | 778 | info | Iperparatiroidismo renale secondario | placeholder_sezioni: CAUSE | — |
| 173 | 426 | 946 | info | Iperplasia delle ghiandole mammarie: gatti | placeholder_sezioni: CAUSE | — |
| 174 | 306 | 702 | info | Iperplasia nodulare epatica e iperplasia di… | placeholder_sezioni: CAUSE | — |
| 175 | 82 | 250 | info | Iperplasia prostatica benigna | placeholder_sezioni: CAUSE | — |
| 176 | 265 | 620 | info | Ipersensibilità al morso delle pulci e cont… | placeholder_sezioni: ASSISTENZA_INFERMIERISTICA, DIETA | — |
| 177 | 345 | 782 | info | Ipersomatotropismo/Acromegalia nei gatti | placeholder_sezioni: CAUSE | — |
| 178 | 355 | 802 | info | Ipoadrenocorticismo (morbo di Addison) (con… | testo_it_con_molta_lingua_en | — |
| 179 | 358 | 808 | info | Ipocloremia | placeholder_sezioni: GENETICA, INCIDENZA/PREVALENZA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTI… | — |
| 180 | 362 | 816 | info | Iponatremia | testo_it_con_molta_lingua_en | — |
| 181 | 366 | 824 | info | Ipopione e riacutizzazione dei lipidi | placeholder_sezioni: CAUSE | — |
| 182 | 121 | 330 | info | Ipoplasia cerebellare | placeholder_sezioni: FARMACI_SCELTA, POSSIBILI_INTERAZIONI, CAUSE | — |
| 183 | 368 | 828 | info | Ipotermia (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 184 | 323 | 736 | info | Istoplasmosi (continua) | placeholder_sezioni: DIETA | — |
| 185 | 324 | 738 | info | La sindrome di Horner | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, CAUSE | — |
| 186 | 405 | 904 | info | Leiomioma, Stomaco, Intestino Tenue e Crasso | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 187 | 406 | 906 | info | Leishmaniosi | placeholder_sezioni: CAUSE | — |
| 188 | 407 | 908 | info | Leishmaniosi cutanea (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE; testo_it_con_molta_lingua_en | — |
| 189 | 408 | 910 | info | Leptospirosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 190 | 217 | 522 | info | Lesioni al cavo elettrico | placeholder_sezioni: CAUSE | — |
| 191 | 409 | 912 | info | Leucemia Linfocitica Cronica | placeholder_sezioni: CAUSE | — |
| 192 | 410 | 914 | info | Leucocitosi (continua) | placeholder_sezioni: FARMACI | — |
| 193 | 419 | 932 | info | Linfangectasia (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 194 | 423 | 940 | info | Linfoma cutaneo epiteliotropico | placeholder_sezioni: CAUSE | — |
| 195 | 421 | 936 | info | Linfoma: gatti | placeholder_sezioni: GENETICA | — |
| 196 | 416 | 926 | info | Lupus Eritematoso Cutaneo (Discoide) | placeholder_sezioni: CAUSE | — |
| 197 | 168 | 424 | info | Malattia Del Legamento Crociato, Craniale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 198 | 700 | 1504 | info | Malattia Vestibolare, Geriatria-Cani | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 199 | 600 | 1298 | info | Malattia da avvelenamento da salmone | placeholder_sezioni: CAUSE | — |
| 200 | 387 | 866 | info | Malattia del disco intervertebrale, toracol… | testo_it_con_molta_lingua_en | — |
| 201 | 388 | 868 | info | Malattia del disco intervertebrale, toracol… | testo_it_con_molta_lingua_en | — |
| 202 | 385 | 862 | info | Malattia del disco intervertebrale: gatti | placeholder_sezioni: CAUSE | — |
| 203 | 522 | 1140 | info | Malattia del pericardio | placeholder_sezioni: GENETICA | — |
| 204 | 124 | 336 | info | Malattia di Chagas (tripanosomiasi american… | placeholder_sezioni: CAUSE | — |
| 205 | 404 | 902 | info | Malattia di Legg-Calvé-Perthes | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 206 | 470 | 1034 | info | Malattia mixomatosa della valvola mitrale (… | testo_it_con_molta_lingua_en | — |
| 207 | 321 | 732 | info | Malattie istiocitiche: cani e gatti | placeholder_sezioni: CAUSE | — |
| 208 | 205 | 498 | info | Malformazione della placca duttale (fibrosi… | placeholder_sezioni: CAUSE | — |
| 209 | 425 | 944 | info | Malocclusioni scheletriche e dentali | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 210 | 432 | 958 | info | Mastite | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 211 | 436 | 966 | info | Megaesofago (continua) | testo_it_con_molta_lingua_en | — |
| 212 | 639 | 1376 | info | Meningite-arterite sensibile agli steroidi:… | placeholder_sezioni: CAUSE | — |
| 213 | 441 | 976 | info | Meningite/meningoencefalite/meningomielite … | testo_it_con_molta_lingua_en | — |
| 214 | 442 | 978 | info | Meningoencefalomielite eosinofila | placeholder_sezioni: CAUSE | — |
| 215 | 446 | 986 | info | Metaemoglobinemia | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 216 | 447 | 988 | info | Metrite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 217 | 177 | 442 | info | Micosi cutanee profonde | placeholder_sezioni: GENETICA | — |
| 218 | 457 | 1008 | info | Micotossicosi: aflatossina | placeholder_sezioni: CAUSE | — |
| 219 | 261 | 612 | info | Mielopatia embolica fibrocartilaginea | placeholder_sezioni: GENETICA | — |
| 220 | 459 | 1012 | info | Mielopatia—Paresi/Paralisi—Gatti | testo_it_con_molta_lingua_en | — |
| 221 | 462 | 1018 | info | Miocardite (continua) | testo_it_con_molta_lingua_en | — |
| 222 | 466 | 1026 | info | Miopatia non infiammatoria: miotonia eredit… | placeholder_sezioni: CAUSE | — |
| 223 | 467 | 1028 | info | Miopatia, non infiammatoria-metabolica | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 224 | 463 | 1020 | info | Miopatia: distrofia muscolare ereditaria le… | placeholder_sezioni: CAUSE | — |
| 225 | 469 | 1032 | info | Mixedema e coma mixedema | placeholder_sezioni: CAUSE | — |
| 226 | 268 | 626 | info | Mucocele della cistifellea | placeholder_sezioni: CAUSE | — |
| 227 | 599 | 1296 | info | Mucocele salivare | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 228 | 448 | 990 | info | Mucopolisaccaridosi | placeholder_sezioni: CAUSE | — |
| 229 | 471 | 1036 | info | Narcolessia e Cataplessia | placeholder_sezioni: CAUSE | — |
| 230 | 481 | 1056 | info | Nefrotossicità indotta da farmaci | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI; testo_it_con_molta_lin… | — |
| 231 | 598 | 1294 | info | Nematodi (Ascariasis) | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 232 | 669 | 1440 | info | Neurite del trigemino, idiopatica | placeholder_sezioni: CAUSE | — |
| 233 | 486 | 1066 | info | Nistagmo | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 234 | 484 | 1062 | info | Nocardiosi/actinomicosi—cutanea | placeholder_sezioni: CAUSE | — |
| 235 | 487 | 1068 | info | Obesità | placeholder_sezioni: ALTRI_TEST_LABORATORIO, RISULTATI_PATOLOGICI | — |
| 236 | 489 | 1072 | info | Odontoma | placeholder_sezioni: CAUSE | — |
| 237 | 491 | 1076 | info | Oftalmia neonatale | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 238 | 165 | 418 | info | Opacità corneali: degenerazioni e infiltrati | placeholder_sezioni: CAUSE | — |
| 239 | 246 | 580 | info | Osteite alveolare felina | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 240 | 497 | 1088 | info | Osteocondrodisplasia | placeholder_sezioni: CAUSE | — |
| 241 | 498 | 1090 | info | Osteocondrosi (continua) | placeholder_sezioni: ASSISTENZA_SANITARIA | — |
| 242 | 85 | 256 | info | Ostruzione del dotto biliare (extraepatico) | placeholder_sezioni: CAUSE | — |
| 243 | 255 | 598 | info | Panleucopenia felina | placeholder_sezioni: GENETICA | — |
| 244 | 510 | 1116 | info | Panosteite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CONSID… | — |
| 245 | 513 | 1122 | info | Paralisi | testo_it_con_molta_lingua_en | — |
| 246 | 516 | 1128 | info | Paraproteinemia | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 247 | 675 | 1452 | info | Parassiti delle vie urinarie | placeholder_sezioni: CAUSE | — |
| 248 | 239 | 566 | info | Paresi e paralisi dei nervi facciali (conti… | placeholder_sezioni: PRECAUZIONI | — |
| 249 | 244 | 576 | info | Paure, fobie e ansie: gatti | placeholder_sezioni: CAUSE | — |
| 250 | 399 | 892 | info | Perforazione laringea e tracheale | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 251 | 519 | 1134 | info | Petto escavato | placeholder_sezioni: CAUSE | — |
| 252 | 573 | 1244 | info | Piodermite | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 253 | 574 | 1246 | info | Piodermite: resistente alla meticillina | placeholder_sezioni: CAUSE | — |
| 254 | 575 | 1248 | info | Piometra (continua) | testo_it_con_molta_lingua_en | — |
| 255 | 579 | 1256 | info | Piuria | testo_it_con_molta_lingua_en | — |
| 256 | 588 | 1274 | info | Placenta trattenuta | placeholder_sezioni: CAUSE | — |
| 257 | 535 | 1166 | info | Pneumocistosi | placeholder_sezioni: CAUSE | — |
| 258 | 541 | 1178 | info | Pododermite | titolo_it_poco_riflesso_nel_testo_it | — |
| 259 | 546 | 1188 | info | Policitemia Vera | placeholder_sezioni: CAUSE | — |
| 260 | 543 | 1182 | info | Polioencefalomielite – Gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 261 | 583 | 1264 | info | Polipi rettoanali | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 262 | 537 | 1170 | info | Polmonite eosinofila | placeholder_sezioni: GENETICA | — |
| 263 | 287 | 664 | info | Pressatura della testa (continua) | placeholder_sezioni: CONTROINDICAZIONI, ATTIVITA | — |
| 264 | 433 | 960 | info | Problemi di comportamento materno (continua) | testo_it_con_molta_lingua_en | — |
| 265 | 582 | 1262 | info | Prolasso rettale e anale | placeholder_sezioni: CAUSE | — |
| 266 | 556 | 1210 | info | Proptosi | placeholder_sezioni: CAUSE | — |
| 267 | 654 | 1406 | info | Protrusione della terza palpebra (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 268 | 563 | 1224 | info | Prurito | testo_it_con_molta_lingua_en | — |
| 269 | 565 | 1228 | info | Ptialismo | placeholder_sezioni: GENETICA | — |
| 270 | 581 | 1260 | info | Rabbia | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 271 | 266 | 622 | info | Reazioni alimentari, dermatologiche | placeholder_sezioni: GENETICA, ESAMI_EMATOCHIMICI_URINE; testo_it_con_molta_lingua_en | — |
| 272 | 90 | 268 | info | Reazioni trasfusionali di sangue | placeholder_sezioni: CAUSE | — |
| 273 | 275 | 640 | info | Reflusso gastroesofageo | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 274 | 586 | 1270 | info | Renomegalia | placeholder_sezioni: CAUSE | — |
| 275 | 477 | 1048 | info | Rianimazione neonatale e assistenza neonata… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 276 | 585 | 1268 | info | Rigurgito (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 277 | 372 | 836 | info | Ritmo idioventricolare | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 278 | 451 | 996 | info | Rottura muscolare (strappo muscolare) | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 279 | 607 | 1312 | info | Seminoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 280 | 166 | 420 | info | Sequestro corneale: gatti | placeholder_sezioni: CAUSE | — |
| 281 | 614 | 1326 | info | Shock, ipovolemico (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 282 | 353 | 798 | info | Sindrome da iperviscosità | placeholder_sezioni: CAUSE | — |
| 283 | 612 | 1322 | info | Sindrome di Shaker/Tremore, sensibile ai co… | placeholder_sezioni: CAUSE | — |
| 284 | 313 | 716 | info | Sindrome epatocutanea | placeholder_sezioni: CAUSE | — |
| 285 | 335 | 760 | info | Sindrome ipereosinofila (HES) | placeholder_sezioni: CAUSE | — |
| 286 | 685 | 1472 | info | Sindrome uveodermatologica (VKH) | placeholder_sezioni: CAUSE | — |
| 287 | 458 | 1010 | info | Sindromi mielodisplastiche | placeholder_sezioni: CAUSE | — |
| 288 | 648 | 1394 | info | Siringomielia e malformazione tipo Chiari | testo_it_con_molta_lingua_en | — |
| 289 | 571 | 1240 | info | Socializzazione e corsi per cuccioli (conti… | testo_it_con_molta_lingua_en | — |
| 290 | 450 | 994 | info | Soffi, cuore | placeholder_sezioni: FARMACI_SCELTA, CONTROINDICAZIONI | — |
| 291 | 628 | 1354 | info | Spermatocele/granuloma spermatico | placeholder_sezioni: CAUSE | — |
| 292 | 123 | 334 | info | Spondilomielopatia cervicale (sindrome di W… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 293 | 633 | 1364 | info | Sporotricosi | placeholder_sezioni: CAUSE | — |
| 294 | 626 | 1350 | info | Starnuti, starnuti inversi, conati di vomito | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 295 | 52 | 188 | info | Stenosi aortica | testo_it_con_molta_lingua_en | — |
| 296 | 415 | 924 | info | Stenosi lombosacrale e sindrome della cauda… | placeholder_sezioni: CONTROINDICAZIONI | — |
| 297 | 474 | 1042 | info | Stenosi rinofaringea | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 298 | 644 | 1386 | info | Subinvoluzione dei siti placentari | placeholder_sezioni: CAUSE | — |
| 299 | 621 | 1340 | info | Tachicardia sinusale | placeholder_sezioni: GENETICA | — |
| 300 | 317 | 724 | info | Terapie epatosupportive | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSI, FOLLOW_UP | — |
| 301 | 652 | 1402 | info | Tetano | placeholder_sezioni: CAUSE | — |
| 302 | 653 | 1404 | info | Tetralogia di Fallot | placeholder_sezioni: CAUSE | — |
| 303 | 631 | 1360 | info | Torsione splenica | placeholder_sezioni: CAUSE | — |
| 304 | 453 | 1000 | info | Tossici dei funghi (continua) | testo_it_con_molta_lingua_en | — |
| 305 | 51 | 186 | info | Tossicosi antidepressiva – Triciclici | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CONSIDERAZIONI_CHIRURGICHE, ATTIVITA | — |
| 306 | 61 | 208 | info | Tossicosi da aspirina | placeholder_sezioni: CAUSE | — |
| 307 | 83 | 252 | info | Tossicosi da benzodiazepine e altri aiuti p… | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE, PRECAUZIONI | — |
| 308 | 99 | 286 | info | Tossicosi da calcipotriene/calcipotriolo | placeholder_sezioni: CAUSE | — |
| 309 | 374 | 840 | info | Tossicosi da droghe illecite/di club | placeholder_sezioni: CAUSE | — |
| 310 | 485 | 1064 | info | Tossicosi da farmaci antinfiammatori non st… | placeholder_sezioni: ATTIVITA | — |
| 311 | 530 | 1156 | info | Tossicosi da idrocarburi del petrolio | testo_it_con_molta_lingua_en | — |
| 312 | 84 | 254 | info | Tossicosi da inalatori beta-2 agonisti | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 313 | 391 | 874 | info | Tossicosi da ivermectina e altri lattoni ma… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 314 | 478 | 1050 | info | Tossicosi da neonicotinoidi | placeholder_sezioni: CAUSE | — |
| 315 | 233 | 554 | info | Tossicosi da oli essenziali | placeholder_sezioni: CAUSE | — |
| 316 | 4 | 92 | info | Tossicosi da paracetamolo (APAP). | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE, CONSIDERAZIONI_CHIRURG… | — |
| 317 | 401 | 896 | info | Tossicosi da piombo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, ATTIVITA | — |
| 318 | 577 | 1252 | info | Tossicosi da piretrina e piretroide | placeholder_sezioni: CAUSE | — |
| 319 | 564 | 1226 | info | Tossicosi da pseudoefedrina/fenilefrina | placeholder_sezioni: CAUSE | — |
| 320 | 629 | 1356 | info | Tossicosi da veleno di ragno: vedova nera | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 321 | 662 | 1422 | info | Tossicosi da veleno di rospo | placeholder_sezioni: CAUSE | — |
| 322 | 625 | 1348 | info | Tossicosi da veleno di serpente: vipere | placeholder_sezioni: CAUSE | — |
| 323 | 707 | 1518 | info | Tossicosi da xilitolo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 324 | 411 | 916 | info | Tossicosi del giglio | placeholder_sezioni: CAUSE | — |
| 325 | 596 | 1290 | info | Tossicosi rodenticida: brometalina | placeholder_sezioni: CAUSE | — |
| 326 | 664 | 1428 | info | Toxoplasmosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 327 | 555 | 1208 | info | Travaglio prematuro | placeholder_sezioni: CAUSE | — |
| 328 | 54 | 192 | info | Tromboembolia aortica (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 329 | 568 | 1234 | info | Tromboembolia polmonare (continua) | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI, ATTIVITA | — |
| 330 | 667 | 1434 | info | Tumore venereo trasmissibile | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 331 | 94 | 276 | info | Tumori al cervello | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 332 | 285 | 660 | info | Tumori del follicolo pilifero | placeholder_sezioni: CAUSE | — |
| 333 | 461 | 1016 | info | Tumori del miocardio | placeholder_sezioni: CAUSE | — |
| 334 | 494 | 1082 | info | Tumori della cavità orale, tumori maligni i… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 335 | 482 | 1058 | info | Tumori della guaina nervosa | placeholder_sezioni: CAUSE | — |
| 336 | 427 | 948 | info | Tumori delle ghiandole mammarie – Gatti (co… | testo_it_con_molta_lingua_en | — |
| 337 | 488 | 1070 | info | Tumori odontogeni | placeholder_sezioni: CAUSE | — |
| 338 | 688 | 1478 | info | Tumori vaginali | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 339 | 678 | 1458 | info | Urolitiasi, Cistina | placeholder_sezioni: CAUSE | — |
| 340 | 682 | 1466 | info | Urolitiasi, Urate (continua) | titolo_it_poco_riflesso_nel_testo_it | — |
| 341 | 679 | 1460 | info | Urolitiasi, pseudo (sangue essiccato, mater… | placeholder_sezioni: CAUSE | — |
| 342 | 690 | 1482 | info | Vasculite cutanea | placeholder_sezioni: CAUSE | — |
| 343 | 534 | 1164 | info | Versamento pleurico | testo_it_con_molta_lingua_en | — |
| 344 | 520 | 1136 | info | Vescica pelvica | placeholder_sezioni: CAUSE | — |
| 345 | 235 | 558 | info | Vocalizzazione eccessiva e risvegli notturn… | placeholder_sezioni: GENETICA, RISULTATI_PATOLOGICI; testo_it_con_molta_lingua_en | — |
| 346 | 661 | 1420 | info | Zecche e controllo delle zecche | placeholder_sezioni: DIAGNOSI_DIFFERENZIALE; testo_it_con_molta_lingua_en | — |
| 347 | 615 | 1328 | info | on-line Shock, settico (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
