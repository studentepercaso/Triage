# Report rimappatura titoli (DB ↔ PDF)

- Data: 2026-02-05T18:10:20Z
- Input DB: `veterinary_database_tradotto_aggiornato_pulito.json`
- PDF pages JSON: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json`
- Output DB: `veterinary_database_tradotto_aggiornato_pulito_rimappato.json`

## Sintesi

- Totale voci: **708**
- Voci modificate: **282**
- Voci invariate: **426**
- Titoli tradotti via GoogleTranslator (nuovi): **222**

### Backtracking (dove ho trovato il titolo)

| back | # voci |
|---:|---:|
| 0 | 452 |
| 1 | 220 |
| 2 | 33 |
| 3 | 3 |

## Dettaglio cambiamenti (prima parte)

| # | idx | Pag. | back | Titolo EN (prima → dopo) | Titolo IT (prima → dopo) |
|---:|---:|---:|---:|---|---|
| 1 | 10 | 104 | 0 | Acute Abdomen → PATHOLOGIC FINDINGS Dependent on underlying… | Addome acuto → RISULTATI PATOLOGICI Dipende dall'eziologia… |
| 2 | 12 | 108 | 1 | Respiratory Distress Syndrome (continued) → Acute Respiratory Distress Syndrome (contin… | Sindrome da distress respiratorio (continua) → Sindrome da distress respiratorio acuto (co… |
| 3 | 13 | 110 | 1 | Acute Abdomen → Acute Vomiting (continued) | Addome acuto → Vomito acuto (continua) |
| 4 | 16 | 116 | 0 | BASICS → Adenocarcinoma, Pancreas | BASI → Adenocarcinoma, Pancreas |
| 5 | 18 | 120 | 0 | BASICS → Adenocarcinoma, Skin (Sweat Gland, Sebaceou… | BASI → Adenocarcinoma della pelle (ghiandole sudor… |
| 6 | 20 | 124 | 0 | BASICS → Aggression—Between Dogs in the Household | BASI → Aggressione: tra cani in casa |
| 7 | 23 | 130 | 1 | Toward Familiar People—Dogs (continued) → Aggression Toward Familiar People—Dogs (con… | Verso le persone familiari: i cani (continu… → Aggressione verso persone familiari: cani (… |
| 8 | 25 | 134 | 1 | and Resource Guarding—Dogs (continued) → Aggression, Food and Resource Guarding—Dogs… | e protezione delle risorse: cani (continua) → Aggressione, protezione del cibo e delle ri… |
| 9 | 26 | 136 | 1 | Aggression Toward Children—Dogs → Aggression, Intercat Aggression (continued) | Aggressione verso i bambini: cani → Aggressione, aggressione intergatto (contin… |
| 10 | 27 | 138 | 0 | BASICS → Aggression, Overview—Cats | BASI → Aggressività, Panoramica: Gatti |
| 11 | 29 | 142 | 2 | Aggression Toward Children—Dogs → Aggression, Overview—Dogs (continued) | Aggressione verso i bambini: cani → Aggressività, Panoramica: Cani (continua) |
| 12 | 30 | 144 | 1 | Aggression Toward Children—Dogs → Alkaline Hyperphosphatasemia in Dogs (conti… | Aggressione verso i bambini: cani → Iperfosfatasemia alcalina nei cani (continu… |
| 13 | 32 | 148 | 1 | available online Alopecia—Cats (continued) → Alopecia—Cats (continued) | disponibile online Alopecia—Gatti (continua) → Alopecia—Gatti (continua) |
| 14 | 33 | 150 | 1 | available online Alopecia—Dogs (continued) → Alopecia—Dogs (continued) | disponibile online Alopecia—Cani (continua) → Alopecia—Cani (continua) |
| 15 | 34 | 152 | 1 | Aggression Toward Children—Dogs → Alopecia, Noninflammatory—Dogs (continued) | Aggressione verso i bambini: cani → Alopecia non infiammatoria: cani (continua) |
| 16 | 36 | 156 | 0 | BASICS → Amyloidosis | BASI → Amiloidosi |
| 17 | 43 | 170 | 1 | Camus Anemia, Nonregenerative (continued) → Anemia, Nonregenerative (continued) | Anemia di Camus, non rigenerativa (continua) → Anemia, non rigenerativa (continua) |
| 18 | 52 | 188 | 0 | BASICS → Aortic Stenosis | BASI → Stenosi aortica |
| 19 | 54 | 192 | 2 | online Aortic Thromboembolism (continued) → Aortic Thromboembolism (continued) | online Tromboembolia aortica (continua) → Tromboembolia aortica (continua) |
| 20 | 56 | 196 | 1 | Arteriovenous Fistula and Arteriovenous Mal… → Arteriovenous Malformation of the Liver (co… | Fistola artero-venosa e malformazione arter… → Malformazione artero-venosa del fegato (con… |
| 21 | 57 | 200 | 0 | BASICS → Arthritis, Septic | BASI → Artrite, settico |
| 22 | 58 | 202 | 0 | BASICS → Ascites | BASI → Ascite |
| 23 | 59 | 204 | 0 | BASICS → Aspergillosis, Disseminated Invasive | BASI → Aspergillosi, invasiva disseminata |
| 24 | 60 | 206 | 0 | BASICS → Aspergillosis, Nasal | BASI → Aspergillosi nasale |
| 25 | 61 | 208 | 0 | BASICS → Aspirin Toxicosis | BASI → Tossicosi da aspirina |
| 26 | 62 | 210 | 1 | online Asthma, Bronchitis—Cats (continued) → Asthma, Bronchitis—Cats (continued) | online Asma, bronchite – Gatti (continua) → Asma, bronchite – Gatti (continua) |
| 27 | 63 | 212 | 0 | BASICS → Ataxia | BASI → Atassia |
| 28 | 64 | 214 | 0 | BASICS → Atlantoaxial Instability | BASI → Instabilità atlantoassiale |
| 29 | 65 | 216 | 2 | BASICS → Atlantoaxial Instability (continued) | BASI → Instabilità atlantoassiale (continua) |
| 30 | 66 | 218 | 0 | BASICS → Atrial Fibrillation and Atrial Flutter | BASI → Fibrillazione atriale e flutter atriale |
| 31 | 67 | 220 | 2 | and Atrial Flutter (continued) → Atrial Fibrillation and Atrial Flutter (con… | e flutter atriale (continua) → Fibrillazione atriale e flutter atriale (co… |
| 32 | 68 | 222 | 1 | Arteriovenous Fistula and Arteriovenous Mal… → Atrial Premature Complexes (continued) | Fistola artero-venosa e malformazione arter… → Complessi atriali prematuri (continua) |
| 33 | 69 | 224 | 0 | BASICS → Atrial Standstill | BASI → Arresto atriale |
| 34 | 70 | 226 | 0 | BASICS → Atrial Wall Tear | BASI → Rottura della parete atriale |
| 35 | 71 | 228 | 0 | BASICS → Atrioventricular Block, Complete (Third Deg… | BASI → Blocco atrioventricolare completo (terzo gr… |
| 36 | 76 | 238 | 0 | BASICS → Atrioventricular Valvular Stenosis | BASI → Stenosi valvolare atrioventricolare |
| 37 | 79 | 244 | 1 | Amie Koenig Babesiosis (continued) → Babesiosis (continued) | Babesiosi di Amie Koenig (continua) → Babesiosi (continua) |
| 38 | 80 | 246 | 0 | BASICS → Bartonellosis | BASI → Bartonellosi |
| 39 | 83 | 252 | 1 | Benign Prostatic Hyperplasia → Benzodiazepine and Other Sleep Aids Toxicos… | Iperplasia prostatica benigna → Tossicosi da benzodiazepine e altri aiuti p… |
| 40 | 85 | 256 | 0 | BASICS → Bile Duct Obstruction (Extrahepatic) | BASI → Ostruzione del dotto biliare (extraepatico) |
| 41 | 86 | 260 | 1 | Holan Bile Peritonitis (continued) → Bile Peritonitis (continued) | Peritonite biliare di Holan (continua) → Peritonite biliare (continua) |
| 42 | 89 | 266 | 0 | BASICS → Blind Quiet Eye | BASI → Occhio cieco e silenzioso |
| 43 | 90 | 268 | 0 | BASICS → Blood Transfusion Reactions | BASI → Reazioni trasfusionali di sangue |
| 44 | 91 | 270 | 0 | BASICS → Botulism | BASI → Botulismo |
| 45 | 92 | 272 | 0 | BASICS → Brachycephalic Airway Syndrome | BASI → Sindrome delle vie aeree brachicefaliche |
| 46 | 94 | 276 | 0 | BASICS → Brain Tumors | BASI → Tumori al cervello |
| 47 | 95 | 278 | 0 | BASICS → Breeding, Timing | BASI → Allevamento, tempistica |
| 48 | 96 | 280 | 0 | BASICS → Bronchiectasis | BASI → Bronchiectasie |
| 49 | 97 | 282 | 0 | BASICS → Bronchitis, Chronic | BASI → Bronchite cronica |
| 50 | 98 | 284 | 0 | BASICS → Brucellosis | BASI → Brucellosi |
| 51 | 99 | 286 | 0 | BASICS → Calcipotriene/Calcipotriol Toxicosis | BASI → Tossicosi da calcipotriene/calcipotriolo |
| 52 | 100 | 288 | 0 | BASICS → Campylobacteriosis | BASI → Campilobatteriosi |
| 53 | 102 | 292 | 1 | Canine Coronavirus Infections → Canine Degenerative Myelopathy (continued) | Infezioni da coronavirus canino → Mielopatia degenerativa del cane (continua) |
| 54 | 103 | 294 | 1 | Canine Coronavirus Infections → Canine Distemper (continued) | Infezioni da coronavirus canino → Cimurro canino (continua) |
| 55 | 104 | 296 | 1 | Canine Coronavirus Infections → Canine Infectious Diarrhea (continued) | Infezioni da coronavirus canino → Diarrea infettiva canina (continua) |
| 56 | 105 | 298 | 1 | Canine Coronavirus Infections → Canine Infectious Respiratory Disease (cont… | Infezioni da coronavirus canino → Malattia respiratoria infettiva del cane (c… |
| 57 | 106 | 300 | 1 | online Canine Parvovirus (continued) → Canine Parvovirus (continued) | online Parvovirus canino (continua) → Parvovirus canino (continua) |
| 58 | 108 | 304 | 2 | Anxiety—Dogs and Cats (continued) → Car Ride Anxiety—Dogs and Cats (continued) | Ansia: cani e gatti (continua) → Ansia da viaggio in macchina: cani e gatti … |
| 59 | 111 | 310 | 1 | Arrhythmogenic Right Ventricular—Dogs (cont… → Cardiomyopathy, Arrhythmogenic Right Ventri… | Ventricolo destro aritmogeno – Cani (contin… → Cardiomiopatia, ventricolo destro aritmogen… |
| 60 | 114 | 316 | 2 | online Cardiomyopathy, Dilated—Dogs (contin… → Cardiomyopathy, Dilated—Dogs (continued) | online Cardiomiopatia dilatativa—Cani (cont… → Cardiomiopatia dilatativa—Cani (continua) |
| 61 | 117 | 322 | 1 | Aherne Cardiomyopathy, Nutritional (continu… → Cardiomyopathy, Nutritional (continued) | Cardiomiopatia di Aherne, Nutrizionale (con… → Cardiomiopatia, Nutrizionale (continua) |
| 62 | 118 | 324 | 1 | Cardiomyopathy, Hypertrophic—Dogs → Cardiomyopathy, Restrictive—Cats (continued) | Cardiomiopatia ipertrofica: cani → Cardiomiopatia restrittiva: gatti (continua) |
| 63 | 119 | 326 | 1 | Aherne Cardiopulmonary Arrest (continued) → Cardiopulmonary Arrest (continued) | Arresto cardiopolmonare di Aherne (continua) → Arresto cardiopolmonare (continua) |
| 64 | 120 | 328 | 1 | available online Cataracts (continued) → Cataracts (continued) | disponibile online Cataratta (continua) → Cataratta (continua) |
| 65 | 121 | 330 | 0 | BASICS → Cerebellar Hypoplasia | BASI → Ipoplasia cerebellare |
| 66 | 122 | 332 | 1 | Garosi Cerebrovascular Accidents (continued) → Cerebrovascular Accidents (continued) | Garosi Accidenti cerebrovascolari (continua) → Accidenti cerebrovascolari (continua) |
| 67 | 129 | 346 | 2 | online Cholangitis/Cholangiohepatitis Syndr… → Cholangitis/Cholangiohepatitis Syndrome (co… | online Sindrome da colangite/colangioepatit… → Sindrome da colangite/colangioepatite (cont… |
| 68 | 136 | 360 | 0 | Chronic Kidney Disease → Chylothorax | Malattia renale cronica → Chilotorace |
| 69 | 137 | 362 | 1 | of the Liver (continued) → Cirrhosis and Fibrosis of the Liver (contin… | del Fegato (continua) → Cirrosi e fibrosi del fegato (continua) |
| 70 | 153 | 394 | 2 | Ocular Anomalies (continued) → Congenital Ocular Anomalies (continued) | Anomalie oculari (continua) → Anomalie oculari congenite (continua) |
| 71 | 154 | 396 | 1 | Congenital Ocular Anomalies → Congenital Spinal and Vertebral Malformatio… | Anomalie oculari congenite → Malformazioni spinali e vertebrali congenit… |
| 72 | 155 | 398 | 1 | Heart Failure, Left-Sided (continued) → Congestive Heart Failure, Left-Sided (conti… | Insufficienza cardiaca, lato sinistro (cont… → Insufficienza cardiaca congestizia, lato si… |
| 73 | 156 | 400 | 1 | Congenital Ocular Anomalies → Congestive Heart Failure, Right-Sided (cont… | Anomalie oculari congenite → Insufficienza cardiaca congestizia, lato de… |
| 74 | 157 | 402 | 1 | available online Conjunctivitis—Cats (conti… → Conjunctivitis—Cats (continued) | disponibile online Congiuntivite – Gatti (c… → Congiuntivite – Gatti (continua) |
| 75 | 158 | 404 | 1 | Congenital Ocular Anomalies → Conjunctivitis—Dogs (continued) | Anomalie oculari congenite → Congiuntivite: cani (continua) |
| 76 | 159 | 406 | 1 | Congenital Ocular Anomalies → Constipation and Obstipation (continued) | Anomalie oculari congenite → Costipazione e ostinazione (continua) |
| 77 | 160 | 408 | 0 | BASICS → Coonhound Paralysis (Acute Polyradiculoneur… | BASI → Paralisi del Coonhound (poliradicoloneurite… |
| 78 | 163 | 414 | 0 | BASICS → Coprophagia and Pica | BASI → Coprofagia e Pica |
| 79 | 164 | 416 | 0 | BASICS → Corneal and Scleral Lacerations | BASI → Lacerazioni corneali e sclerali |
| 80 | 165 | 418 | 0 | BASICS → Corneal Opacities—Degenerations and Infiltr… | BASI → Opacità corneali: degenerazioni e infiltrati |
| 81 | 166 | 420 | 0 | BASICS → Corneal Sequestrum—Cats | BASI → Sequestro corneale: gatti |
| 82 | 167 | 422 | 1 | available online Cough (continued) → Cough (continued) | disponibile online Tosse (continua) → Tosse (continua) |
| 83 | 168 | 424 | 0 | BASICS → Cruciate Ligament Disease, Cranial | BASI → Malattia Del Legamento Crociato, Craniale |
| 84 | 169 | 426 | 0 | BASICS → Cryptococcosis | BASI → Criptococcosi |
| 85 | 170 | 428 | 0 | BASICS → Cryptorchidism | BASI → Criptorchidismo |
| 86 | 176 | 440 | 1 | available online Deafness (continued) → Deafness (continued) | disponibile online Sordità (continua) → Sordità (continua) |
| 87 | 181 | 450 | 1 | Dentigerous Cyst → Dermatomyositis (continued) | Cisti dentigera → Dermatomiosite (continua) |
| 88 | 186 | 460 | 0 | BASICS → Dermatoses, Neoplastic | BASI → Dermatosi, Neoplastiche |
| 89 | 188 | 464 | 0 | BASICS → Dermatoses, Sterile Nodular/Granulomatous | BASI → Dermatosi, nodulari/granulomatose sterili |
| 90 | 190 | 468 | 1 | online Dermatoses, Vesiculopustular (contin… → Dermatoses, Vesiculopustular (continued) | online Dermatosi vescicolopustolose (contin… → Dermatosi vescicolopustolose (continua) |
| 91 | 192 | 472 | 1 | Landsberg Destructive Behavior—Dogs (contin… → Destructive Behavior—Dogs (continued) | Comportamento distruttivo di Landsberg: can… → Comportamento distruttivo: cani (continua) |
| 92 | 193 | 474 | 1 | online Diabetes Insipidus (continued) → Diabetes Insipidus (continued) | online Diabete insipido (continua) → Diabete insipido (continua) |
| 93 | 194 | 476 | 1 | Hyperosmolar Hyperglycemic State (continued) → Diabetes Mellitus With Hyperosmolar Hypergl… | Stato iperglicemico iperosmolare (continua) → Diabete Mellito Con Stato Iperglicemico Ipe… |
| 94 | 195 | 478 | 1 | Mellitus With Ketoacidosis (continued) → Diabetes Mellitus With Ketoacidosis (contin… | Mellito con chetoacidosi (continua) → Diabete mellito con chetoacidosi (continua) |
| 95 | 196 | 480 | 1 | Mellitus Without Complication—Cats (continu… → Diabetes Mellitus Without Complication—Cats… | Mellito senza complicazioni – Gatti (contin… → Diabete mellito senza complicazioni: gatti … |
| 96 | 197 | 482 | 1 | Mellitus Without Complication—Dogs (continu… → Diabetes Mellitus Without Complication—Dogs… | Mellito senza complicazioni – Cani (continu… → Diabete mellito senza complicazioni: cani (… |
| 97 | 199 | 486 | 1 | online Diarrhea, Chronic—Cats (continued) → Diarrhea, Chronic—Cats (continued) | online Diarrea cronica - Gatti (continua) → Diarrea cronica - Gatti (continua) |
| 98 | 200 | 488 | 1 | online Diarrhea, Chronic—Dogs (continued) → Diarrhea, Chronic—Dogs (continued) | online Diarrea cronica—Cani (continua) → Diarrea cronica—Cani (continua) |
| 99 | 202 | 492 | 1 | Lobprise Discolored Tooth/Teeth (continued) → Discolored Tooth/Teeth (continued) | Dente/Denti scoloriti di Lobprise (continua) → Dente/Denti scoloriti (continua) |
| 100 | 203 | 494 | 1 | Diisocyanate Glues → Discospondylitis (continued) | Colle diisocianiche → Discospondilite (continua) |
| 101 | 204 | 496 | 1 | Diisocyanate Glues → Disseminated Intravascular Coagulation (con… | Colle diisocianiche → Coagulazione intravascolare disseminata (co… |
| 102 | 206 | 500 | 2 | Ductal Plate Malformation (Congenital Hepat… → Ductal Plate Malformation (Congenital Hepat… | Malformazione della placca duttale (fibrosi… → Malformazione della placca duttale (fibrosi… |
| 103 | 209 | 506 | 2 | available online Dysphagia (continued) → Dysphagia (continued) | disponibile online Disfagia (continua) → Disfagia (continua) |
| 104 | 210 | 508 | 1 | Respiratory Distress (continued) → Dyspnea and Respiratory Distress (continued) | Distress respiratorio (continua) → Dispnea e distress respiratorio (continua) |
| 105 | 220 | 528 | 1 | Encephalitis Secondary to Parasitic Migrati… → Endocarditis, Infective (continued) | Encefalite secondaria a migrazione parassit… → Endocardite Infettiva (continua) |
| 106 | 221 | 530 | 1 | Aherne Endomyocardial Diseases—Cats (contin… → Endomyocardial Diseases—Cats (continued) | Malattie endomiocardiche di Aherne – Gatti … → Malattie endomiocardiche: gatti (continua) |
| 107 | 223 | 534 | 1 | Eosinophilia → Eosinophilic Granuloma Complex (continued) | Eosinofilia → Complesso del granuloma eosinofilo (continu… |
| 108 | 231 | 550 | 1 | online Esophageal Stricture (continued) → Esophageal Stricture (continued) | online Stenosi esofagea (continua) → Stenosi esofagea (continua) |
| 109 | 232 | 552 | 1 | Esophageal Diverticula → Esophagitis (continued) | Diverticoli esofagei → Esofagite (continua) |
| 110 | 236 | 560 | 0 | BASICS → Exercise-Induced Weakness/Collapse in Labra… | BASI → Debolezza/collasso indotto dall'esercizio f… |
| 111 | 239 | 566 | 1 | Eyelash Disorders (Trichiasis/Distichiasis/… → Facial Nerve Paresis and Paralysis (continu… | Disturbi delle ciglia (trichiasi/distichias… → Paresi e paralisi dei nervi facciali (conti… |
| 112 | 240 | 568 | 1 | Eyelash Disorders (Trichiasis/Distichiasis/… → False Pregnancy (continued) | Disturbi delle ciglia (trichiasi/distichias… → Falsa gravidanza (continua) |
| 113 | 241 | 570 | 1 | Eyelash Disorders (Trichiasis/Distichiasis/… → Familial Shar-Pei Fever (continued) | Disturbi delle ciglia (trichiasi/distichias… → Febbre familiare di Shar-Pei (continua) |
| 114 | 247 | 582 | 1 | Feline Alveolar Osteitis → Feline Calicivirus Infection (continued) | Osteite alveolare felina → Infezione da Calicivirus felino (continua) |
| 115 | 265 | 620 | 0 | BASICS → Flea Bite Hypersensitivity and Flea Control | BASI → Ipersensibilità al morso delle pulci e cont… |
| 116 | 266 | 622 | 0 | BASICS → Food Reactions, Dermatologic | BASI → Reazioni alimentari, dermatologiche |
| 117 | 267 | 624 | 0 | BASICS → Food Reactions (Gastrointestinal), Adverse | BASI → Reazioni alimentari (gastrointestinali), av… |
| 118 | 270 | 630 | 0 | BASICS → Gastric Motility Disorders | BASI → Disturbi della motilità gastrica |
| 119 | 271 | 632 | 0 | BASICS → Gastritis, Chronic | BASI → Gastrite cronica |
| 120 | 272 | 634 | 0 | BASICS → Gastroduodenal Ulceration/Erosion | BASI → Ulcerazione/erosione gastroduodenale |
| 121 | 276 | 642 | 1 | Gastroesophageal Reflux → Gastrointestinal Obstruction (continued) | Reflusso gastroesofageo → Ostruzione gastrointestinale (continua) |
| 122 | 280 | 650 | 0 | BASICS → Glucagonoma | BASI → Glucagonoma |
| 123 | 282 | 654 | 0 | BASICS → Gluten Enteropathy in Irish Setters | BASI → Enteropatia da glutine nei setter irlandesi |
| 124 | 283 | 656 | 0 | BASICS → Glycogen-Type Vacuolar Hepatopathy | BASI → Epatopatia vacuolare di tipo glicogeno |
| 125 | 285 | 660 | 0 | BASICS → Hair Follicle Tumors | BASI → Tumori del follicolo pilifero |
| 126 | 286 | 662 | 1 | available online Halitosis (continued) → Halitosis (continued) | disponibile online Alitosi (continua) → Alitosi (continua) |
| 127 | 287 | 664 | 1 | Glucosuria → Head Pressing (continued) | Glicosuria → Pressatura della testa (continua) |
| 128 | 288 | 666 | 1 | online Head Tilt (continued) → Head Tilt (continued) | Inclinazione della testa in linea (continua) → Inclinazione della testa in linea (continua) |
| 129 | 290 | 670 | 1 | Heartworm Disease—Cats → Heartworm Disease—Dogs (continued) | Filariosi cardiopolmonare: gatti → Filariosi cardiopolmonare: cani (continua) |
| 130 | 291 | 672 | 1 | Stroke and Hyperthermia (continued) → Heat Stroke and Hyperthermia (continued) | Ictus e ipertermia (continua) → Colpo di calore e ipertermia (continua) |
| 131 | 292 | 674 | 1 | Heartworm Disease—Cats → Helicobacter spp. (continued) | Filariosi cardiopolmonare: gatti → Helicobacter spp. (continua) |
| 132 | 302 | 694 | 1 | Hemothorax → Hepatic Encephalopathy (continued) | Emotorace → Encefalopatia epatica (continua) |
| 133 | 314 | 718 | 0 | BASICS → 1 | DDC | BASI → 1| DDC |
| 134 | 315 | 720 | 2 | Hepatocutaneous Syndrome → 1 | DDC (continued) | Sindrome epatocutanea → 1| DDC (continua) |
| 135 | 318 | 726 | 1 | Hepatosupportive Therapies → Hepatotoxins (continued) | Terapie epatosupportive → Epatotossine (continua) |
| 136 | 320 | 730 | 1 | or Hip Dysplasia (continued) → Hip Dysplasia (continued) | o Displasia dell'anca (continua) → Displasia dell'anca (continua) |
| 137 | 323 | 736 | 1 | Histiocytosis, Cutaneous → Histoplasmosis (continued) | Istiocitosi cutanea → Istoplasmosi (continua) |
| 138 | 326 | 742 | 3 | available online Housesoiling—Cats (continu… → Housesoiling—Cats (continued) | disponibile online Housesoiling—Gatti (cont… → Housesoiling—Gatti (continua) |
| 139 | 327 | 744 | 1 | available online Housesoiling—Dogs (continu… → Housesoiling—Dogs (continued) | disponibile online Housesuiling—Cani (conti… → Housesuiling—Cani (continua) |
| 140 | 328 | 746 | 1 | Horner’s Syndrome → Hydrocephalus (continued) | La sindrome di Horner → Idrocefalo (continua) |
| 141 | 331 | 752 | 2 | Dogs (continued) → Hyperadrenocorticism (Cushing’s Syndrome)—D… | Cani (continua) → Iperadrenocorticismo (sindrome di Cushing) … |
| 142 | 335 | 760 | 0 | BASICS → Hypereosinophilic Syndrome (HES) | BASI → Sindrome ipereosinofila (HES) |
| 143 | 336 | 764 | 1 | Hyperchloremia → Hyperglycemia (continued) | Ipercloremia → Iperglicemia (continua) |
| 144 | 337 | 766 | 1 | Hyperchloremia → Hyperkalemia (continued) | Ipercloremia → Iperkaliemia (continua) |
| 145 | 338 | 768 | 1 | available online Hyperlipidemia (continued) → Hyperlipidemia (continued) | disponibile online Iperlipidemia (continua) → Iperlipidemia (continua) |
| 146 | 339 | 770 | 1 | Hyperchloremia → Hypermagnesemia (continued) | Ipercloremia → Ipermagnesiemia (continua) |
| 147 | 350 | 792 | 1 | Hypertension, Systemic Arterial → Hyperthyroidism (continued) | Ipertensione arteriosa sistemica → Ipertiroidismo (continua) |
| 148 | 351 | 794 | 1 | Hypertension, Systemic Arterial → Hypertrophic Osteodystrophy (continued) | Ipertensione arteriosa sistemica → Osteodistrofia ipertrofica (continua) |
| 149 | 354 | 800 | 0 | Myrna Hyphema (continued) → (e.g., chronic renal disease, hyperthyroidi… | Myrna Ifema (continua) → (ad esempio, malattia renale cronica, ipert… |
| 150 | 355 | 802 | 1 | Hyperviscosity Syndrome → Hypoadrenocorticism (Addison’s Disease) (co… | Sindrome da iperviscosità → Ipoadrenocorticismo (morbo di Addison) (con… |
| 151 | 359 | 810 | 1 | available online Hypoglycemia (continued) → Hypoglycemia (continued) | disponibile online Ipoglicemia (continua) → Ipoglicemia (continua) |
| 152 | 361 | 814 | 1 | Lathan Hypomagnesemia (continued) → Hypomagnesemia (continued) | Ipomagnesiemia di Lathan (continua) → Ipomagnesiemia (continua) |
| 153 | 362 | 816 | 0 | BASICS → Hyponatremia | BASI → Iponatremia |
| 154 | 364 | 820 | 2 | available online Hypoparathyroidism (contin… → Hypoparathyroidism (continued) | disponibile online Ipoparatiroidismo (conti… → Ipoparatiroidismo (continua) |
| 155 | 365 | 822 | 1 | Hypoparathyroidism → Hypophosphatemia (continued) | Ipoparatiroidismo → Ipofosfatemia (continua) |
| 156 | 368 | 828 | 1 | Hyposthenuria → Hypothermia (continued) | Ipostenuria → Ipotermia (continua) |
| 157 | 377 | 846 | 1 | Immunoproliferative Enteropathy of Basenjis → Incontinence, Fecal (continued) | Enteropatia immunoproliferativa dei Basenji → Incontinenza, Fecale (continua) |
| 158 | 378 | 848 | 1 | Immunoproliferative Enteropathy of Basenjis → Incontinence, Urinary (continued) | Enteropatia immunoproliferativa dei Basenji → Incontinenza urinaria (continua) |
| 159 | 379 | 850 | 1 | online Infertility, Female—Dogs (continued) → Infertility, Female—Dogs (continued) | online Infertilità, Femmine—Cani (continua) → Infertilità, Femmine—Cani (continua) |
| 160 | 380 | 852 | 1 | Immunoproliferative Enteropathy of Basenjis → Infertility, Male—Dogs (continued) | Enteropatia immunoproliferativa dei Basenji → Infertilità maschile-cani (continua) |
| 161 | 381 | 854 | 1 | Immunoproliferative Enteropathy of Basenjis → Inflammatory Bowel Disease (continued) | Enteropatia immunoproliferativa dei Basenji → Malattia infiammatoria intestinale (continu… |
| 162 | 382 | 856 | 1 | Amie Koenig Influenza (continued) → Influenza (continued) | Influenza di Amie Koenig (continua) → Influenza (continua) |
| 163 | 384 | 860 | 2 | available online Insulinoma (continued) → Insulinoma (continued) | disponibile online Insulinoma (continua) → Insulinoma (continua) |
| 164 | 386 | 864 | 1 | Disc Disease, Cervical (continued) → Intervertebral Disc Disease, Cervical (cont… | Malattia del disco cervicale (continua) → Malattia del disco intervertebrale, cervica… |
| 165 | 388 | 868 | 2 | Disc Disease, Thoracolumbar (continued) → Intervertebral Disc Disease, Thoracolumbar … | Malattia del disco toracolombare (continua) → Malattia del disco intervertebrale, toracol… |
| 166 | 392 | 876 | 1 | Ivermectin and Other Macrocyclic Lactones T… → Joint Luxations (continued) | Tossicosi da ivermectina e altri lattoni ma… → Lussazioni articolari (continua) |
| 167 | 397 | 886 | 1 | and Kitten Classes (continued) → Kitten Socialization and Kitten Classes (co… | e lezioni per gattini (continua) → Socializzazione dei gattini e corsi per gat… |
| 168 | 407 | 908 | 1 | Leishmaniosis → Leishmaniosis, Cutaneous (continued) | Leishmaniosi → Leishmaniosi cutanea (continua) |
| 169 | 410 | 914 | 1 | Camus Leukocytosis (continued) → Leukocytosis (continued) | Leucocitosi di Camus (continua) → Leucocitosi (continua) |
| 170 | 411 | 916 | 0 | BASICS → Lily Toxicosis | BASI → Tossicosi del giglio |
| 171 | 413 | 920 | 0 | BASICS → Lower Urinary Tract Infection, Bacterial | BASI → Infezione del tratto urinario inferiore, ba… |
| 172 | 414 | 922 | 0 | BASICS → Lower Urinary Tract Infection, Fungal | BASI → Infezione del tratto urinario inferiore, fu… |
| 173 | 415 | 924 | 1 | Liver Fluke Infestation → Lumbosacral Stenosis and Cauda Equina Syndr… | Infestazione da trematodi epatici → Stenosi lombosacrale e sindrome della cauda… |
| 174 | 416 | 926 | 0 | BASICS → Lupus Erythematosus, Cutaneous (Discoid) | BASI → Lupus Eritematoso Cutaneo (Discoide) |
| 175 | 417 | 928 | 1 | Liver Fluke Infestation → Lupus Erythematosus, Systemic (SLE) (contin… | Infestazione da trematodi epatici → Lupus Eritematoso Sistemico (LES) (continua) |
| 176 | 418 | 930 | 1 | online Lyme Borreliosis (continued) → Lyme Borreliosis (continued) | online Borreliosi di Lyme (continua) → Borreliosi di Lyme (continua) |
| 177 | 419 | 932 | 1 | Liver Fluke Infestation → Lymphangiectasia (continued) | Infestazione da trematodi epatici → Linfangectasia (continua) |
| 178 | 421 | 936 | 0 | BASICS → Lymphoma—Cats | BASI → Linfoma: gatti |
| 179 | 424 | 942 | 0 | BASICS → Malassezia Dermatitis | BASI → Dermatite da Malassezia |
| 180 | 426 | 946 | 0 | BASICS → Mammary Gland Hyperplasia—Cats | BASI → Iperplasia delle ghiandole mammarie: gatti |
| 181 | 427 | 948 | 1 | Malocclusions—Skeletal and Dental → Mammary Gland Tumors—Cats (continued) | Malocclusioni scheletriche e dentali → Tumori delle ghiandole mammarie – Gatti (co… |
| 182 | 429 | 952 | 0 | BASICS → Marking, Roaming, and Mounting Behavior—Cats | BASI → Comportamento di marcatura, vagabondaggio e… |
| 183 | 433 | 960 | 1 | Mastitis → Maternal Behavior Problems (continued) | Mastite → Problemi di comportamento materno (continua) |
| 184 | 434 | 962 | 1 | and Mandibular Fractures (continued) → Maxillary and Mandibular Fractures (continu… | e fratture mandibolari (continua) → Fratture mascellari e mandibolari (continua) |
| 185 | 435 | 964 | 1 | Mastitis → Megacolon (continued) | Mastite → Megacolon (continua) |
| 186 | 439 | 972 | 1 | Melanocytic Tumors, Skin and Digit → Melena (continued) | Tumori melanocitici, pelle e dita → Melena (continua) |
| 187 | 443 | 980 | 1 | Meningoencephalomyelitis, Eosinophilic → Meningoencephalomyelitis of Unknown Etiolog… | Meningoencefalomielite eosinofila → Meningoencefalomielite ad eziologia sconosc… |
| 188 | 449 | 992 | 1 | Koenig Multidrug-Resistant Infections (cont… → Multidrug-Resistant Infections (continued) | Infezioni multiresistenti Koenig (continua) → Infezioni multiresistenti (continua) |
| 189 | 453 | 1000 | 2 | have Mushroom Toxicoses (continued) → Mushroom Toxicoses (continued) | hanno tossine da funghi (continua) → Tossici dei funghi (continua) |
| 190 | 464 | 1022 | 1 | and Extraocular Myositis (continued) → Myopathy—Masticatory and Extraocular Myosit… | e miosite extraoculare (continua) → Miopatia: miosite masticatoria ed extraocul… |
| 191 | 470 | 1034 | 1 | Mitral Valve Disease (continued) → Myxomatous Mitral Valve Disease (continued) | Malattia della valvola mitrale (continua) → Malattia mixomatosa della valvola mitrale (… |
| 192 | 475 | 1044 | 1 | and Back Pain (continued) → Neck and Back Pain (continued) | e mal di schiena (continua) → Dolore al collo e alla schiena (continua) |
| 193 | 485 | 1064 | 1 | Nocardiosis/Actinomycosis—Cutaneous → Nonsteroidal Anti-inflammatory Drug Toxicos… | Nocardiosi/actinomicosi—cutanea → Tossicosi da farmaci antinfiammatori non st… |
| 194 | 490 | 1074 | 1 | Odontoma → Oliguria and Anuria (continued) | Odontoma → Oliguria e Anuria (continua) |
| 195 | 491 | 1076 | 0 | BASICS → Ophthalmia Neonatorum | BASI → Oftalmia neonatale |
| 196 | 495 | 1084 | 1 | Oral Cavity Tumors, Undifferentiated Malign… → Orbital Diseases (Exophthalmos, Enophthalmo… | Tumori della cavità orale, tumori maligni i… → Malattie orbitali (esoftalmo, enoftalmo, st… |
| 197 | 496 | 1086 | 1 | and Carbamate Toxicosis (continued) → Organophosphorus and Carbamate Toxicosis (c… | e tossicosi da carbammati (continua) → Tossicosi da organofosfori e carbammati (co… |
| 198 | 498 | 1090 | 1 | Osteochondrodysplasia → Osteochondrosis (continued) | Osteocondrodisplasia → Osteocondrosi (continua) |
| 199 | 499 | 1092 | 1 | Osteochondrodysplasia → Osteomyelitis (continued) | Osteocondrodisplasia → Osteomielite (continua) |
| 200 | 500 | 1094 | 1 | available online Osteosarcoma (continued) → Osteosarcoma (continued) | disponibile online Osteosarcoma (continua) → Osteosarcoma (continua) |
| 201 | 501 | 1096 | 1 | Osteochondrodysplasia → Otitis Externa and Media (continued) | Osteocondrodisplasia → Otite esterna e media (continua) |
| 202 | 502 | 1098 | 1 | Osteochondrodysplasia → Otitis Media and Interna (continued) | Osteocondrodisplasia → Otite media e interna (continua) |
| 203 | 505 | 1104 | 1 | Ovulatory Failure → Pain (Acute, Chronic, and Postoperative) (c… | Fallimento ovulatorio → Dolore (acuto, cronico e postoperatorio) (c… |
| 204 | 506 | 1108 | 1 | Ovulatory Failure → Palatal Defects (continued) | Fallimento ovulatorio → Difetti palatali (continua) |
| 205 | 507 | 1110 | 1 | available online Pancreatitis—Cats (continu… → Pancreatitis—Cats (continued) | disponibile online Pancreatite—Gatti (conti… → Pancreatite—Gatti (continua) |
| 206 | 508 | 1112 | 1 | available online Pancreatitis—Dogs (continu… → Pancreatitis—Dogs (continued) | disponibile online Pancreatite—Cani (contin… → Pancreatite—Cani (continua) |
| 207 | 509 | 1114 | 1 | available online Pancytopenia (continued) → Pancytopenia (continued) | disponibile online Pancitopenia (continua) → Pancitopenia (continua) |
| 208 | 517 | 1130 | 1 | Paraproteinemia → Patellar Luxation (continued) | Paraproteinemia → Lussazione rotulea (continua) |
| 209 | 521 | 1138 | 1 | available online Pemphigus (continued) → Pemphigus (continued) | disponibile online Pemfigo (continua) → Pemfigo (continua) |
| 210 | 523 | 1142 | 2 | Pericardial Disease → Pericardial Disease (continued) | Malattia del pericardio → Malattia del pericardio (continua) |
| 211 | 524 | 1144 | 1 | Rondeau Perineal Hernia (continued) → Perineal Hernia (continued) | Ernia perineale di Rondeau (continua) → Ernia perineale (continua) |
| 212 | 525 | 1146 | 1 | online Periodontal Disease (continued) → Periodontal Disease (continued) | online Malattia parodontale (continua) → Malattia parodontale (continua) |
| 213 | 526 | 1148 | 1 | Pericardial Disease → Peripheral Edema (continued) | Malattia del pericardio → Edema periferico (continua) |
| 214 | 544 | 1184 | 1 | Polioencephalomyelitis—Cats → Polyarthritis, Erosive, Immune-Mediated (co… | Polioencefalomielite – Gatti → Poliartrite erosiva, immunomediata (continu… |
| 215 | 545 | 1186 | 1 | Polioencephalomyelitis—Cats → Polyarthritis, Nonerosive, Immune-Mediated,… | Polioencefalomielite – Gatti → Poliartrite non erosiva, immunomediata, can… |
| 216 | 549 | 1196 | 1 | Polycythemia Vera → Polyuria and Polydipsia (continued) | Policitemia Vera → Poliuria e polidipsia (continua) |
| 217 | 552 | 1202 | 2 | Vascular Anomaly, Congenital (continued) → Portosystemic Vascular Anomaly, Congenital … | Anomalia vascolare congenita (continua) → Anomalia vascolare portosistemica, congenit… |
| 218 | 554 | 1206 | 1 | in the Bitch (continued) → Pregnancy Edema in the Bitch (continued) | nella Cagna (continua) → Edema da gravidanza nella cagna (continua) |
| 219 | 557 | 1212 | 1 | Breeding Male Dog (continued) → Prostate Disease in the Breeding Male Dog (… | Riproduttore di cani maschi (continua) → Malattia della prostata nel cane maschio ri… |
| 220 | 562 | 1222 | 2 | available online Proteinuria (continued) → Proteinuria (continued) | disponibile online Proteinuria (continua) → Proteinuria (continua) |
| 221 | 567 | 1232 | 0 | Pulmonary Edema, Noncardiogenic (continued) → accompanied by atelectasis, vascular conges… | Edema polmonare non cardiogeno (continua) → accompagnato da atelettasia, congestione va… |
| 222 | 568 | 1234 | 1 | Pulmonary Contusions → Pulmonary Thromboembolism (continued) | Contusioni polmonari → Tromboembolia polmonare (continua) |
| 223 | 569 | 1236 | 1 | Pulmonary Contusions → Pulmonic Stenosis (continued) | Contusioni polmonari → Stenosi polmonare (continua) |
| 224 | 571 | 1240 | 1 | Pulmonary Contusions → Puppy Socialization and Puppy Classes (cont… | Contusioni polmonari → Socializzazione e corsi per cuccioli (conti… |
| 225 | 572 | 1242 | 0 | BASICS → Pyelonephritis | BASI → Pielonefrite |
| 226 | 573 | 1244 | 0 | BASICS → Pyoderma | BASI → Piodermite |
| 227 | 574 | 1246 | 0 | BASICS → Pyoderma—Methicillin-Resistant | BASI → Piodermite: resistente alla meticillina |
| 228 | 575 | 1248 | 1 | Pulmonary Contusions → Pyometra (continued) | Contusioni polmonari → Piometra (continua) |
| 229 | 576 | 1250 | 0 | BASICS → Pyothorax | BASI → Piotorace |
| 230 | 578 | 1254 | 0 | BASICS → Pythiosis | BASI → Pitiosi |
| 231 | 579 | 1256 | 0 | BASICS → Pyuria | BASI → Piuria |
| 232 | 580 | 1258 | 0 | Q Fever → Fever | Febbre Q → Febbre Q |
| 233 | 581 | 1260 | 0 | BASICS → Rabies | BASI → Rabbia |
| 234 | 582 | 1262 | 0 | BASICS → Rectal and Anal Prolapse | BASI → Prolasso rettale e anale |
| 235 | 583 | 1264 | 0 | BASICS → Rectoanal Polyps | BASI → Polipi rettoanali |
| 236 | 584 | 1266 | 1 | online Red Eye (continued) → Red Eye (continued) | in linea Occhi rossi (continua) → in linea Occhi rossi (continua) |
| 237 | 585 | 1268 | 1 | available online Regurgitation (continued) → Regurgitation (continued) | disponibile online Rigurgito (continua) → Rigurgito (continua) |
| 238 | 586 | 1270 | 0 | BASICS → Renomegaly | BASI → Renomegalia |
| 239 | 589 | 1276 | 1 | online Retinal Degeneration (continued) → Retinal Degeneration (continued) | online Degenerazione retinica (continua) → Degenerazione retinica (continua) |
| 240 | 590 | 1278 | 1 | Retained Placenta → Retinal Detachment (continued) | Placenta trattenuta → Distacco di retina (continua) |
| 241 | 591 | 1280 | 1 | online Retinal Hemorrhage (continued) → Retinal Hemorrhage (continued) | online Emorragia retinica (continua) → Emorragia retinica (continua) |
| 242 | 597 | 1292 | 1 | Hovda Rodenticide Toxicosis—Cholecalciferol… → Rodenticide Toxicosis—Cholecalciferol (cont… | Hovda Tossicosi rodenticida – Colecalcifero… → Tossicosi rodenticida: colecalciferolo (con… |
| 243 | 601 | 1300 | 1 | Amie Koenig Salmonellosis (continued) → Salmonellosis (continued) | Salmonellosi di Amie Koenig (continua) → Salmonellosi (continua) |
| 244 | 602 | 1302 | 1 | Hovda Salt Toxicosis (continued) → Salt Toxicosis (continued) | Tossicosi del sale Hovda (continua) → Tossicosi salina (continua) |
| 245 | 605 | 1308 | 1 | Sebaceous Adenitis, Granulomatous → Seizures (Convulsions, Status Epilepticus)—… | Adenite sebacea, granulomatosa → Convulsioni (convulsioni, stato epilettico)… |
| 246 | 606 | 1310 | 1 | Sebaceous Adenitis, Granulomatous → Seizures (Convulsions, Status Epilepticus)—… | Adenite sebacea, granulomatosa → Convulsioni (convulsioni, stato epilettico)… |
| 247 | 608 | 1314 | 1 | Seminoma → Separation Anxiety Syndrome (continued) | Seminoma → Sindrome da ansia da separazione (continua) |
| 248 | 610 | 1318 | 1 | Seminoma → Sepsis and Bacteremia (continued) | Seminoma → Sepsi e batteriemia (continua) |
| 249 | 613 | 1324 | 1 | Shaker/Tremor Syndrome, Corticosteroid Resp… → Shock, Cardiogenic (continued) | Sindrome di Shaker/Tremore, sensibile ai co… → Shock, cardiogeno (continua) |
| 250 | 614 | 1326 | 1 | Aherne Shock, Hypovolemic (continued) → Shock, Hypovolemic (continued) | Shock di Aherne, ipovolemico (continua) → Shock, ipovolemico (continua) |
| 251 | 615 | 1328 | 1 | online Shock, Septic (continued) → Shock, Septic (continued) | on-line Shock, settico (continua) → on-line Shock, settico (continua) |
| 252 | 616 | 1330 | 1 | and Tendon Conditions (continued) → Shoulder Joint, Ligament, and Tendon Condit… | e condizioni dei tendini (continua) → Condizioni dell'articolazione della spalla,… |
| 253 | 617 | 1332 | 0 | BASICS → Sick Sinus Syndrome | BASI → Sindrome del seno malato |
| 254 | 618 | 1334 | 0 | BASICS → Sinus Arrest and Sinoatrial Block | BASI → Arresto sinusale e blocco senoatriale |
| 255 | 619 | 1336 | 0 | BASICS → Sinus Arrhythmia | BASI → Aritmia sinusale |
| 256 | 620 | 1338 | 0 | BASICS → Sinus Bradycardia | BASI → Bradicardia sinusale |
| 257 | 621 | 1340 | 0 | BASICS → Sinus Tachycardia | BASI → Tachicardia sinusale |
| 258 | 632 | 1362 | 1 | Kate Holan Splenomegaly (continued) → Splenomegaly (continued) | Kate Holan Splenomegalia (continua) → Splenomegalia (continua) |
| 259 | 641 | 1380 | 1 | Steroid-Responsive Meningitis-Arteritis—Dogs → Stomatitis and Oral Ulceration (continued) | Meningite-arterite sensibile agli steroidi:… → Stomatite e ulcerazione orale (continua) |
| 260 | 646 | 1390 | 1 | Handout available online (continued) → Supraventricular Tachycardia (continued) | Dispensa disponibile online (continua) → Tachicardia sopraventricolare (continua) |
| 261 | 649 | 1396 | 2 | and Chiari-Like Malformation (continued) → Syringomyelia and Chiari-Like Malformation … | e malformazione tipo Chiari (continua) → Siringomielia e malformazione tipo Chiari (… |
| 262 | 651 | 1400 | 0 | BASICS → Temporomandibular Joint Disorder | BASI → Disturbo dell'articolazione temporo-mandibo… |
| 263 | 657 | 1412 | 1 | Tetralogy of Fallot → Thrombocytopenia, Primary Immune-Mediated (… | Tetralogia di Fallot → Trombocitopenia immunomediata primaria (con… |
| 264 | 658 | 1414 | 1 | Camus Thrombocytosis (continued) → Thrombocytosis (continued) | Trombocitosi di Camus (continua) → Trombocitosi (continua) |
| 265 | 659 | 1416 | 1 | and Noise Phobias (continued) → Thunderstorm and Noise Phobias (continued) | e fobie da rumore (continua) → Fobie da temporali e da rumore (continua) |
| 266 | 670 | 1442 | 1 | Amie Koenig Tularemia (continued) → Tularemia (continued) | Amie Koenig Tularemia (continua) → Tularemia (continua) |
| 267 | 671 | 1444 | 1 | Pulling, Chasing, Stealing—Dogs (continued) → Unruly Behaviors: Jumping, Pulling, Chasing… | Tirare, inseguire, rubare: cani (continua) → Comportamenti indisciplinati: saltare, tira… |
| 268 | 672 | 1446 | 1 | Foster Ureterolithiasis (continued) → Ureterolithiasis (continued) | Foster ureterolitiasi (continua) → Ureterilitiasi (continua) |
| 269 | 681 | 1464 | 1 | Urolithiasis, Pseudo (Dried Blood, Ossified… → Urolithiasis, Struvite—Dogs (continued) | Urolitiasi, pseudo (sangue essiccato, mater… → Urolitiasi, Struvite-Cani (continua) |
| 270 | 682 | 1466 | 1 | online Urolithiasis, Urate (continued) → Urolithiasis, Urate (continued) | online Urolitiasi, Urate (continua) → Urolitiasi, Urate (continua) |
| 271 | 686 | 1474 | 1 | Uveodermatologic Syndrome (VKH) → Vaginal Discharge (continued) | Sindrome uveodermatologica (VKH) → Secrezione vaginale (continua) |
| 272 | 689 | 1480 | 1 | Vaginal Tumors → Vaginitis (continued) | Tumori vaginali → Vaginite (continua) |
| 273 | 692 | 1488 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Fibrillation (continued) | Aritmie ventricolari e morte improvvisa nei… → Fibrillazione ventricolare (continua) |
| 274 | 693 | 1490 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Pre-Excitation and Wolff–Parkin… | Aritmie ventricolari e morte improvvisa nei… → Preeccitazione ventricolare e sindrome di W… |
| 275 | 694 | 1492 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Premature Complexes (continued) | Aritmie ventricolari e morte improvvisa nei… → Complessi ventricolari prematuri (continua) |
| 276 | 695 | 1494 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Septal Defect (continued) | Aritmie ventricolari e morte improvvisa nei… → Difetto del setto ventricolare (continua) |
| 277 | 696 | 1496 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Standstill (Asystole) (continue… | Aritmie ventricolari e morte improvvisa nei… → Arresto ventricolare (asistolia) (continua) |
| 278 | 697 | 1498 | 1 | Ventricular Arrhythmias and Sudden Death in… → Ventricular Tachycardia (continued) | Aritmie ventricolari e morte improvvisa nei… → Tachicardia ventricolare (continua) |
| 279 | 698 | 1500 | 3 | online Ventricular Tachycardia (continued) → Ventricular Tachycardia (continued) | online Tachicardia ventricolare (continua) → Tachicardia ventricolare (continua) |
| 280 | 703 | 1510 | 2 | online Vomiting, Chronic (continued) → Vomiting, Chronic (continued) | online Vomito cronico (continua) → Vomito cronico (continua) |
| 281 | 704 | 1512 | 1 | Vomiting, Chronic → Von Willebrand Disease (continued) | Vomito cronico → Malattia di Von Willebrand (continua) |
| 282 | 705 | 1514 | 1 | Vomiting, Chronic → Weight Loss and Cachexia (continued) | Vomito cronico → Perdita di peso e cachessia (continua) |

## Note

- I titoli sono estratti dal testo della pagina PDF (pageNumber) e, se assenti, da pagine precedenti.
- Per pagine che rappresentano una continuazione, aggiungo '(continued)' / '(continua)'.
