# Verifica importazione (campione)

- Data: 2026-03-11T15:30:43Z
- PDF pages: `Blackwells-Five-Minute-Veterinary-Consult-Canine-and-Feline-7th-Edition.json` (pagine: **1730**)
- DB: `veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full.json` (formato: **it**) (voci: **708**)

## Integrità

- PageNumber mancanti nel PDF: **0**
- Duplicati page_number nel DB: **0**
- Pagine con testo vuoto (tra le voci): **0**
- Full_text ≠ PDF text (token-set): **0**

## Sezioni (estrazione)

- Voci con solo TESTO_COMPLETO/full_text: **2**

## Titoli / tipo contenuto

- Titoli sospetti (contengono 'Blackwell/Five-Minute/Consult'): **0**
- Nota: questi titoli possono derivare da front-matter/appendici oppure da regex di estrazione titolo non robusta.

- content_type nel DB:
  - disease: 708

- content_type inferito dal testo (euristica):
  - disease: 708

- Mismatch DB vs inferito (campione, max 20): **0**

## Campione voci

| Pag. | Titolo (clamp) | DB tipo | OK heading sezioni | OK testo (token-set) | # sezioni |
|---:|---|---|---:|---:|---:|
| 84 | Aborto spontaneo (interruzione precoce della gravidanza) - Gatti | orig: Aborti… | disease | ✅ | ✅ | 18 |
| 86 | Aborto spontaneo (interruzione precoce della gravidanza) - Cani | orig: Abortio… | disease | ✅ | ✅ | 13 |
| 88 | Aborto, interruzione della gravidanza | orig: Abortion, Termination of Pregnancy | disease | ✅ | ✅ | 23 |
| 90 | Ascesso | orig: Abscessation | disease | ❌ | ✅ | 15 |
| 92 | Tossicosi da paracetamolo (APAP). | orig: Acetaminophen (APAP) Toxicosis | disease | ✅ | ✅ | 21 |
| 94 | Acidosi Metabolica | orig: Acidosis, Metabolic | disease | ✅ | ✅ | 10 |
| 96 | Acne: gatti | orig: Acne—Cats | disease | ✅ | ✅ | 17 |
| 98 | Dermatite da leccamento acrale | orig: Acral Lick Dermatitis | disease | ❌ | ✅ | 19 |
| 100 | Addome acuto | orig: Acute Abdomen | disease | ✅ | ✅ | 9 |
| 102 | Addome acuto | orig: Acute Abdomen | disease | ✅ | ✅ | 9 |
| 104 | RISULTATI PATOLOGICI Dipende dall'eziologia sottostante. | orig: PATHOLOGIC FIN… | disease | ❌ | ✅ | 18 |
| 106 | Danno renale acuto | orig: Acute Kidney Injury | disease | ✅ | ✅ | 11 |
| 108 | Sindrome da distress respiratorio acuto | orig: Acute Respiratory Distress Synd… | disease | ✅ | ✅ | 12 |
| 110 | Vomito acuto | orig: Acute Vomiting | disease | ✅ | ✅ | 18 |
| 112 | Adenocarcinoma del sacco anale | orig: Adenocarcinoma, Anal Sac | disease | ✅ | ✅ | 6 |
| 114 | Adenocarcinoma nasale | orig: Adenocarcinoma, Nasal | disease | ✅ | ✅ | 18 |
| 116 | Adenocarcinoma, Pancreas | disease | ✅ | ✅ | 17 |
| 118 | Adenocarcinoma renale | orig: Adenocarcinoma, Renal | disease | ✅ | ✅ | 19 |
| 120 | Adenocarcinoma della pelle (ghiandole sudoripare, sebacee) | orig: Adenocarcino… | disease | ✅ | ✅ | 17 |
| 122 | Adenocarcinoma della tiroide: cani | orig: Adenocarcinoma, Thyroid—Dogs | disease | ✅ | ✅ | 18 |
| 124 | Aggressione: tra cani in casa | orig: Aggression—Between Dogs in the Household | disease | ✅ | ✅ | 13 |
| 126 | Aggressione verso persone sconosciute e cani sconosciuti: cani | orig: Aggressi… | disease | ✅ | ✅ | 12 |
| 128 | Aggressione verso i bambini: cani | orig: Aggression Toward Children—Dogs | disease | ✅ | ✅ | 18 |
| 130 | Aggressione verso persone familiari: cani | orig: Aggression Toward Familiar Pe… | disease | ✅ | ✅ | 11 |
| 132 | Aggressione verso gli esseri umani: gatti | orig: Aggression Toward Humans—Cats | disease | ✅ | ✅ | 9 |
| 134 | Aggressione, protezione del cibo e delle risorse: cani | orig: Aggression, Food… | disease | ✅ | ✅ | 9 |
| 136 | Aggressione, aggressione intergatto | orig: Aggression, Intercat Aggression | disease | ✅ | ✅ | 9 |
| 138 | Aggressività, Panoramica: Gatti | orig: Aggression, Overview—Cats | disease | ✅ | ✅ | 6 |
| 140 | Aggressività, Panoramica: Cani | orig: Aggression, Overview—Dogs | disease | ✅ | ✅ | 7 |
| 142 | Aggressività, Panoramica: Cani | orig: Aggression, Overview—Dogs | disease | ✅ | ✅ | 8 |
| 144 | Iperfosfatasemia alcalina nei cani | orig: Alkaline Hyperphosphatasemia in Dogs | disease | ✅ | ✅ | 15 |
| 146 | Alcalosi metabolica | orig: Alkalosis, Metabolic | disease | ✅ | ✅ | 13 |
| 148 | Alopecia—Gatti | orig: Alopecia—Cats | disease | ❌ | ✅ | 14 |
| 150 | Alopecia—Cani | orig: Alopecia—Dogs | disease | ✅ | ✅ | 12 |
| 152 | Alopecia non infiammatoria: cani | orig: Alopecia, Noninflammatory—Dogs | disease | ✅ | ✅ | 12 |
| 154 | Anfetamine e tossicosi da farmaci ADD/ADHD | orig: Amphetamine and ADD/ADHD Med… | disease | ✅ | ✅ | 18 |
| 156 | Amiloidosi | orig: Amyloidosis | disease | ✅ | ✅ | 12 |
| 158 | Infezioni anaerobiche | orig: Anaerobic Infections | disease | ✅ | ✅ | 17 |
| 160 | Anafilassi | orig: Anaphylaxis | disease | ✅ | ✅ | 17 |
| 162 | Anemia da malattia renale cronica | orig: Anemia of Chronic Kidney Disease | disease | ❌ | ✅ | 15 |
| 164 | Anemia, aplastica | orig: Anemia, Aplastic | disease | ✅ | ✅ | 20 |
| 166 | Anemia immunomediata | orig: Anemia, Immune-Mediated | disease | ✅ | ✅ | 17 |
| 168 | Anemia, carenza di ferro | orig: Anemia, Iron-Deficiency | disease | ✅ | ✅ | 16 |
| 170 | Anemia, non rigenerativa | orig: Anemia, Nonregenerative | disease | ✅ | ✅ | 9 |
| 172 | Anemia, rigenerativa | orig: Anemia, Regenerative | disease | ✅ | ✅ | 8 |
| 174 | Anisocoria | disease | ✅ | ✅ | 14 |
| 176 | Anoressia | orig: Anorexia | disease | ✅ | ✅ | 16 |
| 178 | Deformità della crescita antibrachiale | orig: Antebrachial Growth Deformities | disease | ✅ | ✅ | 14 |
| 180 | Uveite anteriore: gatti | orig: Anterior Uveitis—Cats | disease | ✅ | ✅ | 15 |
| 182 | Uveite anteriore: cani | orig: Anterior Uveitis—Dogs | disease | ✅ | ✅ | 14 |
| 184 | Tossicosi da antidepressivi: SSRI e SNRI | orig: Antidepressant Toxicosis—SSRIs… | disease | ✅ | ✅ | 16 |
| 186 | Tossicosi antidepressiva – Triciclici | orig: Antidepressant Toxicosis—Tricyclic | disease | ✅ | ✅ | 22 |
| 188 | Stenosi aortica | orig: Aortic Stenosis | disease | ❌ | ✅ | 14 |
| 190 | Tromboembolia aortica | orig: Aortic Thromboembolism | disease | ❌ | ✅ | 14 |
| 192 | Tromboembolia aortica | orig: Aortic Thromboembolism | disease | ✅ | ✅ | 9 |
| 194 | Fistola artero-venosa e malformazione artero-venosa | orig: Arteriovenous Fistu… | disease | ✅ | ✅ | 17 |
| 196 | Malformazione artero-venosa del fegato | orig: Arteriovenous Malformation of th… | disease | ✅ | ✅ | 7 |
| 200 | Artrite, settico | orig: Arthritis, Septic | disease | ❌ | ✅ | 22 |
| 202 | Ascite | orig: Ascites | disease | ✅ | ✅ | 12 |
| 204 | Aspergillosi, invasiva disseminata | orig: Aspergillosis, Disseminated Invasive | disease | ✅ | ✅ | 10 |
| 206 | Aspergillosi nasale | orig: Aspergillosis, Nasal | disease | ✅ | ✅ | 21 |
| 208 | Tossicosi da aspirina | orig: Aspirin Toxicosis | disease | ✅ | ✅ | 17 |
| 210 | Asma, bronchite – Gatti | orig: Asthma, Bronchitis—Cats | disease | ❌ | ✅ | 10 |
| 212 | Atassia | orig: Ataxia | disease | ✅ | ✅ | 7 |
| 214 | Instabilità atlantoassiale | orig: Atlantoaxial Instability | disease | ✅ | ✅ | 9 |
| 216 | Dermatite atopica | orig: Atopic Dermatitis | disease | ❌ | ✅ | 19 |
| 218 | Fibrillazione atriale e flutter atriale | orig: Atrial Fibrillation and Atrial … | disease | ✅ | ✅ | 14 |
| 220 | Fibrillazione atriale e flutter atriale | orig: Atrial Fibrillation and Atrial … | disease | ✅ | ✅ | 7 |
| 222 | Complessi atriali prematuri | orig: Atrial Premature Complexes | disease | ✅ | ✅ | 12 |
| 224 | Arresto atriale | orig: Atrial Standstill | disease | ✅ | ✅ | 22 |
| 226 | Rottura della parete atriale | orig: Atrial Wall Tear | disease | ❌ | ✅ | 18 |
| 228 | Blocco atrioventricolare completo (terzo grado) | orig: Atrioventricular Block,… | disease | ✅ | ✅ | 17 |
| 230 | Blocco atrioventricolare di primo grado | orig: Atrioventricular Block, First D… | disease | ✅ | ✅ | 14 |
| 232 | Blocco atrioventricolare di secondo grado – Mobitz tipo I | orig: Atrioventricu… | disease | ✅ | ✅ | 17 |
| 234 | Blocco atrioventricolare di secondo grado – Mobitz tipo II | orig: Atrioventric… | disease | ✅ | ✅ | 12 |
| 236 | Displasia della valvola atrioventricolare | orig: Atrioventricular Valve Dyspla… | disease | ❌ | ✅ | 10 |
| 238 | Stenosi valvolare atrioventricolare | orig: Atrioventricular Valvular Stenosis | disease | ❌ | ✅ | 13 |
| 240 | Stenosi valvolare atrioventricolare | orig: Atrioventricular Valvular Stenosis | disease | ✅ | ✅ | 5 |
| 242 | Azotemia e Uremia | orig: Azotemia and Uremia | disease | ✅ | ✅ | 11 |
| 244 | Babesiosi | orig: Babesiosis | disease | ❌ | ✅ | 7 |
| 246 | Bartonellosi | orig: Bartonellosis | disease | ✅ | ✅ | 14 |
| 248 | Tossicosi da batteria | orig: Battery Toxicosis | disease | ✅ | ✅ | 14 |
| 250 | Iperplasia prostatica benigna | orig: Benign Prostatic Hyperplasia | disease | ✅ | ✅ | 18 |
| 252 | Tossicosi da benzodiazepine e altri aiuti per il sonno | orig: Benzodiazepine a… | disease | ✅ | ✅ | 11 |
| 254 | Tossicosi da inalatori beta-2 agonisti | orig: Beta-2 Agonist Inhaler Toxicosis | disease | ❌ | ✅ | 17 |
| 256 | Ostruzione del dotto biliare (extraepatico) | orig: Bile Duct Obstruction (Extr… | disease | ✅ | ✅ | 11 |
| 260 | Peritonite biliare | orig: Bile Peritonitis | disease | ✅ | ✅ | 5 |
| 262 | Blastomicosi | orig: Blastomycosis | disease | ✅ | ✅ | 19 |
| 264 | Blefarite | orig: Blepharitis | disease | ✅ | ✅ | 16 |
| 266 | Occhio cieco e silenzioso | orig: Blind Quiet Eye | disease | ✅ | ✅ | 14 |
| 268 | Reazioni trasfusionali di sangue | orig: Blood Transfusion Reactions | disease | ✅ | ✅ | 16 |
| 270 | Botulismo | orig: Botulism | disease | ✅ | ✅ | 18 |
| 272 | Sindrome delle vie aeree brachicefaliche | orig: Brachycephalic Airway Syndrome | disease | ✅ | ✅ | 14 |
| 274 | Lesione cerebrale | orig: Brain Injury | disease | ✅ | ✅ | 16 |
| 276 | Tumori al cervello | orig: Brain Tumors | disease | ✅ | ✅ | 14 |
| 278 | Allevamento, tempistica | orig: Breeding, Timing | disease | ✅ | ✅ | 14 |
| 280 | Bronchiectasie | orig: Bronchiectasis | disease | ❌ | ✅ | 19 |
| 282 | Bronchite cronica | orig: Bronchitis, Chronic | disease | ❌ | ✅ | 15 |
| 284 | Brucellosi | orig: Brucellosis | disease | ❌ | ✅ | 16 |
| 286 | Tossicosi da calcipotriene/calcipotriolo | orig: Calcipotriene/Calcipotriol Tox… | disease | ✅ | ✅ | 17 |
| 288 | Campilobatteriosi | orig: Campylobacteriosis | disease | ✅ | ✅ | 17 |
| 290 | Infezioni da coronavirus canino | orig: Canine Coronavirus Infections | disease | ❌ | ✅ | 17 |
| 292 | Mielopatia degenerativa del cane | orig: Canine Degenerative Myelopathy | disease | ✅ | ✅ | 13 |
| 294 | Cimurro canino | orig: Canine Distemper | disease | ❌ | ✅ | 13 |
| 296 | Diarrea infettiva canina | orig: Canine Infectious Diarrhea | disease | ✅ | ✅ | 11 |
| 298 | Malattia respiratoria infettiva del cane | orig: Canine Infectious Respiratory … | disease | ✅ | ✅ | 14 |
| 300 | Parvovirus canino | orig: Canine Parvovirus | disease | ❌ | ✅ | 15 |
| 302 | Ansia da viaggio in macchina: cani e gatti | orig: Car Ride Anxiety—Dogs and Ca… | disease | ✅ | ✅ | 17 |
| 304 | Ansia da viaggio in macchina: cani e gatti | orig: Car Ride Anxiety—Dogs and Ca… | disease | ❌ | ✅ | 3 |
| 306 | Carcinoide e sindrome carcinoide | orig: Carcinoid and Carcinoid Syndrome | disease | ✅ | ✅ | 15 |
| 308 | Cardiomiopatia, ventricolo destro aritmogeno - Gatti | orig: Cardiomyopathy, Ar… | disease | ❌ | ✅ | 18 |
| 310 | Cardiomiopatia, ventricolo destro aritmogeno: cani | orig: Cardiomyopathy, Arrh… | disease | ✅ | ✅ | 3 |
| 312 | Cardiomiopatia dilatativa – Gatti | orig: Cardiomyopathy, Dilated—Cats | disease | ✅ | ✅ | 9 |
| 314 | Cardiomiopatia Dilatativa: Cani | orig: Cardiomyopathy, Dilated—Dogs | disease | ❌ | ✅ | 13 |
| 316 | Cardiomiopatia dilatativa—Cani | orig: Cardiomyopathy, Dilated—Dogs | disease | ✅ | ✅ | 8 |
| 318 | Cardiomiopatia ipertrofica – Gatti | orig: Cardiomyopathy, Hypertrophic—Cats | disease | ❌ | ✅ | 12 |
| 320 | Cardiomiopatia ipertrofica: cani | orig: Cardiomyopathy, Hypertrophic—Dogs | disease | ❌ | ✅ | 16 |
| 322 | Cardiomiopatia, Nutrizionale | orig: Cardiomyopathy, Nutritional | disease | ❌ | ✅ | 10 |
| 324 | Cardiomiopatia restrittiva: gatti | orig: Cardiomyopathy, Restrictive—Cats | disease | ✅ | ✅ | 12 |
| 326 | Arresto cardiopolmonare | orig: Cardiopulmonary Arrest | disease | ✅ | ✅ | 8 |
| 328 | Cataratta | orig: Cataracts | disease | ✅ | ✅ | 7 |
| 330 | Ipoplasia cerebellare | orig: Cerebellar Hypoplasia | disease | ✅ | ✅ | 17 |
| 332 | Accidenti cerebrovascolari | orig: Cerebrovascular Accidents | disease | ✅ | ✅ | 8 |
| 334 | Spondilomielopatia cervicale (sindrome di Wobbler) | orig: Cervical Spondylomye… | disease | ✅ | ✅ | 13 |
| 336 | Malattia di Chagas (tripanosomiasi americana) | orig: Chagas Disease (American … | disease | ❌ | ✅ | 17 |
| 338 | Chemodectoma | disease | ✅ | ✅ | 17 |
| 340 | Clamidiosi: gatti | orig: Chlamydiosis—Cats | disease | ✅ | ✅ | 21 |
| 342 | Tossicosi da cioccolato | orig: Chocolate Toxicosis | disease | ❌ | ✅ | 20 |
| 344 | Sindrome da colangite/colangioepatite | orig: Cholangitis/Cholangiohepatitis Sy… | disease | ✅ | ✅ | 10 |
| 346 | Sindrome da colangite/colangioepatite | orig: Cholangitis/Cholangiohepatitis Sy… | disease | ✅ | ✅ | 7 |
| 348 | Colecistite e coledochite | orig: Cholecystitis and Choledochitis | disease | ✅ | ✅ | 7 |
| 350 | Colelitiasi | orig: Cholelithiasis | disease | ✅ | ✅ | 8 |
| 352 | Condrosarcoma, seni nasali e paranasali | orig: Chondrosarcoma, Nasal and Paran… | disease | ✅ | ✅ | 18 |
| 354 | Corioretinite | orig: Chorioretinitis | disease | ✅ | ✅ | 11 |
| 356 | Malattia renale cronica | orig: Chronic Kidney Disease | disease | ✅ | ✅ | 11 |
| 358 | Malattia renale cronica | orig: Chronic Kidney Disease | disease | ❌ | ✅ | 3 |
| 360 | Chilotorace | orig: Chylothorax | disease | ✅ | ✅ | 12 |
| 362 | Cirrosi e fibrosi del fegato | orig: Cirrhosis and Fibrosis of the Liver | disease | ✅ | ✅ | 12 |
| 364 | Disturbi degli artigli e delle pieghe | orig: Claw and Clawfold Disorders | disease | ❌ | ✅ | 13 |
| 366 | Enterotossicosi da clostridi | orig: Clostridial Enterotoxicosis | disease | ✅ | ✅ | 16 |
| 368 | Carenza del fattore della coagulazione | orig: Coagulation Factor Deficiency | disease | ✅ | ✅ | 11 |
| 370 | Coagulopatia della malattia epatica | orig: Coagulopathy of Liver Disease | disease | ✅ | ✅ | 14 |
| 372 | Carenza di cobalamina | orig: Cobalamin Deficiency | disease | ✅ | ✅ | 16 |
| 374 | Coccidioidomicosi | orig: Coccidioidomycosis | disease | ❌ | ✅ | 20 |
| 376 | Coccidiosi | orig: Coccidiosis | disease | ✅ | ✅ | 18 |
| 378 | Sindrome da disfunzione cognitiva | orig: Cognitive Dysfunction Syndrome | disease | ✅ | ✅ | 10 |
| 380 | Colibacillosi | orig: Colibacillosis | disease | ✅ | ✅ | 12 |
| 382 | Colite e proctite | orig: Colitis and Proctitis | disease | ❌ | ✅ | 14 |
| 384 | Colite e proctite | orig: Colitis and Proctitis | disease | ❌ | ✅ | 6 |
| 386 | Disturbi compulsivi: gatti | orig: Compulsive Disorders—Cats | disease | ✅ | ✅ | 18 |
| 388 | Disturbi compulsivi: cani | orig: Compulsive Disorders—Dogs | disease | ✅ | ✅ | 16 |
| 390 | Malattie renali congenite e dello sviluppo | orig: Congenital and Developmental… | disease | ✅ | ✅ | 13 |
| 392 | Anomalie oculari congenite | orig: Congenital Ocular Anomalies | disease | ✅ | ✅ | 7 |
| 394 | Anomalie oculari congenite | orig: Congenital Ocular Anomalies | disease | ❌ | ✅ | 2 |
| 396 | Malformazioni spinali e vertebrali congenite | orig: Congenital Spinal and Vert… | disease | ✅ | ✅ | 15 |
| 398 | Insufficienza cardiaca congestizia, lato sinistro | orig: Congestive Heart Fail… | disease | ✅ | ✅ | 9 |
| 400 | Insufficienza cardiaca congestizia, lato destro | orig: Congestive Heart Failur… | disease | ❌ | ✅ | 16 |
| 402 | Congiuntivite – Gatti | orig: Conjunctivitis—Cats | disease | ✅ | ✅ | 10 |
| 404 | Congiuntivite: cani | orig: Conjunctivitis—Dogs | disease | ✅ | ✅ | 12 |
| 406 | Costipazione e ostinazione | orig: Constipation and Obstipation | disease | ✅ | ✅ | 15 |
| 408 | Paralisi del Coonhound (poliradicoloneurite acuta) | orig: Coonhound Paralysis … | disease | ✅ | ✅ | 14 |
| 410 | Epatopatia associata al rame | orig: Copper Associated Hepatopathy | disease | ✅ | ✅ | 8 |
| 412 | Epatopatia associata al rame | orig: Copper Associated Hepatopathy | disease | ✅ | ✅ | 7 |
| 414 | Coprofagia e Pica | orig: Coprophagia and Pica | disease | ✅ | ✅ | 12 |
| 416 | Lacerazioni corneali e sclerali | orig: Corneal and Scleral Lacerations | disease | ✅ | ✅ | 18 |
| 418 | Opacità corneali: degenerazioni e infiltrati | orig: Corneal Opacities—Degenera… | disease | ✅ | ✅ | 17 |
| 420 | Sequestro corneale: gatti | orig: Corneal Sequestrum—Cats | disease | ✅ | ✅ | 15 |
| 422 | Tosse | orig: Cough | disease | ✅ | ✅ | 10 |
| 424 | Malattia Del Legamento Crociato, Craniale | orig: Cruciate Ligament Disease, Cr… | disease | ✅ | ✅ | 18 |
| 426 | Criptococcosi | orig: Cryptococcosis | disease | ✅ | ✅ | 15 |
| 428 | Criptorchidismo | orig: Cryptorchidism | disease | ✅ | ✅ | 15 |
| 430 | Cristalluria | orig: Crystalluria | disease | ✅ | ✅ | 8 |
| 432 | Eruzioni cutanee da farmaci | orig: Cutaneous Drug Eruptions | disease | ✅ | ✅ | 18 |
| 434 | Cianosi | orig: Cyanosis | disease | ✅ | ✅ | 7 |
| 436 | Emopoiesi ciclica | orig: Cyclic Hematopoiesis | disease | ✅ | ✅ | 16 |
| 438 | Citauxzoonosi | orig: Cytauxzoonosis | disease | ✅ | ✅ | 19 |
| 440 | Sordità | orig: Deafness | disease | ✅ | ✅ | 7 |
| 442 | Micosi cutanee profonde | orig: Deep Cutaneous Mycoses | disease | ✅ | ✅ | 12 |
| 444 | Demodicosi | orig: Demodicosis | disease | ❌ | ✅ | 17 |
| 446 | Carie dentale | orig: Dental Caries | disease | ❌ | ✅ | 10 |
| 448 | Cisti dentigera | orig: Dentigerous Cyst | disease | ✅ | ✅ | 16 |
| 450 | Dermatomiosite | orig: Dermatomyositis | disease | ✅ | ✅ | 11 |
| 452 | Dermatofitosi | orig: Dermatophytosis | disease | ✅ | ✅ | 13 |
| 454 | Dermatosi, disturbi depigmentanti | orig: Dermatoses, Depigmenting Disorders | disease | ❌ | ✅ | 9 |
| 456 | Dermatosi erosive o ulcerative | orig: Dermatoses, Erosive or Ulcerative | disease | ❌ | ✅ | 11 |
| 458 | Dermatosi, esfoliativa | orig: Dermatoses, Exfoliative | disease | ❌ | ✅ | 12 |
| 460 | Dermatosi, Neoplastiche | orig: Dermatoses, Neoplastic | disease | ✅ | ✅ | 9 |
| 462 | Dermatosi papulonodulari | orig: Dermatoses, Papulonodular | disease | ❌ | ✅ | 23 |
| 464 | Dermatosi, nodulari/granulomatose sterili | orig: Dermatoses, Sterile Nodular/G… | disease | ❌ | ✅ | 18 |
| 466 | Dermatosi indotte dal sole | orig: Dermatoses, Sun-Induced | disease | ❌ | ✅ | 14 |
| 468 | Dermatosi vescicolopustolose | orig: Dermatoses, Vesiculopustular | disease | ❌ | ✅ | 11 |
| 470 | Comportamento distruttivo e di graffio: gatti | orig: Destructive and Scratchin… | disease | ✅ | ✅ | 17 |
| 472 | Comportamento distruttivo: cani | orig: Destructive Behavior—Dogs | disease | ✅ | ✅ | 13 |
| 474 | Diabete insipido | orig: Diabetes Insipidus | disease | ❌ | ✅ | 3 |
| 476 | Diabete Mellito Con Stato Iperglicemico Iperosmolare | orig: Diabetes Mellitus … | disease | ✅ | ✅ | 14 |
| 478 | Diabete mellito con chetoacidosi | orig: Diabetes Mellitus With Ketoacidosis | disease | ✅ | ✅ | 9 |
| 480 | Diabete mellito senza complicazioni: gatti | orig: Diabetes Mellitus Without Co… | disease | ✅ | ✅ | 8 |
| 482 | Diabete mellito senza complicazioni: cani | orig: Diabetes Mellitus Without Com… | disease | ✅ | ✅ | 9 |
| 484 | Diarrea, reattiva agli antibiotici | orig: Diarrhea, Antibiotic Responsive | disease | ✅ | ✅ | 17 |
| 486 | Diarrea cronica - Gatti | orig: Diarrhea, Chronic—Cats | disease | ✅ | ✅ | 18 |
| 488 | Diarrea cronica—Cani | orig: Diarrhea, Chronic—Dogs | disease | ✅ | ✅ | 18 |
| 490 | Colle diisocianiche | orig: Diisocyanate Glues | disease | ✅ | ✅ | 16 |
| 492 | Dente/Denti scoloriti | orig: Discolored Tooth/Teeth | disease | ❌ | ✅ | 19 |
| 494 | Discospondilite | orig: Discospondylitis | disease | ✅ | ✅ | 11 |
| 496 | Coagulazione intravascolare disseminata | orig: Disseminated Intravascular Coag… | disease | ✅ | ✅ | 15 |
| 498 | Malformazione della placca duttale (fibrosi epatica congenita) | orig: Ductal P… | disease | ❌ | ✅ | 10 |
| 500 | Malformazione della placca duttale (fibrosi epatica congenita) | orig: Ductal P… | disease | ✅ | ✅ | 7 |
| 502 | Dischezia ed ematochezia | orig: Dyschezia and Hematochezia | disease | ✅ | ✅ | 17 |
| 504 | Disfagia | orig: Dysphagia | disease | ✅ | ✅ | 8 |
| 506 | Disfagia | orig: Dysphagia | disease | ❌ | ✅ | 3 |
| 508 | Dispnea e distress respiratorio | orig: Dyspnea and Respiratory Distress | disease | ✅ | ✅ | 8 |
| 510 | Distocia | orig: Dystocia | disease | ✅ | ✅ | 12 |
| 512 | Disuria, Pollachiuria e Stranguria | orig: Dysuria, Pollakiuria, and Stranguria | disease | ✅ | ✅ | 9 |
| 514 | Acari dell'orecchio | orig: Ear Mites | disease | ✅ | ✅ | 15 |
| 516 | Uretere ectopico | orig: Ectopic Ureter | disease | ✅ | ✅ | 15 |
| 518 | Ehrlichiosi e anaplasmosi | orig: Ehrlichiosis and Anaplasmosis | disease | ❌ | ✅ | 11 |
| 520 | Displasia del gomito | orig: Elbow Dysplasia | disease | ✅ | ✅ | 14 |
| 522 | Lesioni al cavo elettrico | orig: Electric Cord Injury | disease | ✅ | ✅ | 17 |
| 524 | Encefalite | orig: Encephalitis | disease | ✅ | ✅ | 13 |
| 526 | Encefalite secondaria a migrazione parassitaria | orig: Encephalitis Secondary … | disease | ✅ | ✅ | 17 |
| 528 | Endocardite Infettiva | orig: Endocarditis, Infective | disease | ✅ | ✅ | 11 |
| 530 | Malattie endomiocardiche: gatti | orig: Endomyocardial Diseases—Cats | disease | ✅ | ✅ | 6 |
| 532 | Eosinofilia | orig: Eosinophilia | disease | ✅ | ✅ | 16 |
| 534 | Complesso del granuloma eosinofilo | orig: Eosinophilic Granuloma Complex | disease | ✅ | ✅ | 8 |
| 536 | Epilessia genetica (idiopatica): cani | orig: Epilepsy, Genetic (Idiopathic)—Do… | disease | ✅ | ✅ | 20 |
| 538 | Epifora | orig: Epiphora | disease | ✅ | ✅ | 13 |
| 540 | Episclerite | orig: Episcleritis | disease | ✅ | ✅ | 16 |
| 542 | Epistassi | orig: Epistaxis | disease | ✅ | ✅ | 13 |
| 544 | Eritrocitosi | orig: Erythrocytosis | disease | ❌ | ✅ | 16 |
| 546 | Diverticoli esofagei | orig: Esophageal Diverticula | disease | ✅ | ✅ | 17 |
| 548 | Corpi estranei esofagei | orig: Esophageal Foreign Bodies | disease | ✅ | ✅ | 8 |
| 550 | Stenosi esofagea | orig: Esophageal Stricture | disease | ✅ | ✅ | 10 |
| 552 | Esofagite | orig: Esophagitis | disease | ✅ | ✅ | 11 |
| 554 | Tossicosi da oli essenziali | orig: Essential Oils Toxicosis | disease | ✅ | ✅ | 19 |
| 556 | Tossicosi da glicole etilenico | orig: Ethylene Glycol Toxicosis | disease | ✅ | ✅ | 13 |
| 558 | Vocalizzazione eccessiva e risvegli notturni: cani e gatti | orig: Excessive Vo… | disease | ✅ | ✅ | 20 |
| 560 | Debolezza/collasso indotto dall'esercizio fisico nei Labrador Retriever | orig:… | disease | ✅ | ✅ | 8 |
| 562 | Insufficienza pancreatica esocrina | orig: Exocrine Pancreatic Insufficiency | disease | ✅ | ✅ | 19 |
| 564 | Disturbi delle ciglia (trichiasi/distichiasi/ciglia ectopiche) | orig: Eyelash … | disease | ✅ | ✅ | 16 |
| 566 | Paresi e paralisi dei nervi facciali | orig: Facial Nerve Paresis and Paralysis | disease | ✅ | ✅ | 16 |
| 568 | Falsa gravidanza | orig: False Pregnancy | disease | ✅ | ✅ | 9 |
| 570 | Febbre familiare di Shar-Pei | orig: Familial Shar-Pei Fever | disease | ✅ | ✅ | 13 |
| 572 | Paura e aggressività nelle visite veterinarie: gatti | orig: Fear and Aggressio… | disease | ✅ | ✅ | 15 |
| 574 | Paura e aggressività nelle visite veterinarie: cani | orig: Fear and Aggression… | disease | ✅ | ✅ | 15 |
| 576 | Paure, fobie e ansie: gatti | orig: Fears, Phobias, and Anxieties—Cats | disease | ✅ | ✅ | 16 |
| 578 | Paure, fobie e ansie: cani | orig: Fears, Phobias, and Anxieties—Dogs | disease | ✅ | ✅ | 15 |
| 580 | Osteite alveolare felina | orig: Feline Alveolar Osteitis | disease | ❌ | ✅ | 17 |
| 582 | Infezione da Calicivirus felino | orig: Feline Calicivirus Infection | disease | ❌ | ✅ | 12 |
| 584 | Infezione da herpesvirus felino | orig: Feline Herpesvirus Infection | disease | ❌ | ✅ | 11 |
| 586 | Malattia idiopatica delle basse vie urinarie feline | orig: Feline Idiopathic L… | disease | ✅ | ✅ | 17 |
| 588 | Infezione da virus dell’immunodeficienza felina (FIV). | orig: Feline Immunodef… | disease | ✅ | ✅ | 15 |
| 590 | Diarrea infettiva felina | orig: Feline Infectious Diarrhea | disease | ✅ | ✅ | 14 |
| 592 | Peritonite Infettiva Felina (FIP) | orig: Feline Infectious Peritonitis (FIP) | disease | ✅ | ✅ | 15 |
| 594 | Encefalopatia ischemica felina | orig: Feline Ischemic Encephalopathy | disease | ✅ | ✅ | 16 |
| 596 | Infezione da virus della leucemia felina (FeLV). | orig: Feline Leukemia Virus … | disease | ❌ | ✅ | 15 |
| 598 | Panleucopenia felina | orig: Feline Panleukopenia | disease | ❌ | ✅ | 16 |
| 600 | Alopecia paraneoplastica felina | orig: Feline Paraneoplastic Alopecia | disease | ❌ | ✅ | 17 |
| 604 | Riassorbimento dei denti felini (riassorbimento odontoclastico) | orig: Feline … | disease | ❌ | ✅ | 13 |
| 606 | Infezioni respiratorie feline (superiori). | orig: Feline (Upper) Respiratory I… | disease | ✅ | ✅ | 14 |
| 608 | Febbre | orig: Fever | disease | ❌ | ✅ | 11 |
| 610 | Diarrea dell'intestino crasso sensibile alle fibre | orig: Fiber-Responsive Lar… | disease | ❌ | ✅ | 13 |
| 612 | Mielopatia embolica fibrocartilaginea | orig: Fibrocartilaginous Embolic Myelop… | disease | ✅ | ✅ | 19 |
| 614 | Fibrosarcoma, osso | orig: Fibrosarcoma, Bone | disease | ✅ | ✅ | 17 |
| 616 | Fibrosarcoma, seno nasale e paranasale | orig: Fibrosarcoma, Nasal and Paranasa… | disease | ✅ | ✅ | 16 |
| 618 | Flatulenza | orig: Flatulence | disease | ✅ | ✅ | 14 |
| 620 | Ipersensibilità al morso delle pulci e controllo delle pulci | orig: Flea Bite … | disease | ✅ | ✅ | 19 |
| 622 | Reazioni alimentari, dermatologiche | orig: Food Reactions, Dermatologic | disease | ❌ | ✅ | 15 |
| 624 | Reazioni alimentari (gastrointestinali), avverse | orig: Food Reactions (Gastro… | disease | ❌ | ✅ | 16 |
| 626 | Mucocele della cistifellea | orig: Gallbladder Mucocele | disease | ✅ | ✅ | 11 |
| 628 | Dilatazione gastrica e sindrome del volvolo | orig: Gastric Dilation and Volvul… | disease | ❌ | ✅ | 18 |
| 630 | Disturbi della motilità gastrica | orig: Gastric Motility Disorders | disease | ❌ | ✅ | 16 |
| 632 | Gastrite cronica | orig: Gastritis, Chronic | disease | ❌ | ✅ | 21 |
| 634 | Ulcerazione/erosione gastroduodenale | orig: Gastroduodenal Ulceration/Erosion | disease | ✅ | ✅ | 14 |
| 636 | Gastroenterite, sindrome da diarrea emorragica acuta | orig: Gastroenteritis, A… | disease | ❌ | ✅ | 17 |
| 638 | Gastroenterite eosinofila | orig: Gastroenteritis, Eosinophilic | disease | ❌ | ✅ | 20 |
| 640 | Reflusso gastroesofageo | orig: Gastroesophageal Reflux | disease | ❌ | ✅ | 21 |
| 642 | Ostruzione gastrointestinale | orig: Gastrointestinal Obstruction | disease | ❌ | ✅ | 17 |
| 644 | Giardiasi | orig: Giardiasis | disease | ✅ | ✅ | 16 |
| 646 | Glaucoma | disease | ✅ | ✅ | 13 |
| 648 | Glomerulonefrite | orig: Glomerulonephritis | disease | ✅ | ✅ | 16 |
| 650 | Glucagonoma | disease | ✅ | ✅ | 13 |
| 652 | Glicosuria | orig: Glucosuria | disease | ✅ | ✅ | 8 |
| 654 | Enteropatia da glutine nei setter irlandesi | orig: Gluten Enteropathy in Irish… | disease | ❌ | ✅ | 18 |
| 656 | Epatopatia vacuolare di tipo glicogeno | orig: Glycogen-Type Vacuolar Hepatopat… | disease | ✅ | ✅ | 10 |
| 658 | Epatopatia vacuolare di tipo glicogeno | orig: Glycogen-Type Vacuolar Hepatopat… | disease | ✅ | ✅ | 4 |
| 660 | Tumori del follicolo pilifero | orig: Hair Follicle Tumors | disease | ✅ | ✅ | 15 |
| 662 | Alitosi | orig: Halitosis | disease | ✅ | ✅ | 3 |
| 664 | Pressatura della testa | orig: Head Pressing | disease | ✅ | ✅ | 13 |
| 666 | Inclinazione della testa in linea | orig: Head Tilt | disease | ✅ | ✅ | 9 |
| 668 | Filariosi cardiopolmonare: gatti | orig: Heartworm Disease—Cats | disease | ✅ | ✅ | 17 |
| 670 | Filariosi cardiopolmonare: cani | orig: Heartworm Disease—Dogs | disease | ❌ | ✅ | 11 |
| 672 | Colpo di calore e ipertermia | orig: Heat Stroke and Hyperthermia | disease | ✅ | ✅ | 13 |
| 674 | Helicobacter spp. | disease | ✅ | ✅ | 11 |
| 676 | Emangiosarcoma, osso | orig: Hemangiosarcoma, Bone | disease | ✅ | ✅ | 18 |
| 678 | Emangiosarcoma, pelle | orig: Hemangiosarcoma, Skin | disease | ✅ | ✅ | 14 |
| 680 | Emangiosarcoma, Milza e Fegato | orig: Hemangiosarcoma, Spleen and Liver | disease | ✅ | ✅ | 22 |
| 682 | Ematemesi | orig: Hematemesis | disease | ✅ | ✅ | 16 |
| 684 | Ematuria | orig: Hematuria | disease | ✅ | ✅ | 21 |
| 686 | Emoglobinuria e mioglobinuria | orig: Hemoglobinuria and Myoglobinuria | disease | ✅ | ✅ | 10 |
| 688 | Emotorace | orig: Hemothorax | disease | ✅ | ✅ | 18 |
| 690 | Micoplasmosi emotropica | orig: Hemotropic Mycoplasmosis | disease | ✅ | ✅ | 2 |
| 692 | Amiloide epatica | orig: Hepatic Amyloid | disease | ✅ | ✅ | 6 |
| 694 | Encefalopatia epatica | orig: Hepatic Encephalopathy | disease | ✅ | ✅ | 12 |
| 696 | Insufficienza epatica acuta | orig: Hepatic Failure, Acute | disease | ✅ | ✅ | 12 |
| 698 | Insufficienza epatica acuta | orig: Hepatic Failure, Acute | disease | ✅ | ✅ | 9 |
| 700 | Lipidosi epatica | orig: Hepatic Lipidosis | disease | ✅ | ✅ | 10 |
| 702 | Iperplasia nodulare epatica e iperplasia displastica | orig: Hepatic Nodular Hy… | disease | ✅ | ✅ | 11 |
| 704 | Epatite cronica | orig: Hepatitis, Chronic | disease | ✅ | ✅ | 9 |
| 706 | Epatite cronica | orig: Hepatitis, Chronic | disease | ✅ | ✅ | 5 |
| 708 | Epatite granulomatosa | orig: Hepatitis, Granulomatous | disease | ❌ | ✅ | 12 |
| 710 | Epatite canina infettiva (virale). | orig: Hepatitis, Infectious (Viral) Canine | disease | ✅ | ✅ | 13 |
| 712 | Epatite, suppurativa e ascesso epatico | orig: Hepatitis, Suppurative and Hepat… | disease | ❌ | ✅ | 13 |
| 714 | Adenoma epatocellulare | orig: Hepatocellular Adenoma | disease | ✅ | ✅ | 18 |
| 716 | Sindrome epatocutanea | orig: Hepatocutaneous Syndrome | disease | ✅ | ✅ | 11 |
| 718 | Epatomegalia | orig: Hepatomegaly | disease | ✅ | ✅ | 8 |
| 720 | 1| DDC | orig: 1 | DDC | disease | ✅ | ✅ | 12 |
| 722 | Displasia microvascolare epatoportale | orig: Hepatoportal Microvascular Dyspla… | disease | ✅ | ✅ | 6 |
| 724 | Terapie epatosupportive | orig: Hepatosupportive Therapies | disease | ✅ | ✅ | 6 |
| 726 | Epatotossine | orig: Hepatotoxins | disease | ✅ | ✅ | 16 |
| 728 | Ernia iatale | orig: Hiatal Hernia | disease | ✅ | ✅ | 16 |
| 730 | Displasia dell'anca | orig: Hip Dysplasia | disease | ✅ | ✅ | 9 |
| 732 | Malattie istiocitiche: cani e gatti | orig: Histiocytic Diseases—Dogs and Cats | disease | ✅ | ✅ | 9 |
| 734 | Istiocitosi cutanea | orig: Histiocytosis, Cutaneous | disease | ✅ | ✅ | 12 |
| 736 | Istoplasmosi | orig: Histoplasmosis | disease | ✅ | ✅ | 13 |
| 738 | La sindrome di Horner | orig: Horner’s Syndrome | disease | ✅ | ✅ | 16 |
| 740 | Sporcare la casa: gatti | orig: Housesoiling—Cats | disease | ✅ | ✅ | 11 |
| 742 | Sporcare la casa: gatti | orig: Housesoiling—Cats | disease | ❌ | ✅ | 3 |
| 744 | Sporcare la casa: cani | orig: Housesoiling—Dogs | disease | ✅ | ✅ | 11 |
| 746 | Idrocefalo | orig: Hydrocephalus | disease | ✅ | ✅ | 13 |
| 748 | Idronefrosi | orig: Hydronephrosis | disease | ✅ | ✅ | 7 |
| 750 | Iperadrenocorticismo (sindrome di Cushing) – Cani | orig: Hyperadrenocorticism … | disease | ❌ | ✅ | 12 |
| 752 | Iperadrenocorticismo (sindrome di Cushing) – Cani | orig: Hyperadrenocorticism … | disease | ✅ | ✅ | 2 |
| 754 | Ipercalcemia | orig: Hypercalcemia | disease | ✅ | ✅ | 10 |
| 756 | Ipercapnia | orig: Hypercapnia | disease | ✅ | ✅ | 12 |
| 758 | Ipercloremia | orig: Hyperchloremia | disease | ✅ | ✅ | 18 |
| 760 | Sindrome ipereosinofila (HES) | orig: Hypereosinophilic Syndrome (HES) | disease | ✅ | ✅ | 18 |
| 764 | Iperglicemia | orig: Hyperglycemia | disease | ✅ | ✅ | 16 |
| 766 | Iperkaliemia | orig: Hyperkalemia | disease | ✅ | ✅ | 7 |
| 768 | Iperlipidemia | orig: Hyperlipidemia | disease | ✅ | ✅ | 7 |
| 770 | Ipermagnesiemia | orig: Hypermagnesemia | disease | ✅ | ✅ | 15 |
| 772 | Ipermetria e dismetria | orig: Hypermetria and Dysmetria | disease | ✅ | ✅ | 11 |
| 774 | Iperosmolarità | orig: Hyperosmolarity | disease | ✅ | ✅ | 12 |
| 776 | Iperparatiroidismo | orig: Hyperparathyroidism | disease | ✅ | ✅ | 16 |
| 778 | Iperparatiroidismo renale secondario | orig: Hyperparathyroidism, Renal Seconda… | disease | ❌ | ✅ | 17 |
| 780 | Iperfosfatemia | orig: Hyperphosphatemia | disease | ✅ | ✅ | 16 |
| 782 | Ipersomatotropismo/Acromegalia nei gatti | orig: Hypersomatotropism/Acromegaly … | disease | ❌ | ✅ | 14 |
| 784 | Ipertensione, Portale | orig: Hypertension, Portal | disease | ❌ | ✅ | 8 |
| 786 | Ipertensione polmonare | orig: Hypertension, Pulmonary | disease | ❌ | ✅ | 15 |
| 788 | Ipertensione arteriosa sistemica | orig: Hypertension, Systemic Arterial | disease | ❌ | ✅ | 14 |
| 790 | Ipertensione arteriosa sistemica | orig: Hypertension, Systemic Arterial | disease | ✅ | ✅ | 5 |
| 792 | Ipertiroidismo | orig: Hyperthyroidism | disease | ✅ | ✅ | 8 |
| 794 | Osteodistrofia ipertrofica | orig: Hypertrophic Osteodystrophy | disease | ✅ | ✅ | 15 |
| 796 | Gastropatia ipertrofica del piloro, cronica | orig: Hypertrophic Pyloric Gastro… | disease | ✅ | ✅ | 21 |
| 798 | Sindrome da iperviscosità | orig: Hyperviscosity Syndrome | disease | ❌ | ✅ | 19 |
| 800 | Ifema | orig: Hyphema | disease | ✅ | ✅ | 16 |
| 802 | Ipoadrenocorticismo (morbo di Addison) | orig: Hypoadrenocorticism (Addison’s D… | disease | ✅ | ✅ | 9 |
| 804 | Ipoalbuminemia | orig: Hypoalbuminemia | disease | ✅ | ✅ | 13 |
| 806 | Ipocalcemia | orig: Hypocalcemia | disease | ✅ | ✅ | 9 |
| 808 | Ipocloremia | orig: Hypochloremia | disease | ✅ | ✅ | 26 |
| 810 | Ipoglicemia | orig: Hypoglycemia | disease | ✅ | ✅ | 9 |
| 812 | Ipokaliemia | orig: Hypokalemia | disease | ✅ | ✅ | 8 |
| 814 | Ipomagnesiemia | orig: Hypomagnesemia | disease | ✅ | ✅ | 14 |
| 816 | Iponatremia | orig: Hyponatremia | disease | ❌ | ✅ | 16 |
| 818 | Ipoparatiroidismo | orig: Hypoparathyroidism | disease | ✅ | ✅ | 19 |
| 820 | Ipoparatiroidismo | orig: Hypoparathyroidism | disease | ✅ | ✅ | 4 |
| 822 | Ipofosfatemia | orig: Hypophosphatemia | disease | ✅ | ✅ | 8 |
| 824 | Ipopione e riacutizzazione dei lipidi | orig: Hypopyon and Lipid Flare | disease | ✅ | ✅ | 16 |
| 826 | Ipostenuria | orig: Hyposthenuria | disease | ✅ | ✅ | 17 |
| 828 | Ipotermia | orig: Hypothermia | disease | ❌ | ✅ | 21 |
| 830 | Ipotiroidismo | orig: Hypothyroidism | disease | ✅ | ✅ | 5 |
| 832 | Ipossiemia | orig: Hypoxemia | disease | ✅ | ✅ | 12 |
| 834 | Ittero | orig: Icterus | disease | ✅ | ✅ | 9 |
| 836 | Ritmo idioventricolare | orig: Idioventricular Rhythm | disease | ✅ | ✅ | 27 |
| 838 | Ileo | orig: Ileus | disease | ✅ | ✅ | 11 |
| 840 | Tossicosi da droghe illecite/di club | orig: Illicit/Club Drug Toxicosis | disease | ✅ | ✅ | 16 |
| 842 | Disturbi da immunodeficienza primaria | orig: Immunodeficiency Disorders, Prima… | disease | ✅ | ✅ | 19 |
| 844 | Enteropatia immunoproliferativa dei Basenji | orig: Immunoproliferative Enterop… | disease | ❌ | ✅ | 18 |
| 846 | Incontinenza, Fecale | orig: Incontinence, Fecal | disease | ✅ | ✅ | 17 |
| 848 | Incontinenza urinaria | orig: Incontinence, Urinary | disease | ✅ | ✅ | 8 |
| 850 | Infertilità, Femmine—Cani | orig: Infertility, Female—Dogs | disease | ✅ | ✅ | 8 |
| 852 | Infertilità maschile-cani | orig: Infertility, Male—Dogs | disease | ✅ | ✅ | 14 |
| 854 | Malattia infiammatoria intestinale | orig: Inflammatory Bowel Disease | disease | ❌ | ✅ | 17 |
| 856 | Influenza | disease | ❌ | ✅ | 4 |
| 858 | Insulinoma | disease | ✅ | ✅ | 14 |
| 860 | Insulinoma | disease | ✅ | ✅ | 3 |
| 862 | Malattia del disco intervertebrale: gatti | orig: Intervertebral Disc Disease—C… | disease | ✅ | ✅ | 13 |
| 864 | Malattia del disco intervertebrale, cervicale | orig: Intervertebral Disc Disea… | disease | ❌ | ✅ | 15 |
| 866 | Malattia del disco intervertebrale, toracolombare | orig: Intervertebral Disc D… | disease | ✅ | ✅ | 10 |
| 868 | Malattia del disco intervertebrale, toracolombare | orig: Intervertebral Disc D… | disease | ✅ | ✅ | 7 |
| 870 | Intussuscezione | orig: Intussusception | disease | ✅ | ✅ | 16 |
| 872 | Atrofia dell'iride | orig: Iris Atrophy | disease | ✅ | ✅ | 16 |
| 874 | Tossicosi da ivermectina e altri lattoni macrociclici | orig: Ivermectin and Ot… | disease | ✅ | ✅ | 17 |
| 876 | Lussazioni articolari | orig: Joint Luxations | disease | ✅ | ✅ | 15 |
| 878 | Cheratite, non ulcerosa | orig: Keratitis, Nonulcerative | disease | ✅ | ✅ | 11 |
| 880 | Cheratite ulcerosa | orig: Keratitis, Ulcerative | disease | ✅ | ✅ | 13 |
| 882 | Cheratocongiuntivite secca | orig: Keratoconjunctivitis Sicca | disease | ✅ | ✅ | 13 |
| 884 | Problemi comportamentali del gattino | orig: Kitten Behavior Problems | disease | ✅ | ✅ | 5 |
| 886 | Socializzazione dei gattini e corsi per gattini | orig: Kitten Socialization an… | disease | ✅ | ✅ | 7 |
| 890 | Zoppia | orig: Lameness | disease | ✅ | ✅ | 14 |
| 892 | Perforazione laringea e tracheale | orig: Laryngeal and Tracheal Perforation | disease | ❌ | ✅ | 12 |
| 894 | Malattie della laringe | orig: Laryngeal Diseases | disease | ❌ | ✅ | 14 |
| 896 | Tossicosi da piombo | orig: Lead Toxicosis | disease | ✅ | ✅ | 17 |
| 898 | Blocco fascicolare anteriore sinistro | orig: Left Anterior Fascicular Block | disease | ✅ | ✅ | 29 |
| 900 | Blocco di branca sinistra | orig: Left Bundle Branch Block | disease | ✅ | ✅ | 30 |
| 902 | Malattia di Legg-Calvé-Perthes | orig: Legg–Calvé–Perthes Disease | disease | ✅ | ✅ | 20 |
| 904 | Leiomioma, Stomaco, Intestino Tenue e Crasso | orig: Leiomyoma, Stomach, Small … | disease | ❌ | ✅ | 18 |
| 906 | Leishmaniosi | orig: Leishmaniosis | disease | ✅ | ✅ | 17 |
| 908 | Leishmaniosi cutanea | orig: Leishmaniosis, Cutaneous | disease | ✅ | ✅ | 12 |
| 910 | Leptospirosi | orig: Leptospirosis | disease | ❌ | ✅ | 13 |
| 912 | Leucemia Linfocitica Cronica | orig: Leukemia, Chronic Lymphocytic | disease | ✅ | ✅ | 18 |
| 914 | Leucocitosi | orig: Leukocytosis | disease | ❌ | ✅ | 11 |
| 916 | Tossicosi del giglio | orig: Lily Toxicosis | disease | ✅ | ✅ | 17 |
| 918 | Infestazione da trematodi epatici | orig: Liver Fluke Infestation | disease | ✅ | ✅ | 9 |
| 920 | Infezione del tratto urinario inferiore, batterica | orig: Lower Urinary Tract … | disease | ✅ | ✅ | 15 |
| 922 | Infezione del tratto urinario inferiore, fungina | orig: Lower Urinary Tract In… | disease | ✅ | ✅ | 17 |
| 924 | Stenosi lombosacrale e sindrome della cauda equina | orig: Lumbosacral Stenosis… | disease | ❌ | ✅ | 11 |
| 926 | Lupus Eritematoso Cutaneo (Discoide) | orig: Lupus Erythematosus, Cutaneous (Di… | disease | ✅ | ✅ | 17 |
| 928 | Lupus Eritematoso Sistemico (LES) | orig: Lupus Erythematosus, Systemic (SLE) | disease | ✅ | ✅ | 14 |
| 930 | Borreliosi di Lyme | orig: Lyme Borreliosis | disease | ✅ | ✅ | 13 |
| 932 | Linfangectasia | orig: Lymphangiectasia | disease | ✅ | ✅ | 16 |
| 934 | Linfoadenopatia/Linfoadenite | orig: Lymphadenopathy/Lymphadenitis | disease | ✅ | ✅ | 9 |
| 936 | Linfoma: gatti | orig: Lymphoma—Cats | disease | ✅ | ✅ | 14 |
| 938 | Linfoma: cani | orig: Lymphoma—Dogs | disease | ✅ | ✅ | 14 |
| 940 | Linfoma cutaneo epiteliotropico | orig: Lymphoma, Cutaneous Epitheliotropic | disease | ✅ | ✅ | 15 |
| 942 | Dermatite da Malassezia | orig: Malassezia Dermatitis | disease | ❌ | ✅ | 17 |
| 944 | Malocclusioni scheletriche e dentali | orig: Malocclusions—Skeletal and Dental | disease | ❌ | ✅ | 12 |
| 946 | Iperplasia delle ghiandole mammarie: gatti | orig: Mammary Gland Hyperplasia—Ca… | disease | ✅ | ✅ | 18 |
| 948 | Tumori delle ghiandole mammarie – Gatti | orig: Mammary Gland Tumors—Cats | disease | ✅ | ✅ | 11 |
| 950 | Tumori delle ghiandole mammarie – Cani | orig: Mammary Gland Tumors—Dogs | disease | ✅ | ✅ | 8 |
| 952 | Comportamento di marcatura, vagabondaggio e monta: gatti | orig: Marking, Roami… | disease | ✅ | ✅ | 11 |
| 954 | Comportamento di marcatura, vagabondaggio e monta: cani | orig: Marking, Roamin… | disease | ✅ | ✅ | 14 |
| 956 | Tumori mastocitari | orig: Mast Cell Tumors | disease | ✅ | ✅ | 19 |
| 958 | Mastite | orig: Mastitis | disease | ✅ | ✅ | 18 |
| 960 | Problemi di comportamento materno | orig: Maternal Behavior Problems | disease | ✅ | ✅ | 10 |
| 962 | Fratture mascellari e mandibolari | orig: Maxillary and Mandibular Fractures | disease | ❌ | ✅ | 10 |
| 964 | Megacolon | disease | ✅ | ✅ | 13 |
| 966 | Megaesofago | orig: Megaesophagus | disease | ✅ | ✅ | 11 |
| 968 | Tumori melanocitici orali | orig: Melanocytic Tumors, Oral | disease | ✅ | ✅ | 19 |
| 970 | Tumori melanocitici, pelle e dita | orig: Melanocytic Tumors, Skin and Digit | disease | ✅ | ✅ | 14 |
| 972 | Melena | disease | ✅ | ✅ | 18 |
| 974 | Meningioma: cani e gatti | orig: Meningioma—Cats and Dogs | disease | ✅ | ✅ | 5 |
| 976 | Meningite/meningoencefalite/meningomielite batterica | orig: Meningitis/Meningo… | disease | ✅ | ✅ | 12 |
| 978 | Meningoencefalomielite eosinofila | orig: Meningoencephalomyelitis, Eosinophilic | disease | ✅ | ✅ | 21 |
| 980 | Meningoencefalomielite ad eziologia sconosciuta (MUE) | orig: Meningoencephalom… | disease | ✅ | ✅ | 11 |
| 982 | Disturbi ossei metabolici, nutrizionali ed endocrini | orig: Metabolic, Nutriti… | disease | ❌ | ✅ | 15 |
| 984 | Tossicosi da metaldeide | orig: Metaldehyde Toxicosis | disease | ✅ | ✅ | 17 |
| 986 | Metaemoglobinemia | orig: Methemoglobinemia | disease | ✅ | ✅ | 13 |
| 988 | Metrite | orig: Metritis | disease | ✅ | ✅ | 18 |
| 990 | Mucopolisaccaridosi | orig: Mucopolysaccharidoses | disease | ✅ | ✅ | 16 |
| 992 | Infezioni multiresistenti | orig: Multidrug-Resistant Infections | disease | ✅ | ✅ | 15 |
| 994 | Soffi, cuore | orig: Murmurs, Heart | disease | ❌ | ✅ | 16 |
| 996 | Rottura muscolare (strappo muscolare) | orig: Muscle Rupture (Muscle Tear) | disease | ✅ | ✅ | 11 |
| 998 | Tossici dei funghi | orig: Mushroom Toxicoses | disease | ✅ | ✅ | 3 |
| 1000 | Tossici dei funghi | orig: Mushroom Toxicoses | disease | ✅ | ✅ | 6 |
| 1002 | Miastenia grave | orig: Myasthenia Gravis | disease | ✅ | ✅ | 18 |
| 1004 | Infezioni micobatteriche | orig: Mycobacterial Infections | disease | ✅ | ✅ | 6 |
| 1006 | Micoplasmosi | orig: Mycoplasmosis | disease | ✅ | ✅ | 8 |
| 1008 | Micotossicosi: aflatossina | orig: Mycotoxicosis—Aflatoxin | disease | ❌ | ✅ | 20 |
| 1010 | Sindromi mielodisplastiche | orig: Myelodysplastic Syndromes | disease | ✅ | ✅ | 16 |
| 1012 | Mielopatia—Paresi/Paralisi—Gatti | orig: Myelopathy—Paresis/Paralysis—Cats | disease | ❌ | ✅ | 11 |
| 1014 | Disturbi mieloproliferativi | orig: Myeloproliferative Disorders | disease | ✅ | ✅ | 17 |
| 1016 | Tumori del miocardio | orig: Myocardial Tumors | disease | ✅ | ✅ | 18 |
| 1018 | Miocardite | orig: Myocarditis | disease | ❌ | ✅ | 17 |
| 1020 | Miopatia: distrofia muscolare ereditaria legata all'X | orig: Myopathy—Heredita… | disease | ✅ | ✅ | 16 |
| 1022 | Miopatia: miosite masticatoria ed extraoculare | orig: Myopathy—Masticatory and… | disease | ✅ | ✅ | 6 |
| 1024 | Miopatia non infiammatoria-endocrina | orig: Myopathy, Noninflammatory—Endocrine | disease | ✅ | ✅ | 5 |
| 1026 | Miopatia non infiammatoria: miotonia ereditaria | orig: Myopathy, Noninflammato… | disease | ❌ | ✅ | 18 |
| 1028 | Miopatia, non infiammatoria-metabolica | orig: Myopathy, Noninflammatory—Metabo… | disease | ✅ | ✅ | 22 |
| 1030 | Miopatia: polimiosite e dermatomosite | orig: Myopathy—Polymyositis and Dermato… | disease | ❌ | ✅ | 19 |
| 1032 | Mixedema e coma mixedema | orig: Myxedema and Myxedema Coma | disease | ✅ | ✅ | 17 |
| 1034 | Malattia mixomatosa della valvola mitrale | orig: Myxomatous Mitral Valve Disea… | disease | ✅ | ✅ | 9 |
| 1036 | Narcolessia e Cataplessia | orig: Narcolepsy and Cataplexy | disease | ✅ | ✅ | 16 |
| 1038 | Dermatosi nasali: canine | orig: Nasal Dermatoses—Canine | disease | ❌ | ✅ | 9 |
| 1040 | Secrezione nasale | orig: Nasal Discharge | disease | ❌ | ✅ | 13 |
| 1042 | Stenosi rinofaringea | orig: Nasopharyngeal Stenosis | disease | ✅ | ✅ | 15 |
| 1044 | Dolore al collo e alla schiena | orig: Neck and Back Pain | disease | ✅ | ✅ | 15 |
| 1046 | Mortalità neonatale ed Herpesvirus canino | orig: Neonatal Mortality and Canine… | disease | ❌ | ✅ | 13 |
| 1048 | Rianimazione neonatale e assistenza neonatale precoce | orig: Neonatal Resuscit… | disease | ✅ | ✅ | 13 |
| 1050 | Tossicosi da neonicotinoidi | orig: Neonicotinoid Toxicosis | disease | ✅ | ✅ | 10 |
| 1052 | Nefrolitiasi | orig: Nephrolithiasis | disease | ✅ | ✅ | 16 |
| 1054 | Sindrome nefrosica | orig: Nephrotic Syndrome | disease | ✅ | ✅ | 17 |
| 1056 | Nefrotossicità indotta da farmaci | orig: Nephrotoxicity, Drug-Induced | disease | ✅ | ✅ | 13 |
| 1058 | Tumori della guaina nervosa | orig: Nerve Sheath Tumors | disease | ✅ | ✅ | 13 |
| 1060 | Neutropenia | disease | ✅ | ✅ | 14 |
| 1062 | Nocardiosi/actinomicosi—cutanea | orig: Nocardiosis/Actinomycosis—Cutaneous | disease | ✅ | ✅ | 15 |
| 1064 | Tossicosi da farmaci antinfiammatori non steroidei | orig: Nonsteroidal Anti-in… | disease | ✅ | ✅ | 14 |
| 1066 | Nistagmo | orig: Nystagmus | disease | ✅ | ✅ | 14 |
| 1068 | Obesità | orig: Obesity | disease | ❌ | ✅ | 21 |
| 1070 | Tumori odontogeni | orig: Odontogenic Tumors | disease | ✅ | ✅ | 11 |
| 1072 | Odontoma | disease | ✅ | ✅ | 15 |
| 1074 | Oliguria e Anuria | orig: Oliguria and Anuria | disease | ✅ | ✅ | 10 |
| 1076 | Oftalmia neonatale | orig: Ophthalmia Neonatorum | disease | ✅ | ✅ | 12 |
| 1078 | Tossicosi da oppiacei/oppioidi | orig: Opiates/Opioids Toxicosis | disease | ✅ | ✅ | 15 |
| 1080 | Neurite ottica e papilledema | orig: Optic Neuritis and Papilledema | disease | ✅ | ✅ | 23 |
| 1082 | Tumori della cavità orale, tumori maligni indifferenziati | orig: Oral Cavity T… | disease | ✅ | ✅ | 16 |
| 1084 | Malattie orbitali (esoftalmo, enoftalmo, strabismo) | orig: Orbital Diseases (E… | disease | ✅ | ✅ | 7 |
| 1086 | Tossicosi da organofosfori e carbammati | orig: Organophosphorus and Carbamate … | disease | ✅ | ✅ | 16 |
| 1088 | Osteocondrodisplasia | orig: Osteochondrodysplasia | disease | ✅ | ✅ | 14 |
| 1090 | Osteocondrosi | orig: Osteochondrosis | disease | ✅ | ✅ | 17 |
| 1092 | Osteomielite | orig: Osteomyelitis | disease | ✅ | ✅ | 14 |
| 1094 | Osteosarcoma | disease | ✅ | ✅ | 7 |
| 1096 | Otite esterna e media | orig: Otitis Externa and Media | disease | ✅ | ✅ | 8 |
| 1098 | Otite media e interna | orig: Otitis Media and Interna | disease | ✅ | ✅ | 14 |
| 1100 | Sindrome del residuo ovarico | orig: Ovarian Remnant Syndrome | disease | ✅ | ✅ | 9 |
| 1102 | Fallimento ovulatorio | orig: Ovulatory Failure | disease | ✅ | ✅ | 16 |
| 1104 | Dolore (acuto, cronico e postoperatorio) | orig: Pain (Acute, Chronic, and Post… | disease | ✅ | ✅ | 9 |
| 1108 | Difetti palatali | orig: Palatal Defects | disease | ✅ | ✅ | 7 |
| 1110 | Pancreatite—Gatti | orig: Pancreatitis—Cats | disease | ✅ | ✅ | 15 |
| 1112 | Pancreatite—Cani | orig: Pancreatitis—Dogs | disease | ✅ | ✅ | 16 |
| 1114 | Pancitopenia | orig: Pancytopenia | disease | ✅ | ✅ | 11 |
| 1116 | Panosteite | orig: Panosteitis | disease | ✅ | ✅ | 21 |
| 1118 | Ansimare e Tachipnea | orig: Panting and Tachypnea | disease | ✅ | ✅ | 9 |
| 1120 | Ansimare e Tachipnea | orig: Panting and Tachypnea | disease | ✅ | ✅ | 2 |
| 1122 | Paralisi | orig: Paralysis | disease | ✅ | ✅ | 10 |
| 1124 | Sindromi paraneoplastiche | orig: Paraneoplastic Syndromes | disease | ✅ | ✅ | 16 |
| 1126 | Sindromi paraneoplastiche | orig: Paraneoplastic Syndromes | disease | ✅ | ✅ | 1 |
| 1128 | Paraproteinemia | disease | ✅ | ✅ | 17 |
| 1130 | Lussazione rotulea | orig: Patellar Luxation | disease | ✅ | ✅ | 12 |
| 1132 | Dotto arterioso pervio | orig: Patent Ductus Arteriosus | disease | ❌ | ✅ | 14 |
| 1134 | Petto escavato | orig: Pectus Excavatum | disease | ✅ | ✅ | 11 |
| 1136 | Vescica pelvica | orig: Pelvic Bladder | disease | ✅ | ✅ | 13 |
| 1138 | Pemfigo | orig: Pemphigus | disease | ✅ | ✅ | 6 |
| 1140 | Malattia del pericardio | orig: Pericardial Disease | disease | ✅ | ✅ | 12 |
| 1142 | Malattia del pericardio | orig: Pericardial Disease | disease | ✅ | ✅ | 8 |
| 1144 | Ernia perineale | orig: Perineal Hernia | disease | ✅ | ✅ | 8 |
| 1146 | Malattia parodontale | orig: Periodontal Disease | disease | ❌ | ✅ | 16 |
| 1148 | Edema periferico | orig: Peripheral Edema | disease | ✅ | ✅ | 12 |
| 1150 | Ernia diaframmatica peritoneopericardica | orig: Peritoneopericardial Diaphragm… | disease | ✅ | ✅ | 16 |
| 1152 | Peritonite | orig: Peritonitis | disease | ✅ | ✅ | 9 |
| 1154 | Petecchie, ecchimosi, lividi | orig: Petechiae, Ecchymosis, Bruising | disease | ❌ | ✅ | 19 |
| 1156 | Tossicosi da idrocarburi del petrolio | orig: Petroleum Hydrocarbon Toxicosis | disease | ✅ | ✅ | 10 |
| 1158 | Feocromocitoma | orig: Pheochromocytoma | disease | ✅ | ✅ | 13 |
| 1160 | Carenza di fosfofruttochinasi | orig: Phosphofructokinase Deficiency | disease | ✅ | ✅ | 13 |
| 1162 | Appestare | orig: Plague | disease | ✅ | ✅ | 17 |
| 1164 | Versamento pleurico | orig: Pleural Effusion | disease | ✅ | ✅ | 12 |
| 1166 | Pneumocistosi | orig: Pneumocystosis | disease | ✅ | ✅ | 18 |
| 1168 | Polmonite batterica | orig: Pneumonia, Bacterial | disease | ✅ | ✅ | 15 |
| 1170 | Polmonite eosinofila | orig: Pneumonia, Eosinophilic | disease | ❌ | ✅ | 15 |
| 1172 | Polmonite, funghi | orig: Pneumonia, Fungal | disease | ✅ | ✅ | 11 |
| 1174 | Polmonite interstiziale | orig: Pneumonia, Interstitial | disease | ✅ | ✅ | 15 |
| 1176 | Pneumotorace | orig: Pneumothorax | disease | ✅ | ✅ | 15 |
| 1178 | Pododermite | orig: Pododermatitis | disease | ✅ | ✅ | 7 |
| 1180 | Terapia dell'avvelenamento (intossicazione). | orig: Poisoning (Intoxication) T… | disease | ✅ | ✅ | 3 |
| 1182 | Polioencefalomielite – Gatti | orig: Polioencephalomyelitis—Cats | disease | ✅ | ✅ | 13 |
| 1184 | Poliartrite erosiva, immunomediata | orig: Polyarthritis, Erosive, Immune-Media… | disease | ✅ | ✅ | 13 |
| 1186 | Poliartrite non erosiva, immunomediata, cani | orig: Polyarthritis, Nonerosive,… | disease | ✅ | ✅ | 15 |
| 1188 | Policitemia Vera | orig: Polycythemia Vera | disease | ✅ | ✅ | 17 |
| 1192 | Polifagia | orig: Polyphagia | disease | ✅ | ✅ | 6 |
| 1194 | Cistite polipoide | orig: Polypoid Cystitis | disease | ✅ | ✅ | 4 |
| 1196 | Poliuria e polidipsia | orig: Polyuria and Polydipsia | disease | ✅ | ✅ | 12 |
| 1198 | Acquisita la Manovra Portosistemica | orig: Portosystemic Shunting, Acquired | disease | ✅ | ✅ | 5 |
| 1200 | Anomalia vascolare portosistemica, congenita | orig: Portosystemic Vascular Ano… | disease | ✅ | ✅ | 11 |
| 1202 | Anomalia vascolare portosistemica, congenita | orig: Portosystemic Vascular Ano… | disease | ✅ | ✅ | 8 |
| 1204 | Infezione da poxvirus: gatti | orig: Poxvirus Infection—Cats | disease | ✅ | ✅ | 16 |
| 1206 | Edema da gravidanza nella cagna | orig: Pregnancy Edema in the Bitch | disease | ✅ | ✅ | 7 |
| 1208 | Travaglio prematuro | orig: Premature Labor | disease | ✅ | ✅ | 16 |
| 1210 | Proptosi | orig: Proptosis | disease | ✅ | ✅ | 17 |
| 1212 | Malattia della prostata nel cane maschio riproduttore | orig: Prostate Disease … | disease | ✅ | ✅ | 8 |
| 1214 | Prostatite e ascesso prostatico | orig: Prostatitis and Prostatic Abscess | disease | ❌ | ✅ | 17 |
| 1216 | Prostatomegalia | orig: Prostatomegaly | disease | ✅ | ✅ | 15 |
| 1218 | Enteropatia con perdita di proteine | orig: Protein-Losing Enteropathy | disease | ❌ | ✅ | 15 |
| 1220 | Proteinuria | disease | ✅ | ✅ | 11 |
| 1222 | Proteinuria | disease | ✅ | ✅ | 5 |
| 1224 | Prurito | orig: Pruritus | disease | ✅ | ✅ | 10 |
| 1226 | Tossicosi da pseudoefedrina/fenilefrina | orig: Pseudoephedrine/Phenylephrine T… | disease | ✅ | ✅ | 14 |
| 1228 | Ptialismo | orig: Ptyalism | disease | ✅ | ✅ | 10 |
| 1230 | Contusioni polmonari | orig: Pulmonary Contusions | disease | ✅ | ✅ | 19 |
| 1232 | Edema polmonare non cardiogeno | orig: Pulmonary Edema, Noncardiogenic | disease | ✅ | ✅ | 13 |
| 1234 | Tromboembolia polmonare | orig: Pulmonary Thromboembolism | disease | ✅ | ✅ | 15 |
| 1236 | Stenosi polmonare | orig: Pulmonic Stenosis | disease | ✅ | ✅ | 16 |
| 1238 | Problemi comportamentali del cucciolo | orig: Puppy Behavior Problems | disease | ✅ | ✅ | 6 |
| 1240 | Socializzazione e corsi per cuccioli | orig: Puppy Socialization and Puppy Clas… | disease | ✅ | ✅ | 8 |
| 1242 | Pielonefrite | orig: Pyelonephritis | disease | ✅ | ✅ | 14 |
| 1244 | Piodermite | orig: Pyoderma | disease | ❌ | ✅ | 14 |
| 1246 | Piodermite: resistente alla meticillina | orig: Pyoderma—Methicillin-Resistant | disease | ❌ | ✅ | 20 |
| 1248 | Piometra | orig: Pyometra | disease | ✅ | ✅ | 9 |
| 1250 | Piotorace | orig: Pyothorax | disease | ❌ | ✅ | 15 |
| 1252 | Tossicosi da piretrina e piretroide | orig: Pyrethrin and Pyrethroid Toxicosis | disease | ✅ | ✅ | 14 |
| 1254 | Pitiosi | orig: Pythiosis | disease | ❌ | ✅ | 14 |
| 1256 | Piuria | orig: Pyuria | disease | ✅ | ✅ | 9 |
| 1258 | Febbre Q | orig: Fever | disease | ✅ | ✅ | 16 |
| 1260 | Rabbia | orig: Rabies | disease | ❌ | ✅ | 20 |
| 1262 | Prolasso rettale e anale | orig: Rectal and Anal Prolapse | disease | ✅ | ✅ | 18 |
| 1264 | Polipi rettoanali | orig: Rectoanal Polyps | disease | ✅ | ✅ | 20 |
| 1266 | Occhio rosso | orig: Red Eye | disease | ✅ | ✅ | 6 |
| 1268 | Rigurgito | orig: Regurgitation | disease | ✅ | ✅ | 18 |
| 1270 | Renomegalia | orig: Renomegaly | disease | ✅ | ✅ | 11 |
| 1272 | Parassiti respiratori | orig: Respiratory Parasites | disease | ✅ | ✅ | 14 |
| 1274 | Placenta trattenuta | orig: Retained Placenta | disease | ✅ | ✅ | 16 |
| 1276 | Degenerazione retinica | orig: Retinal Degeneration | disease | ✅ | ✅ | 17 |
| 1278 | Distacco di retina | orig: Retinal Detachment | disease | ✅ | ✅ | 14 |
| 1280 | Emorragia retinica | orig: Retinal Hemorrhage | disease | ✅ | ✅ | 15 |
| 1282 | Rinite e sinusite | orig: Rhinitis and Sinusitis | disease | ✅ | ✅ | 16 |
| 1284 | Blocco di branca destra | orig: Right Bundle Branch Block | disease | ✅ | ✅ | 30 |
| 1286 | Febbre maculosa delle Montagne Rocciose | orig: Rocky Mountain Spotted Fever | disease | ❌ | ✅ | 16 |
| 1288 | Tossicosi rodenticida: anticoagulanti | orig: Rodenticide Toxicosis—Anticoagula… | disease | ✅ | ✅ | 15 |
| 1290 | Tossicosi rodenticida: brometalina | orig: Rodenticide Toxicosis—Bromethalin | disease | ✅ | ✅ | 18 |
| 1292 | Tossicosi rodenticida: colecalciferolo | orig: Rodenticide Toxicosis—Cholecalci… | disease | ✅ | ✅ | 11 |
| 1294 | Nematodi (Ascariasis) | orig: Roundworms (Ascariasis) | disease | ✅ | ✅ | 18 |
| 1296 | Mucocele salivare | orig: Salivary Mucocele | disease | ❌ | ✅ | 18 |
| 1298 | Malattia da avvelenamento da salmone | orig: Salmon Poisoning Disease | disease | ❌ | ✅ | 18 |
| 1300 | Salmonellosi | orig: Salmonellosis | disease | ✅ | ✅ | 13 |
| 1302 | Tossicosi salina | orig: Salt Toxicosis | disease | ✅ | ✅ | 10 |
| 1304 | Fenomeno Schiff-Sherrington | orig: Schiff–Sherrington Phenomenon | disease | ✅ | ✅ | 12 |
| 1306 | Adenite sebacea, granulomatosa | orig: Sebaceous Adenitis, Granulomatous | disease | ✅ | ✅ | 16 |
| 1308 | Convulsioni (convulsioni, stato epilettico) - Gatti | orig: Seizures (Convulsio… | disease | ✅ | ✅ | 15 |
| 1310 | Convulsioni (convulsioni, stato epilettico) - Cani | orig: Seizures (Convulsion… | disease | ❌ | ✅ | 11 |
| 1312 | Seminoma | disease | ✅ | ✅ | 15 |
| 1314 | Sindrome da ansia da separazione | orig: Separation Anxiety Syndrome | disease | ✅ | ✅ | 8 |
| 1316 | Sindrome da ansia da separazione | orig: Separation Anxiety Syndrome | disease | ✅ | ✅ | 1 |
| 1318 | Sepsi e batteriemia | orig: Sepsis and Bacteremia | disease | ✅ | ✅ | 15 |
| 1320 | Disturbi dello sviluppo sessuale | orig: Sexual Development Disorders | disease | ✅ | ✅ | 7 |
| 1322 | Sindrome di Shaker/Tremore, sensibile ai corticosteroidi | orig: Shaker/Tremor … | disease | ✅ | ✅ | 18 |
| 1324 | Shock, cardiogeno | orig: Shock, Cardiogenic | disease | ✅ | ✅ | 14 |
| 1326 | Shock, ipovolemico | orig: Shock, Hypovolemic | disease | ✅ | ✅ | 14 |
| 1328 | Shock, settico | orig: Shock, Septic | disease | ✅ | ✅ | 14 |
| 1330 | Condizioni dell'articolazione della spalla, dei legamenti e dei tendini | orig:… | disease | ✅ | ✅ | 7 |
| 1332 | Sindrome del seno malato | orig: Sick Sinus Syndrome | disease | ✅ | ✅ | 7 |
| 1334 | Arresto sinusale e blocco senoatriale | orig: Sinus Arrest and Sinoatrial Block | disease | ✅ | ✅ | 8 |
| 1336 | Aritmia sinusale | orig: Sinus Arrhythmia | disease | ✅ | ✅ | 11 |
| 1338 | Bradicardia sinusale | orig: Sinus Bradycardia | disease | ✅ | ✅ | 16 |
| 1340 | Tachicardia sinusale | orig: Sinus Tachycardia | disease | ✅ | ✅ | 13 |
| 1342 | Sindrome simile a Sjögren | orig: Sjögren-Like Syndrome | disease | ✅ | ✅ | 17 |
| 1344 | Disbiosi dell'intestino tenue | orig: Small Intestinal Dysbiosis | disease | ❌ | ✅ | 14 |
| 1346 | Inalazione di fumo | orig: Smoke Inhalation | disease | ✅ | ✅ | 15 |
| 1348 | Tossicosi da veleno di serpente: vipere | orig: Snake Venom Toxicosis—Pit Vipers | disease | ✅ | ✅ | 12 |
| 1350 | Starnuti, starnuti inversi, conati di vomito | orig: Sneezing, Reverse Sneezing… | disease | ✅ | ✅ | 16 |
| 1352 | Sarcoma dei tessuti molli | orig: Soft Tissue Sarcoma | disease | ✅ | ✅ | 17 |
| 1354 | Spermatocele/granuloma spermatico | orig: Spermatocele/Sperm Granuloma | disease | ❌ | ✅ | 18 |
| 1356 | Tossicosi da veleno di ragno: vedova nera | orig: Spider Venom Toxicosis—Black … | disease | ✅ | ✅ | 15 |
| 1358 | Disrafismo spinale | orig: Spinal Dysraphism | disease | ✅ | ✅ | 12 |
| 1360 | Torsione splenica | orig: Splenic Torsion | disease | ✅ | ✅ | 18 |
| 1362 | Splenomegalia | orig: Splenomegaly | disease | ✅ | ✅ | 10 |
| 1364 | Sporotricosi | orig: Sporotrichosis | disease | ✅ | ✅ | 17 |
| 1366 | Carcinoma a cellule squamose, orecchio | orig: Squamous Cell Carcinoma, Ear | disease | ✅ | ✅ | 17 |
| 1368 | Carcinoma a cellule squamose, polmone | orig: Squamous Cell Carcinoma, Lung | disease | ✅ | ✅ | 17 |
| 1370 | Carcinoma a cellule squamose del piano nasale | orig: Squamous Cell Carcinoma, … | disease | ✅ | ✅ | 19 |
| 1372 | Carcinoma a cellule squamose, lingua | orig: Squamous Cell Carcinoma, Tongue | disease | ✅ | ✅ | 18 |
| 1374 | Infezioni da stafilococco | orig: Staphylococcal Infections | disease | ✅ | ✅ | 13 |
| 1376 | Meningite-arterite sensibile agli steroidi: cani | orig: Steroid-Responsive Men… | disease | ✅ | ✅ | 20 |
| 1378 | Stertore e Stridore | orig: Stertor and Stridor | disease | ✅ | ✅ | 14 |
| 1380 | Stomatite e ulcerazione orale | orig: Stomatitis and Oral Ulceration | disease | ✅ | ✅ | 12 |
| 1382 | Stupore e coma | orig: Stupor and Coma | disease | ✅ | ✅ | 12 |
| 1384 | Cisti subaracnoidea (diverticolo aracnoideo) | orig: Subarachnoid Cysts (Arachn… | disease | ✅ | ✅ | 16 |
| 1386 | Subinvoluzione dei siti placentari | orig: Subinvolution of Placental Sites | disease | ✅ | ✅ | 18 |
| 1388 | Dermatite necrolitica superficiale | orig: Superficial Necrolytic Dermatitis | disease | ✅ | ✅ | 17 |
| 1390 | Tachicardia sopraventricolare | orig: Supraventricular Tachycardia | disease | ✅ | ✅ | 14 |
| 1392 | Sincope | orig: Syncope | disease | ✅ | ✅ | 5 |
| 1394 | Siringomielia e malformazione tipo Chiari | orig: Syringomyelia and Chiari-Like… | disease | ✅ | ✅ | 8 |
| 1396 | Siringomielia e malformazione tipo Chiari | orig: Syringomyelia and Chiari-Like… | disease | ✅ | ✅ | 6 |
| 1398 | Movimento anteriore sistolico | orig: Systolic Anterior Motion | disease | ✅ | ✅ | 11 |
| 1400 | Disturbo dell'articolazione temporo-mandibolare | orig: Temporomandibular Joint… | disease | ❌ | ✅ | 19 |
| 1402 | Tetano | orig: Tetanus | disease | ✅ | ✅ | 13 |
| 1404 | Tetralogia di Fallot | orig: Tetralogy of Fallot | disease | ✅ | ✅ | 15 |
| 1406 | Protrusione della terza palpebra | orig: Third Eyelid Protrusion | disease | ✅ | ✅ | 10 |
| 1408 | Trombocitopatie | orig: Thrombocytopathies | disease | ✅ | ✅ | 6 |
| 1410 | Trombocitopenia | orig: Thrombocytopenia | disease | ✅ | ✅ | 14 |
| 1412 | Trombocitopenia immunomediata primaria | orig: Thrombocytopenia, Primary Immune… | disease | ✅ | ✅ | 9 |
| 1414 | Trombocitosi | orig: Thrombocytosis | disease | ✅ | ✅ | 3 |
| 1416 | Fobie da temporali e da rumore | orig: Thunderstorm and Noise Phobias | disease | ✅ | ✅ | 9 |
| 1418 | Paralisi da morso di zecca | orig: Tick Bite Paralysis | disease | ✅ | ✅ | 14 |
| 1420 | Zecche e controllo delle zecche | orig: Ticks and Tick Control | disease | ❌ | ✅ | 11 |
| 1422 | Tossicosi da veleno di rospo | orig: Toad Venom Toxicosis | disease | ✅ | ✅ | 15 |
| 1424 | Formazione/struttura dei denti, anormale | orig: Tooth Formation/Structure, Abn… | disease | ❌ | ✅ | 12 |
| 1428 | Toxoplasmosi | orig: Toxoplasmosis | disease | ✅ | ✅ | 11 |
| 1430 | Collasso tracheale | orig: Tracheal Collapse | disease | ❌ | ✅ | 15 |
| 1432 | Carcinoma a cellule di transizione | orig: Transitional Cell Carcinoma | disease | ✅ | ✅ | 15 |
| 1434 | Tumore venereo trasmissibile | orig: Transmissible Venereal Tumor | disease | ❌ | ✅ | 19 |
| 1438 | Tremori | orig: Tremors | disease | ✅ | ✅ | 10 |
| 1440 | Neurite del trigemino, idiopatica | orig: Trigeminal Neuritis, Idiopathic | disease | ✅ | ✅ | 13 |
| 1442 | Tularemia | disease | ✅ | ✅ | 2 |
| 1444 | Comportamenti indisciplinati: saltare, tirare, inseguire, rubare: cani | orig: … | disease | ✅ | ✅ | 7 |
| 1446 | Ureterilitiasi | orig: Ureterolithiasis | disease | ✅ | ✅ | 7 |
| 1448 | Ritenzione urinaria, Funzionale | orig: Urinary Retention, Functional | disease | ✅ | ✅ | 15 |
| 1450 | Ostruzione del tratto urinario | orig: Urinary Tract Obstruction | disease | ✅ | ✅ | 13 |
| 1452 | Parassiti delle vie urinarie | orig: Urinary Tract Parasites | disease | ✅ | ✅ | 7 |
| 1454 | Urolitiasi, ossalato di calcio | orig: Urolithiasis, Calcium Oxalate | disease | ✅ | ✅ | 12 |
| 1456 | Urolitiasi, ossalato di calcio | orig: Urolithiasis, Calcium Oxalate | disease | ✅ | ✅ | 4 |
| 1458 | Urolitiasi, Cistina | orig: Urolithiasis, Cystine | disease | ✅ | ✅ | 12 |
| 1460 | Urolitiasi, pseudo (sangue essiccato, materiale ossificato) | orig: Urolithiasi… | disease | ❌ | ✅ | 20 |
| 1462 | Urolitiasi, Struvite – Gatti | orig: Urolithiasis, Struvite—Cats | disease | ✅ | ✅ | 11 |
| 1464 | Urolitiasi, Struvite-Cani | orig: Urolithiasis, Struvite—Dogs | disease | ✅ | ✅ | 8 |
| 1466 | Urolitiasi, Urate | orig: Urolithiasis, Urate | disease | ✅ | ✅ | 1 |
| 1468 | Inerzia uterina | orig: Uterine Inertia | disease | ✅ | ✅ | 20 |
| 1470 | Melanoma uveale: gatti | orig: Uveal Melanoma—Cats | disease | ✅ | ✅ | 13 |
| 1472 | Sindrome uveodermatologica (VKH) | orig: Uveodermatologic Syndrome (VKH) | disease | ✅ | ✅ | 19 |
| 1474 | Secrezione vaginale | orig: Vaginal Discharge | disease | ✅ | ✅ | 11 |
| 1476 | Malformazioni vaginali e lesioni acquisite | orig: Vaginal Malformations and Ac… | disease | ✅ | ✅ | 13 |
| 1478 | Tumori vaginali | orig: Vaginal Tumors | disease | ✅ | ✅ | 19 |
| 1480 | Vaginite | orig: Vaginitis | disease | ✅ | ✅ | 11 |
| 1482 | Vasculite cutanea | orig: Vasculitis, Cutaneous | disease | ❌ | ✅ | 19 |
| 1486 | Aritmie ventricolari e morte improvvisa nei pastori tedeschi | orig: Ventricula… | disease | ✅ | ✅ | 19 |
| 1488 | Fibrillazione ventricolare | orig: Ventricular Fibrillation | disease | ✅ | ✅ | 10 |
| 1490 | Preeccitazione ventricolare e sindrome di Wolff-Parkinson-White | orig: Ventric… | disease | ✅ | ✅ | 10 |
| 1492 | Complessi ventricolari prematuri | orig: Ventricular Premature Complexes | disease | ✅ | ✅ | 10 |
| 1494 | Difetto del setto ventricolare | orig: Ventricular Septal Defect | disease | ❌ | ✅ | 18 |
| 1496 | Arresto ventricolare (asistolia) | orig: Ventricular Standstill (Asystole) | disease | ✅ | ✅ | 9 |
| 1498 | Tachicardia ventricolare | orig: Ventricular Tachycardia | disease | ❌ | ✅ | 10 |
| 1500 | Tachicardia ventricolare | orig: Ventricular Tachycardia | disease | ✅ | ✅ | 1 |
| 1502 | Trauma della colonna vertebrale | orig: Vertebral Column Trauma | disease | ✅ | ✅ | 13 |
| 1504 | Malattia Vestibolare, Geriatria-Cani | orig: Vestibular Disease, Geriatric—Dogs | disease | ✅ | ✅ | 20 |
| 1506 | Malattia vestibolare idiopatica: gatti | orig: Vestibular Disease, Idiopathic—C… | disease | ✅ | ✅ | 20 |
| 1508 | Vomito cronico | orig: Vomiting, Chronic | disease | ✅ | ✅ | 9 |
| 1510 | Vomito cronico | orig: Vomiting, Chronic | disease | ✅ | ✅ | 7 |
| 1512 | Malattia di Von Willebrand | orig: Von Willebrand Disease | disease | ✅ | ✅ | 7 |
| 1514 | Perdita di peso e cachessia | orig: Weight Loss and Cachexia | disease | ✅ | ✅ | 15 |
| 1516 | Infezione da virus del Nilo occidentale | orig: West Nile Virus Infection | disease | ❌ | ✅ | 15 |
| 1518 | Tossicosi da xilitolo | orig: Xylitol Toxicosis | disease | ✅ | ✅ | 18 |

---
Nota: il report non stampa testi estesi (copyright). Usa solo conteggi, euristiche e campioni di metadati.
