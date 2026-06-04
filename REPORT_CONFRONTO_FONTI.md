# Confronto fonti vs database esistente

- Baseline: `veterinary_database_tradotto.json`
- Baseline parole (stima): **876,683**
- Fonti analizzate: **5**

## Tabella riepilogo

| Fonte | Categoria | Pagine | Match DB (top 3) | Termini distintivi (campione) |
|---|---:|---:|---|---|
| A Guide to Canine and Feline Orthopaedic Surgery, 4th Edition  (vet-ebooks.com) | ortopedia | 808 | p.1448: Ritenzione urinaria, Funzionale; p.1602: 1520     Blackwell’s Five-Minute Veterinary Con…; p.1578: 1496     Blackwell’s Five-Minute Veterinary Con… | separatore, argomenti, prospettiva, garza, prasse, nome, radiofarmaco, bips |
| World Small Animal Veterinary Association Global Dental Guidelines | odontoiatria | 126 | p.944: Malocclusioni scheletriche e dentali; p.448: Cisti dentigera; p.1146: online Malattia parodontale (continua) | niemiec, journal, commons, creative, onlinelibrary, cochraneitalia, jsap, regole |
| GUIDELINES FOR THE VACCINATION OF DOGS AND CATS | vaccinazioni | 45 | p.298: Infezioni da coronavirus canino; p.910: Leptospirosi; p.908: Leishmaniosi | journal, rivaccinazione, wsava, gennaio, vaccinali, adiuvati, ucciso, richiamo |
| Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestinal Inflammation in Companion Animals | endoscopia/biopsia | 17 | p.486: online Diarrea cronica - Gatti (continua); p.488: online Diarrea cronica—Cani (continua); p.638: Gastroenterite eosinofila | onlinelibrary, cochraneitalia, creative, commons, terms, regole, articoli, regolati |
| Nutritional Assessment Guidelines | nutrizione | 12 | p.1104: Fallimento ovulatorio; p.1068: Obesità; p.176: Anoressia | journal, wsava, giugno, aafco, nutrienti, punteggio, nutrizionali, alimenti |

## A Guide to Canine and Feline Orthopaedic Surgery, 4th Edition  (vet-ebooks.com)

- Base: `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures`
- File: `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures_chunk_001_tradotto_it.json`, `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures_chunk_002_tradotto_it.json`, `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures_chunk_003_tradotto_it.json`, `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures_chunk_004_tradotto_it.json`, `Blackwells-five-minute-veterinary-consult-Laboratory-tests-and-diagnostic-procedures_chunk_005_tradotto_it.json`
- Categoria: **ortopedia**
- Pagine: **808**
- Parole (stima): **484,547**
- Metadata: author=None, creationDate=D:20081029012841+02'00', modificationDate=D:20250602022251+03'00', producer=PDFlib PLOP 2.0.0p6 (SunOS)/Acrobat 4.0 Import Plug-in for Windows; modified us…

**Match più vicini nel DB esistente (top 8)**
- score=378.2 | pagina 1448 | Ritenzione urinaria, Funzionale
- score=364.8 | pagina 1602 | 1520     Blackwell’s Five-Minute Veterinary Consult    Fecal Direct Smear and Cytology        BASICS TYPE OF SPECIMEN  Feces  TEST EXPLANATION AND RELATED PHYSIOLOGY  •     Performed to examine the fecal microbiota and any nucleated cells that are present (epithelial, inflammatory), and to detect other pathogens that may be present (i.e., bacterial, fungal, protozoal, algal, oomycetal). •     Abnormalities detected by fecal cytology are often nonspecific, and may enable diagnosis of the primary cause of GI illness in some cases, although may more frequently represent findings associated with other underlying diseases or processes. •     Direct fecal smear cytology is not synonymous with a rectal scrape, which is a method of sampling the rectal mucosa by direct scraping of its surface with a swab or blunt spatula. Rectal scraping is typically required to identify some deeper infections (e.g., histoplasmosis, protothecosis).  INDICATIONS  •     Diarrhea. •     Less commonly, other GI signs (e.g., vomition).  CONTRAINDICATIONS  None  POTENTIAL COMPLICATIONS  None  CLIENT EDUCATION  •     This test may not reveal the primary cause of a patient’s GI signs. Instead, abnormalities secondary to other underlying primary or secondary GI disease may be detected. •     Normal direct fecal smear cytology does not definitively exclude the possibility of GI disease, including underlying infection or inflammation.  BODY SYSTEMS ASSESSED  Gastrointestinal        SAMPLE SAMPLE COLLECTION  Collect feces from the rectum by using a slightly moistened cotton-tipped applicator or use the feces present on one’s gloved finger after a digital rectal exam.  SAMPLE HANDLING  •     Smear or roll the feces onto a clean, glass microscope slide to form a thin film. •     Prepare a wet preparation by adding a few drops of saline and a coverslip. Do not make the wet preparation too thick; one should be able read newsprint through the wet prep. Adding a drop of iodine to the preparation may improve visualization of protozoa. •     Air-dry the thin film of feces:  ◦     Stain with a Romanowsky stain (e.g., Diff-Quik; Dade Behring, Newark, DE) for cytologic examination.  ◦     Use acid-fast stain if looking for  Cryptosporidium   sp.  ◦     Heat-fix prior to Gram staining.  SAMPLE STORAGE  •     Wet preparations should be prepared and immediately examined. •     For other preparations, the sample should be processed within 2 hours or feces should be refrigerated. •     Store air-dried fecal smears at room temperature and protected from light. •     Fecal smear slides should not be refrigerated or frozen. •     Wet preparations should be read immed  -   iately and cannot be stored.  SAMPLE STABILITY  •     Feces at room temperature: 2 hours. •     Refrigerated feces: variable stability, depending on abnormality of interest. Parasite ova are stable, but cellular deterioration and changes in bacteria flora occur over time. •     Wet preparations cannot be stored. •     Fixed-stain smears are stable indefinitely if protected from light and humidity.  PROTOCOL  •     Examine the wet preparation for motile parasites or parasite ova. •     Examine the Romanovsky-stained smear for the following:  ◦     Background bacterial flora.  ◦     Noninflammatory cells (e.g., epithelial cells, neoplastic cells).  ◦     Inflammatory cells.  ◦     The number of spore-forming bacteria per 1,000× high-power field.  ◦     The presence of pathogens, such as the following (depending on geographic location):  ◾     Short spiral or gullwing-shaped bacteria (e.g.,   Campylobacter ,   Helicobacter ,  Anaerobiospirillum , treponeme-like bacteria,   Serpulina   spp.)  ◾     Protozoa (e.g.,   Giardia ,   Tritrichomonas ,  Entamoeba ).  ◾     Dimorphic fungi (e.g.,   Histoplasma ).  ◾     Other fungi (e.g.,   Cryptococcus ,   Candida ,  Aspergillus ).  ◾     Algae (e.g.,   Prototheca ).  ◾     Oomycetes (e.g.,   Pythium ).        INTERPRETATION NORMAL FINDINGS OR RANGE  •     A polymorphic bacterial population of bacilli. Cocci should be absent or very rarely observed. •     A low number of well-differentiated epithelial cells. •     Amorphous material, representing digesta. •     A small amount of plant material. •     A small amount of extracellular yeast (e.g.,  Cyniclomyces ; formerly known as  Saccharomycopsis ).  ABNORMAL FINDINGS  •     Monomorphic bacterial microbiota. •     An increased number of cocci. •     The presence of inflammatory cells. •     The presence of abnormal noninflammatory cells (e.g., reactive epithelial cells, neoplastic cells). •     The presence of potential pathogens (e.g., protozoa, fungi, algae, oomycetes, gullwing- shaped bacteria). •     The presence of >10 spore-forming bacteria per 1,000× high-power field. •     Specifically, sporulated   Clostridium   has a safety-pin or tennis racket appearance because the spore produces an oval, colorless area.  CRITICAL VALUES  None  INTERFERING FACTORS  Drugs That May Alter Results or Interpretation  Drugs That Interfere with Test Methodology  None  Drugs That Alter Physiology  Prior antimicrobial administration may alter the GI microbiota, resulting in abnormal direct fecal smear cytologic results.  Disorders That May Alter Results  Prior GI procedures (e.g., surgery, enema) may alter GI flora, resulting in abnormal direct fecal smear cytologic results.  Collection Techniques or Handling that May Alter Results  Deeper scraping of the rectal mucosa will increase the number of epithelial cells observed in direct fecal smear cytology. Deeper scraping may be helpful when certain infections (e.g., histoplasmosis, protothecosis) are suspected.  Influence of Signalment  Species  None  Breed  None  Age  None  Gender  None  Pregnancy  None  LIMITATIONS OF TEST  Sensitivity, Specificity, and Positive and Negative Predictive Values  None
- score=363.8 | pagina 1578 | 1496     Blackwell’s Five-Minute Veterinary Consult    Blood Smear Preparation        BASICS TYPE OF PROCEDURE  Diagnostic sample preparation  PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY  •     Preparation of a good-quality air-dried blood smear is necessary for accurate evaluation. •     Smears should have a feathered edge and a monolayer with even cell distribution for a reliable WBC differential, visualization of cell appearance, and adequacy for parasite identification. •     Sample aging impacts leukocyte morphology and platelet couns, therefore immediate preparation of a good-quality blood smear is necessary. •     Prepared slides should be submitted with the corresponding anticoagulated blood for all complete blood counts (CBCs) sent to a referral laboratory.  INDICATIONS  Every time an in-house CBC is performed, and when a CBC is sent to a referral laboratory.  CONTRAINDICATIONS  Results are inaccurate if blood clots are present in the sample. A fresh blood sample should be taken if clots are present. Slides should be protected from exposure to formalin fumes.  POTENTIAL COMPLICATIONS  None  CLIENT EDUCATION  12-hour fasting samples are preferred to prevent lipemia, which can interfere with RBC morphology evaluation.  BODY SYSTEMS ASSESSED  Hematologic, lymphatic, and immune.        PROCEDURE PATIENT PREPARATION  Preprocedure Medication or Preparation  •     Sterilize the venipuncture site with alcohol. The site may be shaved if needed. •     Collect blood (see Blood Sample Collection) and transfer into an anticoagulant tube; EDTA (purple top) is preferred for most species but lithium heparin (green top) may provide better cell morphology for some birds, reptiles, and amphibians:  ◦     Heparin is sometimes used in small animals with small blood volume in order to have sufficient plasma for biochemical tests.  ◦     Sodium citrate anticoagulant can also be used but counts should be multiplied by 1.1 to account for dilution.  Anesthesia or Sedation  Not required but may be helpful for clean venipuncture in fractious animals.  Patient Positioning  Varies with preferred venipuncture site.  Patient Monitoring  Observe venipuncture site for hemorrhage, bruising, or hematoma formation.  Equipment or Supplies  •     New glass slides. •     Pencil for labeling slide. •     Microhematocrit tube or 22–25G needle. •     Stain (for in-clinic evaluation).  TECHNIQUE  •     Label glass slide with patient name, using a pencil. Markers and pens wash off with some stains. •     Gently mix anticoagulated blood for even distribution of cellular constituents. A tube rocker can be used or the tube manually inverted 5 times. •     A small droplet of blood should be placed near the edge of a new glass slide. Droplets can be applied with a microhematocrit tube or needle.  ◦     The most common error in slide preparation is too large a drop. Reduce the size of the drop and repeat if a good monolayer and feathered edge are not obtained. •     Use a second clean glass slide to spread the drop. Begin by placing the second slide at a 30-45° angle to the first where the blood will be spread (see Figure 1). •     Back the spreader slide into the drop. Let the blood migrate along the contact edge and toward the periphery (~5 seconds). •     When the blood has spread close to the edges of the slide, gently float the top slide away from the drop towards the end of the lower slide without applying downward pressure. •     Air-dry rapidly by waving the slide in the air or placing under a table fan (do not blow on slides). •     Stain with a Romanovsky-type stain (e.g., Diff-Quick, Wright-Giemsa, etc.) if evaluating in-house. Slides sent to external laboratories should be unstained. •     Package in appropriate shatterproof containers for transportation to external laboratories.  SAMPLE HANDLING  •     Do not scratch or refrigerate slides. •     Air-dried slides can be stored at room temperature indefinitely. They are stable months to years if fixed, stained, and not exposed to dust, light or heat. •     For long-term storage, a permanent coverslip is recommended. •     Avoid exposure to any formalin, even formalin fumes from a nearby biopsy specimen.  APPROPRIATE AFTERCARE  Postprocedure Patient Monitoring  N/A  Nursing Care  N/A  Dietary Modification  N/A  Medication Requirements  N/A  Restrictions on Activity  N/A  Anticipated recovery time  N/A        INTERPRETATION NORMAL FINDINGS OR RANGE  •     See Blood Smear Microscopic Examination. •     A good smear is shaped like a parabolic cone (similar to the flame of a candle) with a blunt base, almost parallel sides, and a gently curved feathered edge at the nose. •     A monolayer where erythrocytes are closely opposed without overlapping should be present near a gently feathered edge. •     The smear should cover 1/3 to 2/3 of the slide; however a large smear is not the goal. The quality of the monolayer and feathered edge are more important than the overall surface area. If either are not present, make a new smear.  Causes of Abnormal Values  See Tables 1 and 2.  CRITICAL VALUES  None    (a) (b) (c) (d)  Figure 1.  Proper technique for blood smear preparation.
- score=363.0 | pagina 618 | Flatulenza
- score=358.1 | pagina 1154 | Petecchie, ecchimosi, lividi
- score=354.2 | pagina 630 | BASI
- score=354.2 | pagina 1594 | 1512     Blackwell’s Five-Minute Veterinary Consult    Crossmatch        BASICS TYPE OF SPECIMEN  Blood  TEST EXPLANATION AND RELATED PHYSIOLOGY  •     Performed to detect serologic incompati bility between a possible blood donor and recipient. In contrast with blood typing, which recognizes antigens on RBC membranes, a crossmatch evaluates plasma for the presence of antibodies. •     A major crossmatch, which is of greatest clinical significance, tests for alloantibodies in patient plasma against donor RBCs. The minor crossmatch looks for alloantibodies in donor’s plasma against patient’s RBCs. This is of lesser concern because the donor’s plasma volume is small, particularly in packed RBC products, and is markedly diluted in recipients. •     A tube crossmatching procedure is most often used, with antibodies indicated by subsequent hemolysis or hemagglutination, but its interpretation is subjective and requires some expertise. •     Gel column technology (DiaMed AG, Cressier sur Morat, Switzerland, and Ortho Clinical Diagnostic, NJ, USA) is a simple, sensitive, and standardized crossmatch method, but accessibility is limited. Gel     based and immunochromatographic in     house crossmatching kits are now available for dogs and cats, which facilitates the procedure and the interpretation of results (DMS Laboratories, Flemington, NJ and Alvedia, Limonest, France).  INDICATIONS  Screening blood donors and recipients to assure blood compatibility  CONTRAINDICATIONS  None  POTENTIAL COMPLICATIONS  None  CLIENT EDUCATION  None  BODY SYSTEMS ASSESSED  Hemic, lymphatic, and immune.        SAMPLE SAMPLE COLLECTION  •     1–2 mL of venous blood from donor and recipient. •     A segment from the tubing of the donor blood bag can be used.  SAMPLE HANDLING  •     Collect the patient’s (and possible donor’s) blood into EDTA. •     Stored donor cells are often in citrated phosphate dextrose or citrated phosphate dextrose acetate     1 anticoagulant.  SAMPLE STORAGE  Refrigerate the sample for short     term storage.  SAMPLE STABILITY  •     Whole blood in EDTA—crossmatch within 48–72 hours of blood collection. •     Properly preserved donor blood—stable for 4 weeks after collection if stored at 4°C.  PROTOCOL (STANDARD TUBE CROSSMATCH)  1.     Centrifuge blood (1000 × g   for 5 minutes). Remove the plasma from each sample with a pipette, and transfer the sample to clean, labeled tubes. Note any hemolysis. 2.     Wash RBCs 3 times with 0.9% saline— resuspend 0.25 mL of RBCs in 2–4 mL of saline. Centrifuge for 1 minute, remove the supernatant, repeat the procedure twice, and remove the supernatant. 3.     Resuspend 0.10–0.25 mL of washed RBCs in ≈4.5 mL 0.9% saline to obtain a 3–5% RBC suspension. 4.     For each donor, prepare three tubes labeled major, minor, and recipient auto control. Add to each tube 2 drops (50   μ L) of plasma and 1 drop (25   μ L) of RBC suspension as follows: a.     Major—recipient plasma + donor RBCs. b.     Minor—donor plasma + recipient RBCs. c.     Autocontrol—recipient plasma + recipient RBCs. 5.     Mix gently and incubate for 15–20 minutes at 37°C. 6.     Centrifuge for 15 seconds. 7.     Reading the results—examine the supernatant for hemolysis. Gently resuspend the RBC button by tapping tube and examine for agglutinating clumps. Grade positive hemagglutination reactions as 1+ (fine), 2+ (small), 3+ (large), or 4+ (1 large agglutinate). 8.     If macroscopic agglutination is not observed, examine a drop of resuspended RBCs for microscopic agglutination (100× or 400×). This is of questionable importance. 9.     A positive reaction in the control tube indicates autoantibodies, which complicate the interpretation of other tubes.        INTERPRETATION NORMAL FINDINGS OR RANGE  Compatible crossmatch—the absence of hemolysis or hemagglutination.  ABNORMAL FINDINGS  Incompatible crossmatch—the presence of hemolysis or hemagglutination.  CRITICAL VALUES  None  INTERFERING FACTORS  Drugs That May Alter Results or Interpretation  Drugs That Interfere with Test Methodology  None  Drugs That Alter Physiology  Hydroxyethyl starch solution (hetastarch) can lead to rouleaux, which can be mistaken for agglutination. Rouleaux can be distinguished from true agglutination if RBC clusters disperse with the addition of saline.  Disorders That May Alter Results  Persistent autoagglutination, such as in immune     mediated hemolytic anemia, precludes crossmatching because such samples always appear incompatible.  Collection Techniques or Handling That May Alter Results  Severe hemolysis may preclude crossmatch testing.  Influence of Signalment  Species  •     Dogs—first     time transfusions are considered safe without prior crossmatching since dogs do not have clinically significant naturally     occurring alloantibodies. Although mild immunologic incompatibilities have been documented in transfusion     naive dogs (crossmatch weakly incompatible), their clinical importance requires further investigation. •     Cats—both AB     blood typing and cross matching are recommended in all cats, even with the first transfusion, as 15–19% of cats have naturally occurring antibodies against RBC antigens outside of the AB system, although their clinical importance is unclear.  Breed  •     Dogs—previously transfused crossmatch    incompatible Dalmatian, Doberman pinschers and shih tzu are at great risk of Dal    incompatibility (due to an increased frequency of Dal     negative dogs in these breeds). •     Cats—because of the increased prevalence of type B cats in certain breeds (e.g., Abyssinian, Devon Rex, exotic shorthair), A     B incompatibility is more frequently encountered in those breeds.  Age  None  Gender  None  Pregnancy  •     Dogs—unlike women, bitches do not become sensitized to RBC antigens, and subsequently produce alloantibodies, during gestation. •     Cats—unknown.
- score=353.5 | pagina 1630 | 1548     Blackwell’s Five-Minute Veterinary Consult          BASICS TYPE OF SPECIMEN  Whole blood (anticoagulated with EDTA).  TEST EXPLANATION AND RELATED PHYSIOLOGY  •     Performed when erythrocytes are aggregated (clusters of grapes) or stacked (similar to coins) on a blood smear. This finding indicates erythrocyte rouleaux or agglutination:    ◦   Rouleaux occurs due to interactions of red blood cells with plasma proteins such as fibrinogen.    ◦   Agglutination is caused by presence of antibodies (usually IgM) on surface of red cells, forming bridges between one another and spontaneously aggregating. Most commonly associated with immune- mediated hemolytic anemia (IMHA). •     When saline agglutination test is performed, rouleaux will disperse in the presence of saline but agglutination will not.  INDICATIONS  Differentiate erythrocyte rouleaux from antibody-mediated agglutination.  CONTRAINDICATIONS  None  POTENTIAL COMPLICATIONS  None  CLIENT EDUCATION  Negative saline agglutination test does not rule out IMHA.  BODY SYSTEMS ASSESSED  Hemic/immune.        SAMPLE SAMPLE COLLECTION  One drop of whole blood and 4 drops of sterile 0.9% saline are required.  SAMPLE HANDLING  •     Saline should be between 23 and 37°C; collect blood into EDTA and observe for agglutination on microscope slide.  SAMPLE STORAGE  Test should be interpreted immediately.  SAMPLE STABILITY  •     EDTA-anticoagulated blood:    ◦   Several hours at room temperature.    ◦   1 day at 2–8°C (refrigerated).  PROTOCOL  •     There is no standardized protocol for this test. •     Add a drop of whole blood to a microscope slide. •     Dilute this drop of blood by adding four drops of saline. •     Rock slide gently back and forth before examining it macroscopically and micro  -   scopically for agglutination. Cover slip recommended for microscopic evaluation. •     True agglutination will continue to form aggregates that appear similar to clusters of grapes in the presence of saline. Rouleaux will be dispersed by saline and no aggregation will be observed. •     Additional saline can be added if there is concern that an insufficient amount was added in order to rule out rouleaux. •     For inconclusive results, washing erythrocytes 3 times in a 1:4 ratio is recommended to confirm persistent aggregation.        INTERPRETATION NORMAL FINDINGS OR RANGE  Lack of macroscopic or microscopic aggregation.  ABNORMAL FINDINGS  Persistent aggregation with addition of saline.  CRITICAL VALUES  None  INTERFERING FACTORS  Drugs That May Alter Results or Interpretation  Treatment with corticosteroids may result in false-negative results.  Disorders That May Alter Results  •     Animals occasionally have naturally occurring anti-erythrocyte antibodies, causing a positive result; however, these animals are not generally anemic and clinical history is important to differentiate normal from pathologic agglutination. •     Cold agglutinins may not precipitate at the temperature of test and result in false-negative result.  Collection Techniques or Handling That May Alter Results  •     Inadequate amount of saline may not disperse rouleaux (false positive). •     Overdilution with saline may cause dispersion of agglutination (false negative). •     Letting dilution sit for too long before interpretation may result in false-negative results if antibodies are of low affinity.  Influence of Signalment  Species  Cats can exhibit more rouleaux in health than dogs; it is recommended to add more saline when performing this test in cats.  Breed  IMHA is more common in some dog breeds (e.g., cocker spaniels, English springer spaniels, Old English sheepdogs).  Age  None  Sex  None  Pregnancy  None  LIMITATIONS OF TEST  •     Lack of standardized protocol makes interpretation and reproducibility difficult. •     Cannot always differentiate between rouleaux and autoagglutination, particularly if antibodies causing agglutination are of low affinity and easily dispersed. •     Rouleaux and agglutination may be present at the same time.  Valid If Run in Human Lab?  Yes  CAUSES OF ABNORMAL FINDINGS  •     IMHA. •     Neoplasia. •     Infectious disease. •     Toxicities (e.g., bee sting envenomation). •     Drug reaction. •     Systemic lupus erythematosus. •     Alloimmune hemolytic anemia.  CLINICAL PERSPECTIVE  •     Some clinical pathologists do not endorse this test due to lack of standardization of protocol and interpretation. •     Some cases of IMHA do not display macroscopic or microscopic agglutination. •     Not a standalone test for diagnosis of IMHA; requires proper interpretation of history, physical exam, complete blood count (CBC) with blood smear review, biochemical profile, ± Coombs’ testing.        MISCELLANEOUS ANCILLARY TESTS  A Coombs’ test is not indicated if saline agglutination is positive as it would be expected to be positive as well.  SYNONYMS  Saline dispersion test.  Saline Agglutination Test

**Termini distintivi (campione)**
- `separatore`: doc=69 | baseline=0 | rapporto~69.0
- `argomenti`: doc=504 | baseline=7 | rapporto~63.0
- `prospettiva`: doc=266 | baseline=4 | rapporto~53.2
- `garza`: doc=53 | baseline=0 | rapporto~53.0
- `prasse`: doc=51 | baseline=0 | rapporto~51.0
- `nome`: doc=251 | baseline=4 | rapporto~50.2
- `radiofarmaco`: doc=48 | baseline=0 | rapporto~48.0
- `bips`: doc=91 | baseline=1 | rapporto~45.5
- `congelare`: doc=91 | baseline=1 | rapporto~45.5
- `predittivi`: doc=170 | baseline=3 | rapporto~42.5
- `diaglab`: doc=42 | baseline=0 | rapporto~42.0
- `telescopio`: doc=41 | baseline=0 | rapporto~41.0

**Frequenze termini chiave (per 100k parole)**

| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |
|---|---:|---:|---:|---:|---:|
| `ortoped` | 15 | 3.1 | 19 | 2.2 | 1.4 |
| `frattur` | 33 | 6.8 | 140 | 16.0 | 0.4 |
| `osteosint` | 0 | 0.0 | 0 | 0.0 | 0.0 |
| `tibia` | 11 | 2.3 | 21 | 2.4 | 0.9 |
| `femor` | 23 | 4.7 | 63 | 7.2 | 0.7 |
| `placc` | 7 | 1.4 | 116 | 13.2 | 0.1 |
| `vite` | 76 | 15.7 | 292 | 33.3 | 0.5 |
| `chiod` | 2 | 0.4 | 5 | 0.6 | 0.7 |
| `legament` | 31 | 6.4 | 66 | 7.5 | 0.8 |
| `crociat` | 71 | 14.7 | 61 | 7.0 | 2.1 |
| `lussaz` | 15 | 3.1 | 133 | 15.2 | 0.2 |
| `artros` | 53 | 10.9 | 50 | 5.7 | 1.9 |

## World Small Animal Veterinary Association Global Dental Guidelines

- Base: `J of Small Animal Practice - 2020 - Niemiec - World Small Animal Veterinary Association Global Dental Guidelines`
- File: `J of Small Animal Practice - 2020 - Niemiec - World Small Animal Veterinary Association Global Dental Guidelines_chunk_001_tradotto_it.json`
- Categoria: **odontoiatria**
- Pagine: **126**
- Parole (stima): **80,724**
- Metadata: author=None, creationDate=D:20200720194738+05'30', modificationDate=D:20260204075008-08'00', producer=Adobe PDF Library 15.0; modified using iText 4.2.0 by 1T3XT

**Match più vicini nel DB esistente (top 8)**
- score=224.5 | pagina 944 | Malocclusioni scheletriche e dentali
- score=215.4 | pagina 448 | Cisti dentigera
- score=205.6 | pagina 1146 | online Malattia parodontale (continua)
- score=201.8 | pagina 1380 | Meningite-arterite sensibile agli steroidi: cani
- score=198.1 | pagina 1424 | Formazione/struttura dei denti, anormale
- score=196.7 | pagina 1282 | Rinite e sinusite (continua)
- score=196.0 | pagina 580 | Osteite alveolare felina
- score=193.6 | pagina 446 | Carie dentale

**Termini distintivi (campione)**
- `niemiec`: doc=192 | baseline=0 | rapporto~192.0
- `journal`: doc=355 | baseline=1 | rapporto~177.5
- `commons`: doc=125 | baseline=0 | rapporto~125.0
- `creative`: doc=124 | baseline=0 | rapporto~124.0
- `onlinelibrary`: doc=246 | baseline=1 | rapporto~123.0
- `cochraneitalia`: doc=122 | baseline=0 | rapporto~122.0
- `jsap`: doc=126 | baseline=1 | rapporto~63.0
- `regole`: doc=126 | baseline=1 | rapporto~63.0
- `articoli`: doc=126 | baseline=1 | rapporto~63.0
- `regolati`: doc=125 | baseline=1 | rapporto~62.5
- `terms`: doc=124 | baseline=1 | rapporto~62.0
- `wsava`: doc=153 | baseline=2 | rapporto~51.0

**Frequenze termini chiave (per 100k parole)**

| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |
|---|---:|---:|---:|---:|---:|
| `dent` | 1470 | 1821.0 | 2171 | 247.6 | 7.4 |
| `periodont` | 32 | 39.6 | 17 | 1.9 | 20.4 |
| `parodont` | 368 | 455.9 | 55 | 6.3 | 72.7 |
| `placc` | 163 | 201.9 | 116 | 13.2 | 15.3 |
| `tartar` | 58 | 71.8 | 6 | 0.7 | 105.0 |
| `gengiv` | 303 | 375.4 | 90 | 10.3 | 36.6 |
| `estraz` | 142 | 175.9 | 51 | 5.8 | 30.2 |
| `radiograf` | 217 | 268.8 | 566 | 64.6 | 4.2 |
| `anest` | 259 | 320.8 | 269 | 30.7 | 10.5 |
| `stadio` | 31 | 38.4 | 115 | 13.1 | 2.9 |
| `grado` | 24 | 29.7 | 257 | 29.3 | 1.0 |
| `resorb` | 0 | 0.0 | 0 | 0.0 | 0.0 |

## GUIDELINES FOR THE VACCINATION OF DOGS AND CATS

- Base: `JSAP-57-E1`
- File: `JSAP-57-E1_chunk_001_tradotto_it.json`
- Categoria: **vaccinazioni**
- Pagine: **45**
- Parole (stima): **39,933**
- Metadata: author=Garth Stewart, creationDate=D:20151225144756+05'30', modificationDate=D:20151231105814+05'30', producer=Acrobat Distiller 7.0 (Windows)

**Match più vicini nel DB esistente (top 8)**
- score=236.8 | pagina 298 | Infezioni da coronavirus canino
- score=230.5 | pagina 910 | Leptospirosi
- score=224.2 | pagina 908 | Leishmaniosi
- score=203.5 | pagina 294 | Infezioni da coronavirus canino
- score=201.8 | pagina 432 | Eruzioni cutanee da farmaci
- score=192.9 | pagina 584 | Infezione da herpesvirus felino (continua)
- score=191.7 | pagina 296 | Infezioni da coronavirus canino
- score=191.7 | pagina 670 | Filariosi cardiopolmonare: gatti

**Termini distintivi (campione)**
- `journal`: doc=110 | baseline=1 | rapporto~55.0
- `rivaccinazione`: doc=72 | baseline=1 | rapporto~36.0
- `wsava`: doc=70 | baseline=2 | rapporto~23.3
- `gennaio`: doc=45 | baseline=1 | rapporto~22.5
- `vaccinali`: doc=20 | baseline=0 | rapporto~20.0
- `adiuvati`: doc=19 | baseline=0 | rapporto~19.0
- `ucciso`: doc=19 | baseline=0 | rapporto~19.0
- `richiamo`: doc=37 | baseline=1 | rapporto~18.5
- `uccisi`: doc=37 | baseline=1 | rapporto~18.5
- `sierogruppi`: doc=17 | baseline=0 | rapporto~17.0
- `vaccini`: doc=462 | baseline=27 | rapporto~16.5
- `core`: doc=131 | baseline=7 | rapporto~16.4

**Frequenze termini chiave (per 100k parole)**

| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |
|---|---:|---:|---:|---:|---:|
| `vaccin` | 1379 | 3453.3 | 231 | 26.3 | 131.1 |
| `core` | 131 | 328.0 | 28 | 3.2 | 102.7 |
| `non core` | 13 | 32.6 | 1 | 0.1 | 285.4 |
| `richiamo` | 37 | 92.7 | 2 | 0.2 | 406.1 |
| `booster` | 0 | 0.0 | 2 | 0.2 | 0.0 |
| `cucciol` | 140 | 350.6 | 268 | 30.6 | 11.5 |
| `gattin` | 66 | 165.3 | 149 | 17.0 | 9.7 |
| `trienn` | 5 | 12.5 | 0 | 0.0 | ∞ |
| `titol` | 45 | 112.7 | 123 | 14.0 | 8.0 |
| `anticorp` | 123 | 308.0 | 199 | 22.7 | 13.6 |
| `rabbia` | 52 | 130.2 | 39 | 4.4 | 29.3 |
| `leptos` | 39 | 97.7 | 82 | 9.4 | 10.4 |
| `parvo` | 41 | 102.7 | 98 | 11.2 | 9.2 |
| `cimur` | 20 | 50.1 | 63 | 7.2 | 7.0 |
| `panleuco` | 17 | 42.6 | 32 | 3.7 | 11.7 |

## Endoscopic, Biopsy, and Histopathologic Guidelines for the Evaluation of Gastrointestinal Inflammation in Companion Animals

- Base: `Veterinary Internal Medicine - 2010 -  - Endoscopic  Biopsy  and Histopathologic Guidelines for the Evaluation of (2)`
- File: `Veterinary Internal Medicine - 2010 -  - Endoscopic  Biopsy  and Histopathologic Guidelines for the Evaluation of (2)_chunk_001_tradotto_it.json`
- Categoria: **endoscopia/biopsia**
- Pagine: **17**
- Parole (stima): **12,729**
- Metadata: author=None, creationDate=D:20091222221941+05'30', modificationDate=D:20260204074930-08'00', producer=Acrobat Distiller 8.1.0 (Windows); modified using iText 4.2.0 by 1T3XT

**Match più vicini nel DB esistente (top 8)**
- score=161.5 | pagina 486 | online Diarrea cronica - Gatti (continua)
- score=154.1 | pagina 488 | online Diarrea cronica—Cani (continua)
- score=147.6 | pagina 638 | Gastroenterite eosinofila
- score=145.3 | pagina 1344 | Disbiosi dell'intestino tenue
- score=143.2 | pagina 366 | Enterotossicosi da clostridi
- score=142.6 | pagina 632 | BASI
- score=142.4 | pagina 854 | Enteropatia immunoproliferativa dei Basenji
- score=138.5 | pagina 382 | Colite e proctite

**Termini distintivi (campione)**
- `onlinelibrary`: doc=32 | baseline=1 | rapporto~16.0
- `cochraneitalia`: doc=16 | baseline=0 | rapporto~16.0
- `creative`: doc=16 | baseline=0 | rapporto~16.0
- `commons`: doc=16 | baseline=0 | rapporto~16.0
- `terms`: doc=16 | baseline=1 | rapporto~8.0
- `regole`: doc=16 | baseline=1 | rapporto~8.0
- `articoli`: doc=16 | baseline=1 | rapporto~8.0
- `regolati`: doc=16 | baseline=1 | rapporto~8.0
- `wsava`: doc=19 | baseline=2 | rapporto~6.3
- `licenza`: doc=16 | baseline=2 | rapporto~5.3
- `scaricato`: doc=15 | baseline=2 | rapporto~5.0
- `library`: doc=32 | baseline=6 | rapporto~4.6

**Frequenze termini chiave (per 100k parole)**

| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |
|---|---:|---:|---:|---:|---:|
| `endosc` | 72 | 565.6 | 115 | 13.1 | 43.1 |
| `biops` | 56 | 439.9 | 507 | 57.8 | 7.6 |
| `istopat` | 47 | 369.2 | 163 | 18.6 | 19.9 |
| `campion` | 62 | 487.1 | 380 | 43.3 | 11.2 |
| `duoden` | 36 | 282.8 | 113 | 12.9 | 21.9 |
| `ileo` | 4 | 31.4 | 65 | 7.4 | 4.2 |
| `colon` | 29 | 227.8 | 288 | 32.9 | 6.9 |
| `gastr` | 128 | 1005.6 | 1696 | 193.5 | 5.2 |
| `infiammaz` | 37 | 290.7 | 409 | 46.7 | 6.2 |
| `enterit` | 5 | 39.3 | 172 | 19.6 | 2.0 |

## Nutritional Assessment Guidelines

- Base: `WSAVA-Nutrition-Assessment-Guidelines-2011-JSAP`
- File: `WSAVA-Nutrition-Assessment-Guidelines-2011-JSAP_chunk_001_tradotto_it.json`
- Categoria: **nutrizione**
- Pagine: **12**
- Parole (stima): **6,993**
- Metadata: author=lw, creationDate=D:20110606143428+05'30', modificationDate=D:20110607100351-04'00', producer=PDFlib PLOP 2.0.0p6 (SunOS)/Acrobat Distiller 7.0.5 (Windows)

**Match più vicini nel DB esistente (top 8)**
- score=135.0 | pagina 1104 | Fallimento ovulatorio
- score=132.4 | pagina 1068 | Obesità
- score=129.6 | pagina 176 | Anoressia
- score=124.8 | pagina 1192 | Polifagia (continua)
- score=119.0 | pagina 632 | BASI
- score=118.4 | pagina 618 | Flatulenza
- score=117.5 | pagina 562 | Insufficienza pancreatica esocrina
- score=117.4 | pagina 470 | Comportamento distruttivo e di graffio: gatti

**Termini distintivi (campione)**
- `journal`: doc=11 | baseline=1 | rapporto~5.5
- `wsava`: doc=15 | baseline=2 | rapporto~5.0
- `giugno`: doc=12 | baseline=2 | rapporto~4.0
- `aafco`: doc=10 | baseline=2 | rapporto~3.3
- `nutrienti`: doc=14 | baseline=11 | rapporto~1.2
- `punteggio`: doc=14 | baseline=12 | rapporto~1.1
- `nutrizionali`: doc=26 | baseline=30 | rapporto~0.8
- `alimenti`: doc=32 | baseline=42 | rapporto~0.7
- `nutrizionale`: doc=43 | baseline=59 | rapporto~0.7
- `http`: doc=24 | baseline=41 | rapporto~0.6
- `alimentazione`: doc=45 | baseline=80 | rapporto~0.6
- `nutrizione`: doc=15 | baseline=36 | rapporto~0.4

**Frequenze termini chiave (per 100k parole)**

| Termine | Fonte (count) | Fonte (/100k) | Baseline (count) | Baseline (/100k) | Rapporto |
|---|---:|---:|---:|---:|---:|
| `nutriz` | 86 | 1229.8 | 186 | 21.2 | 58.0 |
| `body condition` | 1 | 14.3 | 9 | 1.0 | 13.9 |
| `condizione corporea` | 8 | 114.4 | 17 | 1.9 | 59.0 |
| `bcs` | 21 | 300.3 | 58 | 6.6 | 45.4 |
| `muscle condition` | 0 | 0.0 | 1 | 0.1 | 0.0 |
| `mcs` | 12 | 171.6 | 2 | 0.2 | 752.2 |
| `peso` | 7 | 100.1 | 440 | 50.2 | 2.0 |
| `obes` | 5 | 71.5 | 109 | 12.4 | 5.8 |
| `screen` | 17 | 243.1 | 128 | 14.6 | 16.7 |
| `dieta` | 39 | 557.7 | 483 | 55.1 | 10.1 |

---
Nota: questo report confronta *frequenze e overlap testuale*; non è un'analisi clinica né valida la correttezza delle raccomandazioni.