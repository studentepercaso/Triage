# Verifica integrazione UE v5.1

- Data: 2026-02-23
- File verificato: `dati_ottimizzati_v5_1.json`
- Voci totali: **1203**
- Appendici totali: **227**

## Conformit? strutturale
- Voci con sezione `AGGIORNAMENTI_UE` ancora presente: **0**
- Voci con integrazione inline: **90**
- Appendici con integrazione inline: **0**
- Marker inline totali: **136**
- Bullet inline totali: **462**
- Blocchi inline senza bullet categoria: **0**
- Sezioni integrate per voce: media **1.51**, max **3**

## Distribuzione
- Sezioni target (top):
  - `PROCEDURE_DIAGNOSTICHE`: 59
  - `PREVENZIONE`: 21
  - `RISULTATI_PATOLOGICI`: 20
  - `FOLLOW_UP`: 16
  - `DIETA`: 12
  - `DIAGNOSTICA_IMMAGINI`: 8
- Categorie in voci:
  - `ENDOSCOPIA/BIOPSIA`: 225
  - `VACCINAZIONI`: 126
  - `NUTRIZIONE`: 61
  - `ODONTOIATRIA`: 50
- Voci con >1 categoria inline: **6**

## Coerenza euristica
- Possibili casi da review manuale (euristica sul nome): **34**
  - `carcinoma-a-cellule-squamose-lingua` | Carcinoma a cellule squamose, lingua | ODONTOIATRIA_without_name_cue | sezioni=['DIAGNOSTICA_IMMAGINI', 'PROCEDURE_DIAGNOSTICHE'] | categorie=['ODONTOIATRIA']
  - `congenital-and-developmental-renal-diseases` | Congenital and Developmental Renal Diseases | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `dilatazione-gastrica-e-sindrome-del-volvolo` | Dilatazione gastrica e sindrome del volvolo | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disbiosi-dell-intestino-tenue` | Disbiosi dell'intestino tenue | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-alopeciacani` | Alopecia—Cani | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-alopeciagatti` | Alopecia—Gatti | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-ipoglicemia` | Ipoglicemia | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-pancreatitecani` | Pancreatite—Cani | ENDOSCOPIA_without_name_cue | sezioni=['RISULTATI_PATOLOGICI', 'PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-pancreatitegatti` | Pancreatite—Gatti | ENDOSCOPIA_without_name_cue | sezioni=['RISULTATI_PATOLOGICI', 'PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-rigurgito` | Rigurgito | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disponibile-tosse` | Tosse | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disturbi-della-motilita-gastrica` | Disturbi della motilità gastrica | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `disturbo-dell-articolazione-temporo-mandibolare` | Disturbo dell'articolazione temporo-mandibolare | ODONTOIATRIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ODONTOIATRIA']
  - `eosinofilia` | Eosinofilia | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `eosinophilia` | Eosinophilia | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `fibrosarcoma-osso` | Fibrosarcoma, osso | ODONTOIATRIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ODONTOIATRIA']
  - `fratture-mandibolari` | Maxillary and Mandibular Fractures | ODONTOIATRIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ODONTOIATRIA']
  - `fratture-mascellari-e-mandibolari` | Fratture mascellari e mandibolari | ODONTOIATRIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE'] | categorie=['ODONTOIATRIA']
  - `gastrite-cronica` | Gastrite cronica | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI'] | categorie=['ENDOSCOPIA/BIOPSIA']
  - `infezioni-da-coronavirus-canino` | Infezioni da coronavirus canino | ENDOSCOPIA_without_name_cue | sezioni=['PROCEDURE_DIAGNOSTICHE', 'RISULTATI_PATOLOGICI', 'PREVENZIONE'] | categorie=['ENDOSCOPIA/BIOPSIA', 'VACCINAZIONI']

## Note
- La verifica ? semantica euristica; la validazione clinica finale resta al veterinario.
- Gli aggiornamenti sono in blocco inline e hanno priorit? esplicita in caso di conflitto.
