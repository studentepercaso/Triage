# Audit coerenza DB (titolo ↔ contenuto)

- Data: 2026-02-05T18:10:56Z
- Input: `veterinary_database_tradotto_aggiornato_pulito_rimappato.json`
- Totale voci: **708**

## Sintesi

- Mismatch strong: **2**
- Mismatch medium: **0**
- Placeholder sezioni (&/N-D/N-A): **293**
- Testo IT 'english-heavy' (euristica): **69**

## Lista issue (ordinata per gravità/metriche)

| # | idx | Pag. | Livello | Voce | Motivi | Suggerimento (top) |
|---:|---:|---:|---|---|---|---|
| 1 | 314 | 718 | strong | 1| DDC | mismatch_titolo_testo_en (0 token trovati) | idx 567 pag 1232: accompagnato da atelettasia, congestione … |
| 2 | 65 | 216 | strong | Instabilità atlantoassiale (continua) | mismatch_titolo_testo_en (key anchor mancante: atlantoaxial); mismatch_titolo_testo_en (0… | idx 236 pag 560: Debolezza/collasso indotto dall'esercizio … |
| 3 | 6 | 96 | info | Acne: gatti | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 4 | 622 | 1342 | info | Sindrome simile a Sjögren | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 5 | 431 | 956 | info | Tumori mastocitari | placeholder_sezioni: DIETA | — |
| 6 | 354 | 800 | info | (ad esempio, malattia renale cronica, ipert… | testo_it_con_molta_lingua_en | — |
| 7 | 2 | 88 | info | Aborto, interruzione della gravidanza | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTICHE, RISULTATI_PATOLOG… | — |
| 8 | 213 | 514 | info | Acari dell'orecchio | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 9 | 550 | 1198 | info | Acquisita la Manovra Portosistemica (contin… | testo_it_con_molta_lingua_en | — |
| 10 | 604 | 1306 | info | Adenite sebacea, granulomatosa | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 11 | 18 | 120 | info | Adenocarcinoma della pelle (ghiandole sudor… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE; testo_it_con_molta_lingua_en | — |
| 12 | 17 | 118 | info | Adenocarcinoma renale | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 13 | 16 | 116 | info | Adenocarcinoma, Pancreas | placeholder_sezioni: CAUSE | — |
| 14 | 312 | 714 | info | Adenoma epatocellulare | placeholder_sezioni: CAUSE | — |
| 15 | 22 | 128 | info | Aggressione verso i bambini: cani | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 16 | 21 | 126 | info | Aggressione verso persone sconosciute e can… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 17 | 20 | 124 | info | Aggressione: tra cani in casa | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 18 | 95 | 278 | info | Allevamento, tempistica | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 19 | 256 | 600 | info | Alopecia paraneoplastica felina | placeholder_sezioni: CAUSE | — |
| 20 | 33 | 150 | info | Alopecia—Cani (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 21 | 39 | 162 | info | Anemia da malattia renale cronica | placeholder_sezioni: CAUSE | — |
| 22 | 41 | 166 | info | Anemia immunomediata | placeholder_sezioni: CAUSE | — |
| 23 | 40 | 164 | info | Anemia, aplastica | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI, CAUSE | — |
| 24 | 42 | 168 | info | Anemia, carenza di ferro | placeholder_sezioni: CAUSE | — |
| 25 | 35 | 154 | info | Anfetamine e tossicosi da farmaci ADD/ADHD | placeholder_sezioni: INCIDENZA/PREVALENZA, DIAGNOSTICA_IMMAGINI | — |
| 26 | 45 | 174 | info | Anisocoria | placeholder_sezioni: FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 27 | 152 | 392 | info | Anomalie oculari congenite | testo_it_con_molta_lingua_en | — |
| 28 | 46 | 176 | info | Anoressia | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 29 | 107 | 302 | info | Ansia da viaggio in macchina: cani e gatti | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 30 | 533 | 1162 | info | Appestare | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 31 | 619 | 1336 | info | Aritmia sinusale | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 32 | 691 | 1486 | info | Aritmie ventricolari e morte improvvisa nei… | placeholder_sezioni: CAUSE | — |
| 33 | 618 | 1334 | info | Arresto sinusale e blocco senoatriale | testo_it_con_molta_lingua_en | — |
| 34 | 57 | 200 | info | Artrite, settico | placeholder_sezioni: GENETICA, DIETA | — |
| 35 | 3 | 90 | info | Ascesso | placeholder_sezioni: GENETICA | — |
| 36 | 58 | 202 | info | Ascite | placeholder_sezioni: FATTORI_RISCHIO | — |
| 37 | 60 | 206 | info | Aspergillosi nasale | placeholder_sezioni: DIETA | — |
| 38 | 59 | 204 | info | Aspergillosi, invasiva disseminata | placeholder_sezioni: CAUSE | — |
| 39 | 390 | 872 | info | Atrofia dell'iride | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 40 | 80 | 246 | info | Bartonellosi | placeholder_sezioni: CAUSE | — |
| 41 | 87 | 262 | info | Blastomicosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIETA | — |
| 42 | 71 | 228 | info | Blocco atrioventricolare completo (terzo gr… | placeholder_sezioni: CAUSE | — |
| 43 | 72 | 230 | info | Blocco atrioventricolare di primo grado | placeholder_sezioni: GENETICA | — |
| 44 | 73 | 232 | info | Blocco atrioventricolare di secondo grado –… | placeholder_sezioni: GENETICA, DIAGNOSTICA_IMMAGINI | — |
| 45 | 593 | 1284 | info | Blocco di branca destra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZ… | — |
| 46 | 403 | 900 | info | Blocco di branca sinistra | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABO… | — |
| 47 | 402 | 898 | info | Blocco fascicolare anteriore sinistro | placeholder_sezioni: GENETICA, FATTORI_RISCHIO, ALTRI_TEST_LABORATORIO, CONSIDERAZIONI_CH… | — |
| 48 | 96 | 280 | info | Bronchiectasie | placeholder_sezioni: CAUSE | — |
| 49 | 100 | 288 | info | Campilobatteriosi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 50 | 666 | 1432 | info | Carcinoma a cellule di transizione | placeholder_sezioni: GENETICA | — |
| 51 | 636 | 1370 | info | Carcinoma a cellule squamose del piano nasa… | placeholder_sezioni: CAUSE | — |
| 52 | 637 | 1372 | info | Carcinoma a cellule squamose, lingua | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 53 | 634 | 1366 | info | Carcinoma a cellule squamose, orecchio | placeholder_sezioni: CAUSE | — |
| 54 | 635 | 1368 | info | Carcinoma a cellule squamose, polmone | placeholder_sezioni: CAUSE | — |
| 55 | 115 | 318 | info | Cardiomiopatia ipertrofica – Gatti (continu… | testo_it_con_molta_lingua_en | — |
| 56 | 116 | 320 | info | Cardiomiopatia ipertrofica: cani | placeholder_sezioni: CAUSE | — |
| 57 | 110 | 308 | info | Cardiomiopatia, ventricolo destro aritmogen… | placeholder_sezioni: CAUSE | — |
| 58 | 140 | 368 | info | Carenza del fattore della coagulazione | testo_it_con_molta_lingua_en | — |
| 59 | 142 | 372 | info | Carenza di cobalamina | placeholder_sezioni: CAUSE | — |
| 60 | 532 | 1160 | info | Carenza di fosfofruttochinasi | placeholder_sezioni: CAUSE | — |
| 61 | 179 | 446 | info | Carie dentale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 62 | 125 | 338 | info | Chemodectoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 63 | 395 | 882 | info | Cheratocongiuntivite secca | placeholder_sezioni: CAUSE | — |
| 64 | 180 | 448 | info | Cisti dentigera | placeholder_sezioni: CAUSE | — |
| 65 | 175 | 438 | info | Citauxzoonosi | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 66 | 126 | 340 | info | Clamidiosi: gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 67 | 141 | 370 | info | Coagulopatia della malattia epatica | placeholder_sezioni: CAUSE | — |
| 68 | 143 | 374 | info | Coccidioidomicosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 69 | 144 | 376 | info | Coccidiosi | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 70 | 146 | 380 | info | Colibacillosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 71 | 201 | 490 | info | Colle diisocianiche | placeholder_sezioni: CAUSE | — |
| 72 | 291 | 672 | info | Colpo di calore e ipertermia (continua) | placeholder_sezioni: PRECAUZIONI, POSSIBILI_INTERAZIONI | — |
| 73 | 68 | 222 | info | Complessi atriali prematuri (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 74 | 694 | 1492 | info | Complessi ventricolari prematuri (continua) | testo_it_con_molta_lingua_en | — |
| 75 | 429 | 952 | info | Comportamento di marcatura, vagabondaggio e… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 76 | 191 | 470 | info | Comportamento distruttivo e di graffio: gat… | placeholder_sezioni: CAUSE | — |
| 77 | 192 | 472 | info | Comportamento distruttivo: cani (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 78 | 616 | 1330 | info | Condizioni dell'articolazione della spalla,… | testo_it_con_molta_lingua_en | — |
| 79 | 132 | 352 | info | Condrosarcoma, seni nasali e paranasali | placeholder_sezioni: CAUSE | — |
| 80 | 566 | 1230 | info | Contusioni polmonari | placeholder_sezioni: CAUSE | — |
| 81 | 163 | 414 | info | Coprofagia e Pica | testo_it_con_molta_lingua_en | — |
| 82 | 230 | 548 | info | Corpi estranei esofagei (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 83 | 170 | 428 | info | Criptorchidismo | placeholder_sezioni: CAUSE | — |
| 84 | 171 | 430 | info | Cristalluria | testo_it_con_molta_lingua_en | — |
| 85 | 236 | 560 | info | Debolezza/collasso indotto dall'esercizio f… | testo_it_con_molta_lingua_en | — |
| 86 | 47 | 178 | info | Deformità della crescita antibrachiale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 87 | 589 | 1276 | info | Degenerazione retinica (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 88 | 202 | 492 | info | Dente/Denti scoloriti (continua) | placeholder_sezioni: DIETA, FARMACI_SCELTA, CAUSE | — |
| 89 | 424 | 942 | info | Dermatite da Malassezia | placeholder_sezioni: CAUSE | — |
| 90 | 7 | 98 | info | Dermatite da leccamento acrale | placeholder_sezioni: CAUSE | — |
| 91 | 645 | 1388 | info | Dermatite necrolitica superficiale | placeholder_sezioni: CAUSE | — |
| 92 | 182 | 452 | info | Dermatofitosi | testo_it_con_molta_lingua_en | — |
| 93 | 181 | 450 | info | Dermatomiosite (continua) | placeholder_sezioni: DIETA | — |
| 94 | 184 | 456 | info | Dermatosi erosive o ulcerative | testo_it_con_molta_lingua_en | — |
| 95 | 189 | 466 | info | Dermatosi indotte dal sole | placeholder_sezioni: CAUSE | — |
| 96 | 472 | 1038 | info | Dermatosi nasali: canine | testo_it_con_molta_lingua_en | — |
| 97 | 187 | 462 | info | Dermatosi papulonodulari | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 98 | 186 | 460 | info | Dermatosi, Neoplastiche | testo_it_con_molta_lingua_en | — |
| 99 | 183 | 454 | info | Dermatosi, disturbi depigmentanti | testo_it_con_molta_lingua_en | — |
| 100 | 185 | 458 | info | Dermatosi, esfoliativa | testo_it_con_molta_lingua_en | — |
| 101 | 188 | 464 | info | Dermatosi, nodulari/granulomatose sterili | testo_it_con_molta_lingua_en | — |
| 102 | 194 | 476 | info | Diabete Mellito Con Stato Iperglicemico Ipe… | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI, ATTIVITA | — |
| 103 | 200 | 488 | info | Diarrea cronica—Cani (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 104 | 260 | 610 | info | Diarrea dell'intestino crasso sensibile all… | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 105 | 198 | 484 | info | Diarrea, reattiva agli antibiotici | placeholder_sezioni: CAUSE | — |
| 106 | 506 | 1108 | info | Difetti palatali (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 107 | 208 | 504 | info | Disfagia | testo_it_con_molta_lingua_en | — |
| 108 | 630 | 1358 | info | Disrafismo spinale | placeholder_sezioni: CAUSE | — |
| 109 | 270 | 630 | info | Disturbi della motilità gastrica | placeholder_sezioni: GENETICA | — |
| 110 | 238 | 564 | info | Disturbi delle ciglia (trichiasi/distichias… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGI… | — |
| 111 | 460 | 1014 | info | Disturbi mieloproliferativi | placeholder_sezioni: CAUSE | — |
| 112 | 651 | 1400 | info | Disturbo dell'articolazione temporo-mandibo… | placeholder_sezioni: CAUSE | — |
| 113 | 212 | 512 | info | Disuria, Pollachiuria e Stranguria | testo_it_con_molta_lingua_en | — |
| 114 | 229 | 546 | info | Diverticoli esofagei | placeholder_sezioni: ALTRI_TEST_LABORATORIO, POSSIBILI_INTERAZIONI, CAUSE | — |
| 115 | 505 | 1104 | info | Dolore (acuto, cronico e postoperatorio) (c… | testo_it_con_molta_lingua_en | — |
| 116 | 295 | 680 | info | Emangiosarcoma, Milza e Fegato | placeholder_sezioni: GENETICA, DIETA, EDUCAZIONE_PROPRIETARIO, CAUSE, ATTIVITA | — |
| 117 | 293 | 676 | info | Emangiosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 118 | 294 | 678 | info | Emangiosarcoma, pelle | placeholder_sezioni: CAUSE | — |
| 119 | 296 | 682 | info | Ematemesi | placeholder_sezioni: GENETICA | — |
| 120 | 174 | 436 | info | Emopoiesi ciclica | placeholder_sezioni: CAUSE | — |
| 121 | 299 | 688 | info | Emotorace | placeholder_sezioni: CAUSE | — |
| 122 | 219 | 526 | info | Encefalite secondaria a migrazione parassit… | placeholder_sezioni: CAUSE | — |
| 123 | 560 | 1218 | info | Enteropatia con perdita di proteine | testo_it_con_molta_lingua_en | — |
| 124 | 282 | 654 | info | Enteropatia da glutine nei setter irlandesi | placeholder_sezioni: CAUSE | — |
| 125 | 376 | 844 | info | Enteropatia immunoproliferativa dei Basenji | placeholder_sezioni: CAUSE | — |
| 126 | 139 | 366 | info | Enterotossicosi da clostridi | titolo_it_poco_riflesso_nel_testo_it; testo_it_con_molta_lingua_en | — |
| 127 | 222 | 532 | info | Eosinofilia | placeholder_sezioni: CAUSE | — |
| 128 | 310 | 710 | info | Epatite canina infettiva (virale). | placeholder_sezioni: CAUSE | — |
| 129 | 309 | 708 | info | Epatite granulomatosa | placeholder_sezioni: CAUSE | — |
| 130 | 311 | 712 | info | Epatite, suppurativa e ascesso epatico | placeholder_sezioni: CAUSE | — |
| 131 | 225 | 538 | info | Epifora | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO; testo_it_con_molta… | — |
| 132 | 226 | 540 | info | Episclerite | placeholder_sezioni: CAUSE | — |
| 133 | 527 | 1150 | info | Ernia diaframmatica peritoneopericardica | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 134 | 319 | 728 | info | Ernia iatale | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 135 | 172 | 432 | info | Eruzioni cutanee da farmaci | placeholder_sezioni: CAUSE | — |
| 136 | 504 | 1102 | info | Fallimento ovulatorio | placeholder_sezioni: TRATTAMENTO, CAUSE | — |
| 137 | 580 | 1258 | info | Febbre Q | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 138 | 594 | 1286 | info | Febbre maculosa delle Montagne Rocciose | placeholder_sezioni: GENETICA | — |
| 139 | 603 | 1304 | info | Fenomeno Schiff-Sherrington | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 140 | 531 | 1158 | info | Feocromocitoma | testo_it_con_molta_lingua_en | — |
| 141 | 66 | 218 | info | Fibrillazione atriale e flutter atriale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO | — |
| 142 | 692 | 1488 | info | Fibrillazione ventricolare (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 143 | 262 | 614 | info | Fibrosarcoma, osso | placeholder_sezioni: CAUSE | — |
| 144 | 289 | 668 | info | Filariosi cardiopolmonare: gatti | placeholder_sezioni: CAUSE | — |
| 145 | 55 | 194 | info | Fistola artero-venosa e malformazione arter… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 146 | 271 | 632 | info | Gastrite cronica | placeholder_sezioni: GENETICA | — |
| 147 | 274 | 638 | info | Gastroenterite eosinofila | placeholder_sezioni: FATTORI_RISCHIO | — |
| 148 | 352 | 796 | info | Gastropatia ipertrofica del piloro, cronica | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 149 | 277 | 644 | info | Giardiasi | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNO… | — |
| 150 | 280 | 650 | info | Glucagonoma | placeholder_sezioni: CAUSE | — |
| 151 | 292 | 674 | info | Helicobacter spp. (continua) | testo_it_con_molta_lingua_en | — |
| 152 | 373 | 838 | info | Ileo | placeholder_sezioni: CAUSE | — |
| 153 | 624 | 1346 | info | Inalazione di fumo | placeholder_sezioni: CAUSE | — |
| 154 | 683 | 1468 | info | Inerzia uterina | placeholder_sezioni: CAUSE | — |
| 155 | 412 | 918 | info | Infestazione da trematodi epatici | placeholder_sezioni: CAUSE | — |
| 156 | 553 | 1204 | info | Infezione da poxvirus: gatti | placeholder_sezioni: CAUSE | — |
| 157 | 706 | 1516 | info | Infezione da virus del Nilo occidentale | placeholder_sezioni: CAUSE | — |
| 158 | 254 | 596 | info | Infezione da virus della leucemia felina (F… | placeholder_sezioni: GENETICA | — |
| 159 | 250 | 588 | info | Infezione da virus dell’immunodeficienza fe… | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE | — |
| 160 | 413 | 920 | info | Infezione del tratto urinario inferiore, ba… | placeholder_sezioni: RISULTATI_PATOLOGICI | — |
| 161 | 414 | 922 | info | Infezione del tratto urinario inferiore, fu… | placeholder_sezioni: CAUSE | — |
| 162 | 37 | 158 | info | Infezioni anaerobiche | placeholder_sezioni: CAUSE | — |
| 163 | 101 | 290 | info | Infezioni da coronavirus canino | placeholder_sezioni: CAUSE | — |
| 164 | 638 | 1374 | info | Infezioni da stafilococco | placeholder_sezioni: CAUSE | — |
| 165 | 455 | 1004 | info | Infezioni micobatteriche | placeholder_sezioni: CAUSE | — |
| 166 | 449 | 992 | info | Infezioni multiresistenti (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 167 | 258 | 606 | info | Infezioni respiratorie feline (superiori). | placeholder_sezioni: GENETICA | — |
| 168 | 64 | 214 | info | Instabilità atlantoassiale | placeholder_sezioni: CAUSE | — |
| 169 | 237 | 562 | info | Insufficienza pancreatica esocrina | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE; testo_it_con_molta_lingua_en | — |
| 170 | 383 | 858 | info | Insulinoma | testo_it_con_molta_lingua_en | — |
| 171 | 389 | 870 | info | Intussuscezione | placeholder_sezioni: GENETICA | — |
| 172 | 344 | 780 | info | Iperfosfatemia | placeholder_sezioni: GENETICA | — |
| 173 | 341 | 774 | info | Iperosmolarità | testo_it_con_molta_lingua_en | — |
| 174 | 343 | 778 | info | Iperparatiroidismo renale secondario | placeholder_sezioni: CAUSE | — |
| 175 | 426 | 946 | info | Iperplasia delle ghiandole mammarie: gatti | placeholder_sezioni: CAUSE | — |
| 176 | 306 | 702 | info | Iperplasia nodulare epatica e iperplasia di… | placeholder_sezioni: CAUSE | — |
| 177 | 82 | 250 | info | Iperplasia prostatica benigna | placeholder_sezioni: CAUSE | — |
| 178 | 265 | 620 | info | Ipersensibilità al morso delle pulci e cont… | placeholder_sezioni: ASSISTENZA_INFERMIERISTICA, DIETA | — |
| 179 | 345 | 782 | info | Ipersomatotropismo/Acromegalia nei gatti | placeholder_sezioni: CAUSE | — |
| 180 | 355 | 802 | info | Ipoadrenocorticismo (morbo di Addison) (con… | testo_it_con_molta_lingua_en | — |
| 181 | 358 | 808 | info | Ipocloremia | placeholder_sezioni: GENETICA, INCIDENZA/PREVALENZA, FATTORI_RISCHIO, PROCEDURE_DIAGNOSTI… | — |
| 182 | 362 | 816 | info | Iponatremia | testo_it_con_molta_lingua_en | — |
| 183 | 366 | 824 | info | Ipopione e riacutizzazione dei lipidi | placeholder_sezioni: CAUSE | — |
| 184 | 121 | 330 | info | Ipoplasia cerebellare | placeholder_sezioni: FARMACI_SCELTA, POSSIBILI_INTERAZIONI, CAUSE | — |
| 185 | 368 | 828 | info | Ipotermia (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 186 | 323 | 736 | info | Istoplasmosi (continua) | placeholder_sezioni: DIETA | — |
| 187 | 324 | 738 | info | La sindrome di Horner | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, CAUSE | — |
| 188 | 405 | 904 | info | Leiomioma, Stomaco, Intestino Tenue e Crasso | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 189 | 406 | 906 | info | Leishmaniosi | placeholder_sezioni: CAUSE | — |
| 190 | 407 | 908 | info | Leishmaniosi cutanea (continua) | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE; testo_it_con_molta_lingua_en | — |
| 191 | 408 | 910 | info | Leptospirosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 192 | 217 | 522 | info | Lesioni al cavo elettrico | placeholder_sezioni: CAUSE | — |
| 193 | 409 | 912 | info | Leucemia Linfocitica Cronica | placeholder_sezioni: CAUSE | — |
| 194 | 410 | 914 | info | Leucocitosi (continua) | placeholder_sezioni: FARMACI | — |
| 195 | 419 | 932 | info | Linfangectasia (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 196 | 423 | 940 | info | Linfoma cutaneo epiteliotropico | placeholder_sezioni: CAUSE | — |
| 197 | 421 | 936 | info | Linfoma: gatti | placeholder_sezioni: GENETICA | — |
| 198 | 416 | 926 | info | Lupus Eritematoso Cutaneo (Discoide) | placeholder_sezioni: CAUSE | — |
| 199 | 168 | 424 | info | Malattia Del Legamento Crociato, Craniale | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 200 | 700 | 1504 | info | Malattia Vestibolare, Geriatria-Cani | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 201 | 600 | 1298 | info | Malattia da avvelenamento da salmone | placeholder_sezioni: CAUSE | — |
| 202 | 387 | 866 | info | Malattia del disco intervertebrale, toracol… | testo_it_con_molta_lingua_en | — |
| 203 | 388 | 868 | info | Malattia del disco intervertebrale, toracol… | testo_it_con_molta_lingua_en | — |
| 204 | 385 | 862 | info | Malattia del disco intervertebrale: gatti | placeholder_sezioni: CAUSE | — |
| 205 | 522 | 1140 | info | Malattia del pericardio | placeholder_sezioni: GENETICA | — |
| 206 | 124 | 336 | info | Malattia di Chagas (tripanosomiasi american… | placeholder_sezioni: CAUSE | — |
| 207 | 404 | 902 | info | Malattia di Legg-Calvé-Perthes | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, ALTRI_TEST_LABORATORIO, PROCEDURE_DIAGNOST… | — |
| 208 | 470 | 1034 | info | Malattia mixomatosa della valvola mitrale (… | testo_it_con_molta_lingua_en | — |
| 209 | 321 | 732 | info | Malattie istiocitiche: cani e gatti | placeholder_sezioni: CAUSE | — |
| 210 | 151 | 390 | info | Malattie renali congenite e dello sviluppo | testo_it_con_molta_lingua_en | — |
| 211 | 205 | 498 | info | Malformazione della placca duttale (fibrosi… | placeholder_sezioni: CAUSE | — |
| 212 | 425 | 944 | info | Malocclusioni scheletriche e dentali | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 213 | 432 | 958 | info | Mastite | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 214 | 436 | 966 | info | Megaesofago (continua) | testo_it_con_molta_lingua_en | — |
| 215 | 639 | 1376 | info | Meningite-arterite sensibile agli steroidi:… | placeholder_sezioni: CAUSE | — |
| 216 | 441 | 976 | info | Meningite/meningoencefalite/meningomielite … | testo_it_con_molta_lingua_en | — |
| 217 | 442 | 978 | info | Meningoencefalomielite eosinofila | placeholder_sezioni: CAUSE | — |
| 218 | 446 | 986 | info | Metaemoglobinemia | placeholder_sezioni: DIAGNOSTICA_IMMAGINI | — |
| 219 | 447 | 988 | info | Metrite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 220 | 177 | 442 | info | Micosi cutanee profonde | placeholder_sezioni: GENETICA | — |
| 221 | 457 | 1008 | info | Micotossicosi: aflatossina | placeholder_sezioni: CAUSE | — |
| 222 | 261 | 612 | info | Mielopatia embolica fibrocartilaginea | placeholder_sezioni: GENETICA | — |
| 223 | 459 | 1012 | info | Mielopatia—Paresi/Paralisi—Gatti | testo_it_con_molta_lingua_en | — |
| 224 | 462 | 1018 | info | Miocardite (continua) | testo_it_con_molta_lingua_en | — |
| 225 | 466 | 1026 | info | Miopatia non infiammatoria: miotonia eredit… | placeholder_sezioni: CAUSE | — |
| 226 | 467 | 1028 | info | Miopatia, non infiammatoria-metabolica | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE | — |
| 227 | 463 | 1020 | info | Miopatia: distrofia muscolare ereditaria le… | placeholder_sezioni: CAUSE | — |
| 228 | 469 | 1032 | info | Mixedema e coma mixedema | placeholder_sezioni: CAUSE | — |
| 229 | 268 | 626 | info | Mucocele della cistifellea | placeholder_sezioni: CAUSE | — |
| 230 | 599 | 1296 | info | Mucocele salivare | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 231 | 448 | 990 | info | Mucopolisaccaridosi | placeholder_sezioni: CAUSE | — |
| 232 | 471 | 1036 | info | Narcolessia e Cataplessia | placeholder_sezioni: CAUSE | — |
| 233 | 481 | 1056 | info | Nefrotossicità indotta da farmaci | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI; testo_it_con_molta_lin… | — |
| 234 | 598 | 1294 | info | Nematodi (Ascariasis) | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 235 | 669 | 1440 | info | Neurite del trigemino, idiopatica | placeholder_sezioni: CAUSE | — |
| 236 | 486 | 1066 | info | Nistagmo | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 237 | 484 | 1062 | info | Nocardiosi/actinomicosi—cutanea | placeholder_sezioni: CAUSE | — |
| 238 | 487 | 1068 | info | Obesità | placeholder_sezioni: ALTRI_TEST_LABORATORIO, RISULTATI_PATOLOGICI | — |
| 239 | 489 | 1072 | info | Odontoma | placeholder_sezioni: CAUSE | — |
| 240 | 491 | 1076 | info | Oftalmia neonatale | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CAUSE | — |
| 241 | 165 | 418 | info | Opacità corneali: degenerazioni e infiltrati | placeholder_sezioni: CAUSE | — |
| 242 | 246 | 580 | info | Osteite alveolare felina | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 243 | 497 | 1088 | info | Osteocondrodisplasia | placeholder_sezioni: CAUSE | — |
| 244 | 498 | 1090 | info | Osteocondrosi (continua) | placeholder_sezioni: ASSISTENZA_SANITARIA | — |
| 245 | 85 | 256 | info | Ostruzione del dotto biliare (extraepatico) | placeholder_sezioni: CAUSE | — |
| 246 | 255 | 598 | info | Panleucopenia felina | placeholder_sezioni: GENETICA | — |
| 247 | 510 | 1116 | info | Panosteite | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CONSID… | — |
| 248 | 513 | 1122 | info | Paralisi | testo_it_con_molta_lingua_en | — |
| 249 | 516 | 1128 | info | Paraproteinemia | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: CAUSE | — |
| 250 | 675 | 1452 | info | Parassiti delle vie urinarie | placeholder_sezioni: CAUSE | — |
| 251 | 239 | 566 | info | Paresi e paralisi dei nervi facciali (conti… | placeholder_sezioni: PRECAUZIONI | — |
| 252 | 244 | 576 | info | Paure, fobie e ansie: gatti | placeholder_sezioni: CAUSE | — |
| 253 | 399 | 892 | info | Perforazione laringea e tracheale | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 254 | 519 | 1134 | info | Petto escavato | placeholder_sezioni: CAUSE | — |
| 255 | 573 | 1244 | info | Piodermite | placeholder_sezioni: GENETICA, ALTRI_TEST_LABORATORIO | — |
| 256 | 574 | 1246 | info | Piodermite: resistente alla meticillina | placeholder_sezioni: CAUSE | — |
| 257 | 575 | 1248 | info | Piometra (continua) | testo_it_con_molta_lingua_en | — |
| 258 | 579 | 1256 | info | Piuria | testo_it_con_molta_lingua_en | — |
| 259 | 588 | 1274 | info | Placenta trattenuta | placeholder_sezioni: CAUSE | — |
| 260 | 535 | 1166 | info | Pneumocistosi | placeholder_sezioni: CAUSE | — |
| 261 | 541 | 1178 | info | Pododermite | titolo_it_poco_riflesso_nel_testo_it | — |
| 262 | 546 | 1188 | info | Policitemia Vera | placeholder_sezioni: CAUSE | — |
| 263 | 543 | 1182 | info | Polioencefalomielite – Gatti | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 264 | 583 | 1264 | info | Polipi rettoanali | placeholder_sezioni: ALTRI_TEST_LABORATORIO, DIAGNOSTICA_IMMAGINI, POSSIBILI_INTERAZIONI,… | — |
| 265 | 537 | 1170 | info | Polmonite eosinofila | placeholder_sezioni: GENETICA | — |
| 266 | 287 | 664 | info | Pressatura della testa (continua) | placeholder_sezioni: CONTROINDICAZIONI, ATTIVITA | — |
| 267 | 433 | 960 | info | Problemi di comportamento materno (continua) | testo_it_con_molta_lingua_en | — |
| 268 | 582 | 1262 | info | Prolasso rettale e anale | placeholder_sezioni: CAUSE | — |
| 269 | 556 | 1210 | info | Proptosi | placeholder_sezioni: CAUSE | — |
| 270 | 654 | 1406 | info | Protrusione della terza palpebra (continua) | placeholder_sezioni: PRECAUZIONI | — |
| 271 | 563 | 1224 | info | Prurito | testo_it_con_molta_lingua_en | — |
| 272 | 565 | 1228 | info | Ptialismo | placeholder_sezioni: GENETICA | — |
| 273 | 581 | 1260 | info | Rabbia | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 274 | 266 | 622 | info | Reazioni alimentari, dermatologiche | placeholder_sezioni: GENETICA, ESAMI_EMATOCHIMICI_URINE; testo_it_con_molta_lingua_en | — |
| 275 | 90 | 268 | info | Reazioni trasfusionali di sangue | placeholder_sezioni: CAUSE | — |
| 276 | 275 | 640 | info | Reflusso gastroesofageo | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 277 | 586 | 1270 | info | Renomegalia | placeholder_sezioni: CAUSE | — |
| 278 | 477 | 1048 | info | Rianimazione neonatale e assistenza neonata… | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 279 | 585 | 1268 | info | Rigurgito (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 280 | 372 | 836 | info | Ritmo idioventricolare | placeholder_sezioni: GENETICA, FATTORI_RISCHIO | — |
| 281 | 451 | 996 | info | Rottura muscolare (strappo muscolare) | placeholder_sezioni: CAUSE; testo_it_con_molta_lingua_en | — |
| 282 | 607 | 1312 | info | Seminoma | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 283 | 166 | 420 | info | Sequestro corneale: gatti | placeholder_sezioni: CAUSE | — |
| 284 | 614 | 1326 | info | Shock, ipovolemico (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |
| 285 | 353 | 798 | info | Sindrome da iperviscosità | placeholder_sezioni: CAUSE | — |
| 286 | 612 | 1322 | info | Sindrome di Shaker/Tremore, sensibile ai co… | placeholder_sezioni: CAUSE | — |
| 287 | 313 | 716 | info | Sindrome epatocutanea | placeholder_sezioni: CAUSE | — |
| 288 | 335 | 760 | info | Sindrome ipereosinofila (HES) | placeholder_sezioni: CAUSE | — |
| 289 | 685 | 1472 | info | Sindrome uveodermatologica (VKH) | placeholder_sezioni: CAUSE | — |
| 290 | 458 | 1010 | info | Sindromi mielodisplastiche | placeholder_sezioni: CAUSE | — |
| 291 | 648 | 1394 | info | Siringomielia e malformazione tipo Chiari | testo_it_con_molta_lingua_en | — |
| 292 | 571 | 1240 | info | Socializzazione e corsi per cuccioli (conti… | testo_it_con_molta_lingua_en | — |
| 293 | 450 | 994 | info | Soffi, cuore | placeholder_sezioni: FARMACI_SCELTA, CONTROINDICAZIONI | — |
| 294 | 628 | 1354 | info | Spermatocele/granuloma spermatico | placeholder_sezioni: CAUSE | — |
| 295 | 123 | 334 | info | Spondilomielopatia cervicale (sindrome di W… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE | — |
| 296 | 633 | 1364 | info | Sporotricosi | placeholder_sezioni: CAUSE | — |
| 297 | 626 | 1350 | info | Starnuti, starnuti inversi, conati di vomito | placeholder_sezioni: GENETICA; testo_it_con_molta_lingua_en | — |
| 298 | 52 | 188 | info | Stenosi aortica | testo_it_con_molta_lingua_en | — |
| 299 | 415 | 924 | info | Stenosi lombosacrale e sindrome della cauda… | placeholder_sezioni: CONTROINDICAZIONI | — |
| 300 | 474 | 1042 | info | Stenosi rinofaringea | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 301 | 644 | 1386 | info | Subinvoluzione dei siti placentari | placeholder_sezioni: CAUSE | — |
| 302 | 621 | 1340 | info | Tachicardia sinusale | placeholder_sezioni: GENETICA | — |
| 303 | 317 | 724 | info | Terapie epatosupportive | titolo_it_poco_riflesso_nel_testo_it; placeholder_sezioni: DIAGNOSI, FOLLOW_UP | — |
| 304 | 652 | 1402 | info | Tetano | placeholder_sezioni: CAUSE | — |
| 305 | 653 | 1404 | info | Tetralogia di Fallot | placeholder_sezioni: CAUSE | — |
| 306 | 631 | 1360 | info | Torsione splenica | placeholder_sezioni: CAUSE | — |
| 307 | 453 | 1000 | info | Tossici dei funghi (continua) | testo_it_con_molta_lingua_en | — |
| 308 | 51 | 186 | info | Tossicosi antidepressiva – Triciclici | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, CONSIDERAZIONI_CHIRURGICHE, ATTIVITA | — |
| 309 | 61 | 208 | info | Tossicosi da aspirina | placeholder_sezioni: CAUSE | — |
| 310 | 83 | 252 | info | Tossicosi da benzodiazepine e altri aiuti p… | placeholder_sezioni: CONSIDERAZIONI_CHIRURGICHE, PRECAUZIONI | — |
| 311 | 99 | 286 | info | Tossicosi da calcipotriene/calcipotriolo | placeholder_sezioni: CAUSE | — |
| 312 | 374 | 840 | info | Tossicosi da droghe illecite/di club | placeholder_sezioni: CAUSE | — |
| 313 | 485 | 1064 | info | Tossicosi da farmaci antinfiammatori non st… | placeholder_sezioni: ATTIVITA | — |
| 314 | 530 | 1156 | info | Tossicosi da idrocarburi del petrolio | testo_it_con_molta_lingua_en | — |
| 315 | 84 | 254 | info | Tossicosi da inalatori beta-2 agonisti | placeholder_sezioni: POSSIBILI_INTERAZIONI, CAUSE | — |
| 316 | 391 | 874 | info | Tossicosi da ivermectina e altri lattoni ma… | placeholder_sezioni: ESAMI_EMATOCHIMICI_URINE, CAUSE | — |
| 317 | 478 | 1050 | info | Tossicosi da neonicotinoidi | placeholder_sezioni: CAUSE | — |
| 318 | 233 | 554 | info | Tossicosi da oli essenziali | placeholder_sezioni: CAUSE | — |
| 319 | 4 | 92 | info | Tossicosi da paracetamolo (APAP). | placeholder_sezioni: DIAGNOSTICA_IMMAGINI, PROCEDURE_DIAGNOSTICHE, CONSIDERAZIONI_CHIRURG… | — |
| 320 | 401 | 896 | info | Tossicosi da piombo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, ATTIVITA | — |
| 321 | 577 | 1252 | info | Tossicosi da piretrina e piretroide | placeholder_sezioni: CAUSE | — |
| 322 | 564 | 1226 | info | Tossicosi da pseudoefedrina/fenilefrina | placeholder_sezioni: CAUSE | — |
| 323 | 629 | 1356 | info | Tossicosi da veleno di ragno: vedova nera | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 324 | 662 | 1422 | info | Tossicosi da veleno di rospo | placeholder_sezioni: CAUSE | — |
| 325 | 625 | 1348 | info | Tossicosi da veleno di serpente: vipere | placeholder_sezioni: CAUSE | — |
| 326 | 707 | 1518 | info | Tossicosi da xilitolo | placeholder_sezioni: PROCEDURE_DIAGNOSTICHE, CAUSE | — |
| 327 | 411 | 916 | info | Tossicosi del giglio | placeholder_sezioni: CAUSE | — |
| 328 | 596 | 1290 | info | Tossicosi rodenticida: brometalina | placeholder_sezioni: CAUSE | — |
| 329 | 664 | 1428 | info | Toxoplasmosi | titolo_it_poco_riflesso_nel_testo_it | — |
| 330 | 555 | 1208 | info | Travaglio prematuro | placeholder_sezioni: CAUSE | — |
| 331 | 54 | 192 | info | Tromboembolia aortica (continua) | placeholder_sezioni: CONTROINDICAZIONI | — |
| 332 | 568 | 1234 | info | Tromboembolia polmonare (continua) | placeholder_sezioni: DIETA, CONSIDERAZIONI_CHIRURGICHE, CONTROINDICAZIONI, ATTIVITA | — |
| 333 | 667 | 1434 | info | Tumore venereo trasmissibile | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 334 | 94 | 276 | info | Tumori al cervello | placeholder_sezioni: ALTRI_TEST_LABORATORIO | — |
| 335 | 285 | 660 | info | Tumori del follicolo pilifero | placeholder_sezioni: CAUSE | — |
| 336 | 461 | 1016 | info | Tumori del miocardio | placeholder_sezioni: CAUSE | — |
| 337 | 494 | 1082 | info | Tumori della cavità orale, tumori maligni i… | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 338 | 482 | 1058 | info | Tumori della guaina nervosa | placeholder_sezioni: CAUSE | — |
| 339 | 427 | 948 | info | Tumori delle ghiandole mammarie – Gatti (co… | testo_it_con_molta_lingua_en | — |
| 340 | 488 | 1070 | info | Tumori odontogeni | placeholder_sezioni: CAUSE | — |
| 341 | 688 | 1478 | info | Tumori vaginali | placeholder_sezioni: ALTRI_TEST_LABORATORIO, CAUSE | — |
| 342 | 678 | 1458 | info | Urolitiasi, Cistina | placeholder_sezioni: CAUSE | — |
| 343 | 682 | 1466 | info | Urolitiasi, Urate (continua) | titolo_it_poco_riflesso_nel_testo_it | — |
| 344 | 679 | 1460 | info | Urolitiasi, pseudo (sangue essiccato, mater… | placeholder_sezioni: CAUSE | — |
| 345 | 690 | 1482 | info | Vasculite cutanea | placeholder_sezioni: CAUSE | — |
| 346 | 534 | 1164 | info | Versamento pleurico | testo_it_con_molta_lingua_en | — |
| 347 | 520 | 1136 | info | Vescica pelvica | placeholder_sezioni: CAUSE | — |
| 348 | 235 | 558 | info | Vocalizzazione eccessiva e risvegli notturn… | placeholder_sezioni: GENETICA, RISULTATI_PATOLOGICI; testo_it_con_molta_lingua_en | — |
| 349 | 661 | 1420 | info | Zecche e controllo delle zecche | placeholder_sezioni: DIAGNOSI_DIFFERENZIALE; testo_it_con_molta_lingua_en | — |
| 350 | 615 | 1328 | info | on-line Shock, settico (continua) | placeholder_sezioni: CONTROINDICAZIONI, PRECAUZIONI | — |

## Note

- Le euristiche sono conservative: 'strong' indica probabile disallineamento titolo↔contenuto (EN).
- I suggerimenti sono solo candidati (matching tra testo EN della voce e titoli EN di altre voci).
