const $ = (id) => document.getElementById(id);

const state = {
  datasetUrl: "",
  mode: "all",
  query: "",
  limit: 50,
  section: "",
  type: "all",
  autoSearch: true,
  db: null,
  entries: [],
  normalized: [],
  lastResults: [],
  lastQueryNorm: "",
  activeIndex: null,
  entryByIdx: new Map(),
  symptomDf: new Map(),
  symptomPhraseDf: new Map(),
  symptomN: 0,
  patients: [],
  patientCases: [],
  duePatientCases: [],
  activePatientId: "",
  activeCaseId: "",
  caseSyncTimer: null,
  dashboardRefreshTimer: null,
  interactive: {
    active: false,
    species: "all",
    age: "all",
    sex: "all",
    sizeFilter: "all",
    breedFilter: "",
    firstSymptom: "",
    firstSymptomNorm: "",
    firstSymptomTokens: [],
    durationBucket: "unknown",
    severityLevel: "unknown",
    candidateIdxs: [],
    asked: new Set(),
    history: [],
    present: [],
    presentNorms: new Set(),
    absent: [],
    absentNorms: new Set(),
    tokenWeightByNorm: new Map(),
    currentQuestion: null,
    confidenceByIdx: new Map(),
    probabilityByIdx: new Map(),
    logScoreByIdx: new Map(),
  },
};

const runtimeGlobal = typeof globalThis === "object" ? globalThis : {};
const runtimeLocation = runtimeGlobal.location && typeof runtimeGlobal.location === "object" ? runtimeGlobal.location : null;
const rawAppConfig = runtimeGlobal.VETAPP_CONFIG && typeof runtimeGlobal.VETAPP_CONFIG === "object" ? runtimeGlobal.VETAPP_CONFIG : {};

function trimConfigText(value) {
  return (value ?? "").toString().trim();
}

function buildApiUrl(path) {
  const cleanPath = (path ?? "").toString().trim();
  if (!cleanPath) return "";
  const normalizedPath = cleanPath.startsWith("/") ? cleanPath : `/${cleanPath}`;
  const base = trimConfigText(rawAppConfig.apiBaseUrl).replace(/\/+$/, "");
  return base ? `${base}${normalizedPath}` : normalizedPath;
}

const inferredMobileShell =
  rawAppConfig.mobileMode === true ||
  !!runtimeGlobal.Capacitor ||
  runtimeLocation?.protocol === "file:" ||
  runtimeLocation?.protocol === "capacitor:";

const APP_RUNTIME = Object.freeze({
  mobileMode: inferredMobileShell,
  useServerApi: typeof rawAppConfig.useServerApi === "boolean" ? rawAppConfig.useServerApi : !inferredMobileShell,
  apiBaseUrl: trimConfigText(rawAppConfig.apiBaseUrl).replace(/\/+$/, ""),
  defaultDatasetUrl:
    trimConfigText(rawAppConfig.datasetUrl) ||
    (inferredMobileShell
      ? "./data/current-dataset.json"
      : "../veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"),
  defaultDatasetLabel:
    trimConfigText(rawAppConfig.datasetLabel) ||
    (inferredMobileShell ? "Bundle mobile locale" : "V7 inline + farmaci IT (repair full + linee guida web)"),
  enableServiceWorker: rawAppConfig.enableServiceWorker === true,
  hideExternalLinks: rawAppConfig.hideExternalLinks === true || inferredMobileShell,
});

const INLINE_UPDATES_MARKER = "[AGGIORNAMENTI_UE_INLINE]";
const INLINE_SECTION_MARKER_RX = /\[[A-Z_]+\]/g;
const DEFAULT_DATASET_URL = APP_RUNTIME.defaultDatasetUrl;
const DEFAULT_DATASET_LABEL = APP_RUNTIME.defaultDatasetLabel;
const DEFAULT_MODE = "all";
const DEFAULT_TYPE = "all";
const DEFAULT_LIMIT = "50";
const SUPPORT_SECTION_KEYS = new Set([
  "ABBREVIAZIONI",
  "ATTIVITA",
  "CARATTERISTICHE_ECG",
  "FOLLOW_UP",
  "MISCELLANEA",
  "POSSIBILI_INTERAZIONI",
  "PROGNOSI",
  "VEDERE_ANCHE",
]);
const SUPPORT_SECTION_TRIM_KEYS = new Set(["ABBREVIAZIONI", "MISCELLANEA", "PROGNOSI", "VEDERE_ANCHE"]);
const SUPPORT_SECTION_TAIL_MARKER_RX =
  /\b(?:RISORSE INTERNET|INTERNET RESOURCES|Lettura consigliata|Lettura suggerita|Suggested Reading|Angolo di lettura consigliato|Autore|Autori|Redattore consulente|Ringraziamenti|Author|Authors|Consulting Editor|Acknowledgments?)\b/i;
const RESIDUAL_SUPPORT_ENGLISH_WORDS = new Set([
  "the",
  "and",
  "with",
  "for",
  "from",
  "into",
  "during",
  "between",
  "people",
  "kitten",
  "disease",
  "diseases",
  "syndrome",
  "reading",
  "resources",
  "author",
  "authors",
  "editor",
  "acute",
  "chronic",
  "feline",
  "canine",
  "gastrointestinal",
  "respiratory",
  "pregnancy",
  "fertility",
  "breeding",
  "conditions",
  "associated",
  "synonyms",
  "monitor",
  "confirm",
  "restricted",
  "avoid",
  "stress",
  "activity",
  "stimuli",
  "defensive",
  "socialization",
  "sensitive",
  "period",
  "weeks",
  "human",
  "humans",
  "disturbances",
  "eosinophilia",
  "virus",
  "pressure",
  "ratio",
  "drug",
  "hormone",
  "insufficiency",
]);
const SIGNS_SECTION_KEYS = ["SEGNI_CLINICI", "SIGNS"];
const HISTORY_SECTION_KEYS = ["ANAMNESI", "HISTORICAL FINDINGS"];
const PHYSICAL_SECTION_KEYS = ["ESAME_OBIETTIVO", "PHYSICAL EXAMINATION FINDINGS"];
const DIFFERENTIAL_SECTION_KEYS = ["DIAGNOSI_DIFFERENZIALE", "DIFFERENTIAL DIAGNOSIS", "DISEASE DIFFERENTIALS"];
const SIGNALMENT_SECTION_KEYS = ["SEGNALAZIONE", "SIGNALMENT"];
const PREVALENCE_SECTION_KEYS = ["INCIDENZA/PREVALENZA", "INCIDENZA_PREVALENZA", "INCIDENCE/PREVALENCE"];
const EXAM_SECTION_KEYS = [
  "ESAMI_EMATOCHIMICI_URINE",
  "CBC/BIOCHEMISTRY/URINALYSIS",
  "ALTRI_TEST_LABORATORIO",
  "OTHER LABORATORY TESTS",
  "PROCEDURE_DIAGNOSTICHE",
  "DIAGNOSTIC PROCEDURES",
  "DIAGNOSTICA_IMMAGINI",
  "IMAGING",
];
const EXAM_HINT_WORDS = [
  "esame",
  "test",
  "emocromo",
  "biochim",
  "urina",
  "urin",
  "ecografia",
  "radiograf",
  "imaging",
  "ecg",
  "pressione",
  "pcr",
  "coltura",
  "citologia",
  "biops",
  "agoaspir",
  "endoscop",
  "profilo",
  "elettrol",
  "creatinin",
  "urea",
  "bilirubin",
  "coagul",
  "sediment",
  "diagnostic",
];
const EXAM_SUGGESTION_ID_PREFIX = "exam::";
const EXAM_FINDING_HINT_RX =
  /\b(mostra|mostrano|rivela|rivelano|evidenzia|evidenziano|indica|indicano|compatibile|compatibili|pattern|segni?|presenza|assenza|positivo|negativo|normale|normali|anemia|leucocitosi|neutrofilia|linfocitosi|trombocitopenia|proteinuria|ematuria|piuria|batteri|massa|masse|versamento|effusione|edema|consolidamento|dilatazione|dilatata|dilatato|ispessimento|ingrossamento|cardiomegalia|fratture|lisi|ostruzione|metastasi|metastatico|iper|ipo|aument|ridott)\b/;
const EXAM_NON_ACTIONABLE_RX =
  /\b(raramente necessaria|non sensibile|insensibil|di valore limitato|valore limitato|difficile diagnosticare|radiograficamente silente|evidente radiograficamente|reperti radiografici)\b/;
const EXAM_CANONICAL_DEFINITIONS = [
  {
    id: "lab_base",
    label: "Emocromo + biochimica + urine",
    patterns: [
      ["emocromo", "biochim"],
      ["cbc", "bioch"],
      ["emocromo", "urine"],
      ["cbc", "urinalysis"],
    ],
    contextTokens: [
      "anemia",
      "leucoc",
      "neutro",
      "piastrin",
      "azot",
      "creatinin",
      "urea",
      "elettrol",
      "bilirubin",
      "proteinuria",
      "ematuria",
      "piuria",
      "cilindr",
    ],
    fallbackFindings: [
      "anemia, leucocitosi o trombocitopenia",
      "azotemia, elettroliti o enzimi epatici alterati",
      "proteinuria, ematuria, piuria o alterazioni del sedimento urinario",
    ],
    negativeFallback: "assenza di alterazioni ematologiche, biochimiche o urinarie rilevanti",
  },
  {
    id: "emocromo",
    label: "Emocromo",
    patterns: ["emocromo", "cbc", "complete blood count"],
    contextTokens: ["anemia", "leucoc", "neutro", "linfoc", "eosino", "piastrin", "ematocrito", "reticol"],
    fallbackFindings: ["anemia o emoconcentrazione", "leucocitosi/leucopenia", "trombocitopenia o risposta infiammatoria"],
    negativeFallback: "emocromo senza alterazioni coerenti con il ramo positivo",
  },
  {
    id: "biochimica",
    label: "Profilo biochimico",
    patterns: ["biochim", "serum chemistry", "chemistry", "chimica clinica"],
    contextTokens: ["creatinin", "urea", "bilirubin", "alt", "alp", "ast", "albumin", "globulin", "elettrol", "glucos"],
    fallbackFindings: ["enzimi epatici o bilirubina", "azotemia/creatinina", "elettroliti o proteine plasmatiche alterate"],
    negativeFallback: "biochimica senza alterazioni di supporto per il ramo positivo",
  },
  {
    id: "urine",
    label: "Analisi urine",
    patterns: ["analisi delle urine", "urinalysis", "urine", "sedimento urin"],
    contextTokens: ["proteinuria", "ematuria", "piuria", "isostenuria", "batteri", "cilindr", "densita", "cristall"],
    fallbackFindings: ["proteinuria o ematuria", "piuria/batteriuria", "alterazioni di densità o sedimento"],
    negativeFallback: "urine senza i reperti attesi del ramo positivo",
  },
  {
    id: "radiografia_toracica",
    label: "Radiografia toracica",
    patterns: [
      ["radiograf", "torac"],
      ["thoracic", "radiograph"],
      ["chest", "radiograph"],
    ],
    contextTokens: [
      "polmon",
      "alveol",
      "interstiz",
      "bronch",
      "pleur",
      "versamento",
      "effus",
      "cardi",
      "mediast",
      "megaesofag",
      "aspiration",
      "massa",
      "metastas",
      "consolid",
      "atelett",
      "nodul",
    ],
    fallbackFindings: [
      "pattern polmonare/interstiziale o consolidamento",
      "versamento pleurico, edema o cardiomegalia",
      "masse, metastasi, megaesofago o deviazioni tracheali",
    ],
    negativeFallback: "torace senza i reperti attesi del ramo positivo",
  },
  {
    id: "radiografia_addominale",
    label: "Radiografia addominale",
    patterns: [
      ["radiograf", "addom"],
      ["abdominal", "radiograph"],
    ],
    contextTokens: ["massa", "occlus", "ostru", "gas", "dilata", "epatomeg", "splenomeg", "corpo estraneo", "calcoli"],
    fallbackFindings: [
      "distensione da gas o livelli anomali",
      "massa/organomegalia o corpi estranei",
      "calcoli, ostruzioni o perdita di dettaglio sieroso",
    ],
    negativeFallback: "addome senza reperti radiografici coerenti con il ramo positivo",
  },
  {
    id: "ecografia_addominale",
    label: "Ecografia addominale",
    patterns: [
      ["ecograf", "addom"],
      ["abdominal", "ultrasound"],
      ["abdominal", "ultrason"],
    ],
    contextTokens: ["massa", "linfonod", "liquido", "versamento", "pancreat", "fegat", "rene", "milza", "ispessimento", "ostru"],
    fallbackFindings: [
      "masse, linfonodi o organomegalie",
      "liquido libero o alterazioni di parenchima",
      "ispessimenti, pancreatite o ostruzioni",
    ],
    negativeFallback: "ecografia senza reperti addominali di supporto per il ramo positivo",
  },
  {
    id: "ecocardiografia",
    label: "Ecocardiografia",
    patterns: [
      "ecocardiograf",
      ["ecografia", "doppler"],
      ["cardiac", "ultrasound"],
      ["doppler", "cardiac"],
    ],
    contextTokens: ["ipertension", "atrio", "ventricol", "rigurgito", "dilata", "flusso", "cardiaco", "effusione"],
    fallbackFindings: [
      "dilatazione camere, funzione sistolica/diastolica",
      "rigurgiti o flussi Doppler anomali",
      "segni di ipertensione polmonare o effusione",
    ],
    negativeFallback: "eco cardiaca senza il pattern atteso del ramo positivo",
  },
  {
    id: "ecg",
    label: "ECG",
    patterns: ["ecg", "elettrocardi", "electrocardi"],
    contextTokens: ["aritm", "tachic", "bradic", "complessi", "ritmo", "blocco", "conduzion"],
    fallbackFindings: ["aritmie o disturbi di conduzione", "tachicardia/bradicardia inappropriate"],
    negativeFallback: "ECG senza aritmie o alterazioni del ritmo coerenti con il ramo positivo",
  },
  {
    id: "citologia",
    label: "Citologia / agoaspirato",
    patterns: ["citologia", "agoaspir", "fine needle", "aspirato"],
    contextTokens: ["neutrof", "eosinofil", "macrofag", "batteri", "malassezia", "neoplas", "cellul", "infiamma"],
    fallbackFindings: [
      "tipo cellulare predominante e grado di infiammazione",
      "presenza di batteri/lieviti/parassiti",
      "cellule neoplastiche o atipiche",
    ],
    negativeFallback: "citologia senza il reperto cellulare atteso per il ramo positivo",
  },
  {
    id: "coltura_pcr",
    label: "PCR / coltura",
    patterns: ["pcr", "coltura", "culture", "tampon", "serolog", "titolo"],
    contextTokens: ["positivo", "negativo", "isolat", "patogen", "batteri", "virus", "micoplas", "fung"],
    fallbackFindings: [
      "identificazione del patogeno o test positivi",
      "carica/isolamento compatibile con infezione attiva",
    ],
    negativeFallback: "PCR/coltura negative o non coerenti con il ramo positivo",
  },
  {
    id: "biopsia",
    label: "Biopsia / istopatologia",
    patterns: ["biops", "istopat", "histopath", "istologia"],
    contextTokens: ["neoplas", "infiamma", "fibros", "granul", "linfoma", "carcinoma", "cellul"],
    fallbackFindings: [
      "pattern istologico specifico",
      "neoplasia, infiammazione o fibrosi",
      "grado/estensione della lesione",
    ],
    negativeFallback: "biopsia senza il pattern istologico del ramo positivo",
  },
  {
    id: "endoscopia",
    label: "Endoscopia / broncoscopia",
    patterns: ["endoscop", "broncoscop", "esofagoscop", "videofluor", "lavaggio broncoalveolare"],
    contextTokens: ["ulcer", "lesion", "massa", "muco", "mucopur", "collasso", "retention", "ostru"],
    fallbackFindings: [
      "lesioni mucosali o masse",
      "secrezioni, collasso dinamico o stasi",
      "sede esatta e gravità della lesione",
    ],
    negativeFallback: "endoscopia senza lesioni coerenti con il ramo positivo",
  },
  {
    id: "tc_rm",
    label: "TC / RM",
    patterns: [" tomografia computerizzata", "tc ", "ct ", "rm ", "mri", "risonanza"],
    contextTokens: ["massa", "metastas", "lesion", "estensione", "midollo", "encefal", "vertebr", "linfonod"],
    fallbackFindings: [
      "estensione della lesione e strutture coinvolte",
      "masse, metastasi o compressioni",
      "reperti non visibili con imaging di base",
    ],
    negativeFallback: "TC/RM senza lesioni coerenti con il ramo positivo",
  },
];
const EXAM_CANONICAL_BY_ID = new Map(EXAM_CANONICAL_DEFINITIONS.map((item) => [item.id, item]));

const TRIAGE_PROBABILITY_TEMPERATURE = 0.9;
const TRIAGE_MANUAL_SYMPTOM_FILTER_MAX_RATIO = 0.45;
const TRIAGE_MANUAL_SYMPTOM_FILTER_MIN_MATCHES = 3;
const TRIAGE_MANUAL_SYMPTOM_FILTER_MIN_RELATIVE = 0.12;
const TRIAGE_GENERIC_PHRASES = new Set([
  "risultati dell esame obiettivo",
  "esame obiettivo",
  "segni clinici",
  "anamnesi",
  "diagnosi differenziale",
  "farmaci di scelta",
  "farmaci alternativi",
  "farmaci",
  "trattamento",
  "follow up",
  "monitoraggio paziente",
  "risultati patologici",
  "cause",
  "prognosi",
  "prevenzione",
  "dieta",
  "assistenza sanitaria",
  "assistenza infermieristica",
  "considerazioni chirurgiche",
  "possibili interazioni",
  "abbreviazioni",
  "panoramica",
  "definizione",
  "fisiopatologia",
  "genetica",
  "sistemi coinvolti",
  "domande proprietario",
  "nozioni base",
  "tipo di campione",
  "tipo di procedura",
  "spiegazione test e fisiologia",
  "spiegazione procedura e fisiologia",
]);

const SYMPTOM_TOKEN_STOPWORDS = new Set([
  // italiani (generici)
  "anche",
  "altro",
  "altri",
  "alcuni",
  "alcune",
  "assente",
  "assenza",
  "circa",
  "come",
  "con",
  "cronico",
  "cronica",
  "croniche",
  "cronici",
  "da",
  "dai",
  "dal",
  "dalla",
  "dalle",
  "dei",
  "degli",
  "del",
  "dell",
  "della",
  "delle",
  "dello",
  "dentro",
  "diagnosi",
  "durante",
  "e",
  "esame",
  "esami",
  "essere",
  "frequente",
  "frequenti",
  "generale",
  "generalmente",
  "giorni",
  "giorno",
  "grave",
  "gravi",
  "il",
  "in",
  "indicazioni",
  "lieve",
  "lievi",
  "molto",
  "monitorare",
  "nessuna",
  "nessuno",
  "nella",
  "nelle",
  "nel",
  "non",
  "o",
  "ogni",
  "oppure",
  "paziente",
  "per",
  "possibile",
  "possibili",
  "possono",
  "presente",
  "presenta",
  "presentano",
  "prima",
  "probabile",
  "puo",
  "può",
  "quadro",
  "quando",
  "ridurre",
  "risultati",
  "segni",
  "clinico",
  "clinici",
  "clinica",
  "cliniche",
  "sintomi",
  "sintomo",
  "solo",
  "spesso",
  "stato",
  "stati",
  "stesse",
  "stesso",
  "su",
  "talvolta",
  "test",
  "trattamento",
  "tuttavia",
  "un",
  "una",
  "vedere",
  "vedi",
  "all",
  // inglesi (generici)
  "also",
  "and",
  "are",
  "can",
  "could",
  "during",
  "exam",
  "examination",
  "findings",
  "generally",
  "history",
  "may",
  "might",
  "often",
  "patient",
  "possible",
  "present",
  "signs",
  "symptom",
  "symptoms",
  "treatment",
  "with",
  // specie e contesto
  "cane",
  "cani",
  "gatto",
  "gatti",
  "dog",
  "dogs",
  "cat",
  "cats",
  "feline",
  "canine",
]);

// Token che compaiono nei testi ma NON sono sintomi utili come domanda standalone.
// (verbi narrativi o azioni generiche: generano domande tipo "E presente anche: mordere?").
const TRIAGE_BAD_QUESTION_TOKENS = new Set([
  // intestazioni/termini editoriali che non sono sintomi
  "obiettivo",
  "commenti",
  "generali",
  "storici",
  "anamnestici",
  "riscontri",
  "reperti",
  // contenitori diagnostici troppo ampi (vanno contestualizzati)
  "malattia",
  "malattie",
  "sindrome",
  "sindromi",
  "insufficienza",
  "insufficiente",
  "renale",
  "renali",
  "epatico",
  "epatica",
  "epatici",
  "epatiche",
  "cardiaco",
  "cardiaca",
  "cardiaci",
  "cardiache",
  "polmonare",
  "polmonari",
  "gastrointestinale",
  "gastrointestinali",
  "metabolico",
  "metabolica",
  "metabolici",
  "metaboliche",
  "sistemico",
  "sistemica",
  "sistemici",
  "sistemiche",
  "infezione",
  "infezioni",
  "infiammazione",
  "infiammazioni",
  "disfunzione",
  "disfunzioni",
  "disturbo",
  "disturbi",
  "alterazione",
  "alterazioni",
  "lesione",
  "lesioni",
  "deficit",
  "carenza",
  "carenze",
  "neoplasia",
  "neoplasie",
  "tumore",
  "tumori",
  "anomalia",
  "anomalie",
  // termini generici ricorrenti nelle patologie raggruppate (non utili come domanda singola)
  "patologia",
  "patologie",
  "affezione",
  "affezioni",
  "infestazione",
  "infestazioni",
  "parassita",
  "parassiti",
  "parassitaria",
  "parassitarie",
  "batterica",
  "batteriche",
  "virale",
  "virali",
  "respiratoria",
  "respiratorie",
  "sostenuta",
  "sostenute",
  "causata",
  "causate",
  "prevenzione",
  "terapia",
  "trattamento",
  "ceppo",
  "ceppi",
  "forme",
  "seguenti",
  "particolare",
  "urinario",
  "urinaria",
  "urinarie",
  "urinari",
  "tratto",
  "asintomatico",
  "asintomatici",
  "asintomatica",
  "asintomatiche",
  "peso",
  "addominale",
  "palpazione",
  "auscultazione",
  "ispezione",
  "temperatura",
  // azioni/comportamenti (meglio domande piu contestualizzate)
  "abbaiare",
  "alzare",
  "ansimare",
  "bere",
  "camminare",
  "cadere",
  "colpire",
  "correre",
  "distinguere",
  "escludere",
  "giocare",
  "graffiare",
  "grattare",
  "grattarsi",
  "includere",
  "indicare",
  "iniziare",
  "leccare",
  "leccarsi",
  "mangiare",
  "masticare",
  "mordere",
  "mostrare",
  "notare",
  "osservare",
  "portare",
  "presentare",
  "provocare",
  "ringhiare",
  "rilevare",
  "rivelare",
  "scagliarsi",
  "schioccare",
  "sviluppare",
  "tossire",
  "urinare",
  "valutare",
  "vedere",
  "vomitare",
  // inglese residuo e parole descrittive poco utili
  "rare",
  "severe",
]);

const TRIAGE_BLOCKED_ENTRY_TITLES = new Set([
  "basi",
  "basics",
  "basic",
  "index",
  "indice",
  "indice delle figure",
  "indice dei segni",
  "indice dei segni clinici",
  "indici",
  "glossario",
  "glossary",
  "nozioni base",
  "basi e",
  "basi di",
]);

// Termini che da soli sono troppo vaghi, ma utili come bigrammi (es. perdita_peso).
const SYMPTOM_BIGRAM_ANCHORS = new Set([
  "perdita",
  "aumento",
  "difficolta",
  "scarico",
  "sangue",
  "diminuzione",
  "dolore",
  "debolezza",
  // termini che richiedono un contesto (es. insufficienza_renale)
  "insufficienza",
  "infezione",
  "infiammazione",
  "disfunzione",
  "disturbo",
  "alterazione",
  "lesione",
  "carenza",
  "deficit",
  "neoplasia",
  "tumore",
  "sindrome",
]);

// Alias clinici/colloquiali: rendono robusto il match anche con terminologia non standard.
const SYMPTOM_PHRASE_ALIASES = [
  [/\bpu\s*\/\s*pd\b/g, "poliuria polidipsia"],
  [/\bpupd\b/g, "poliuria polidipsia"],
  [/\bpoliuria\s*\/\s*polidipsia\b/g, "poliuria polidipsia"],
  [/\bpolidipsia\s*\/\s*poliuria\b/g, "poliuria polidipsia"],
  [/\bdimagrimento\b/g, "perdita_peso"],
  [/\bcalo ponderale\b/g, "perdita_peso"],
  [/\bperdita di peso\b/g, "perdita_peso"],
  [/\bperde peso\b/g, "perdita_peso"],
  [/\bdanno renale acuto\b/g, "danno_renale_acuto"],
  [/\binsufficienza renale acuta\b/g, "danno_renale_acuto"],
  [/\bmalattia del disco intervertebrale\b/g, "malattia_del_disco_intervertebrale"],
  [/\bmalattia mixomatosa della valvola mitrale\b/g, "malattia_mixomatosa_della_valvola_mitrale"],
  [/\binfezione del tratto urinario inferiore\b/g, "infezione_del_tratto_urinario_inferiore"],
  [/\binfezione del tratto urinario\b/g, "infezione_del_tratto_urinario_inferiore"],
  [/\binfezione urinaria\b/g, "infezione_del_tratto_urinario_inferiore"],
  [/\blesioni cutanee\b/g, "lesioni_cutanee"],
  [/\blesioni circolari\b/g, "lesioni_circolari"],
  [/\binfezioni ricorrenti\b/g, "infezioni_ricorrenti"],
  [/\bappetito ridotto\b/g, "iporessia"],
  [/\bscarso appetito\b/g, "iporessia"],
  [/\bnon mangia\b/g, "anoressia"],
  [/\bfeci molli\b/g, "diarrea"],
  [/\bfeci liquide\b/g, "diarrea"],
  [/\bscariche liquide\b/g, "diarrea"],
  [/\bstanchezza\b/g, "letargia"],
  [/\babbattimento\b/g, "letargia"],
  [/\bapatia\b/g, "letargia"],
  [/\bbeve molto\b/g, "polidipsia"],
  [/\baumentata sete\b/g, "polidipsia"],
  [/\burina molto\b/g, "poliuria"],
  [/\bminzione frequente\b/g, "poliuria"],
  [/\brespiro rapido\b/g, "tachipnea"],
  [/\brespirazione rapida\b/g, "tachipnea"],
  [/\bdeperimento\b/g, "deperimento"],
  [/\bdifficolta respiratoria\b/g, "dispnea"],
  [/\brespiro affannoso\b/g, "dispnea"],
  [/\brespiro rumoroso\b/g, "respiro_rumoroso"],
  [/\btachipnea\b/g, "tachipnea"],
  [/\bsangue nelle urine\b/g, "ematuria"],
  [/\burine con sangue\b/g, "ematuria"],
  [/\bdifficolta a urinare\b/g, "disuria"],
  [/\bsforzo a urinare\b/g, "stranguria"],
  [/\bstarnuti\b/g, "starnuti"],
  [/\brinosinusite\b/g, "rinosinusite"],
  [/\brinite\b/g, "rinite"],
  [/\bscolo nasale\b/g, "scolo_nasale"],
  [/\bulcere orali\b/g, "ulcere_orali"],
  [/\bcongiuntivite\b/g, "congiuntivite"],
  [/\bpallore mucose\b/g, "pallore"],
  [/\bmucose\s+secche\b/g, "mucose_secche"],
  [/\bmucose\s+asciutte\b/g, "mucose_asciutte"],
  [/\bsecchezza\s+delle\s+mucose\b/g, "secchezza_mucose"],
  [/\bcongiuntiva\b/g, "congiuntiva"],
  [/\bdisuria\b/g, "disuria"],
  [/\bstranguria\b/g, "stranguria"],
  [/\bpollachiuria\b/g, "pollachiuria"],
  [/\bematuria\b/g, "ematuria"],
];

const SYMPTOM_TOKEN_ALIASES = new Map([
  ["iporessia", "iporessia"],
  ["iporexia", "iporessia"],
  ["anoressico", "anoressia"],
  ["anoressica", "anoressia"],
  ["anoressici", "anoressia"],
  ["anoressiche", "anoressia"],
  ["astenia", "letargia"],
  ["abbattuto", "letargia"],
  ["abbattuta", "letargia"],
  ["abbattuti", "letargia"],
  ["abbattute", "letargia"],
  ["emesi", "vomito"],
  ["emetico", "vomito"],
  ["emetica", "vomito"],
  ["vomita", "vomito"],
  ["vomitano", "vomito"],
  ["vomitato", "vomito"],
  ["vomitati", "vomito"],
  ["vomitata", "vomito"],
  ["vomitate", "vomito"],
  ["vomitazione", "vomito"],
  ["vomitazioni", "vomito"],
  ["diarroico", "diarrea"],
  ["diarroica", "diarrea"],
  ["diarroici", "diarrea"],
  ["diarroiche", "diarrea"],
  ["poliurico", "poliuria"],
  ["poliurica", "poliuria"],
  ["poliurici", "poliuria"],
  ["poliuriche", "poliuria"],
  ["ipersalivazione", "ptialismo"],
  ["ptialismo", "ptialismo"],
  ["polidipsico", "polidipsia"],
  ["polidipsica", "polidipsia"],
  ["polidipsici", "polidipsia"],
  ["polidipsiche", "polidipsia"],
  ["disurico", "disuria"],
  ["disurica", "disuria"],
  ["strangurico", "stranguria"],
  ["strangurica", "stranguria"],
  ["ematurico", "ematuria"],
  ["ematurica", "ematuria"],
  ["tachipnoico", "tachipnea"],
  ["tachipnoica", "tachipnea"],
  ["dispnoico", "dispnea"],
  ["dispnoica", "dispnea"],
  ["dispnea", "dispnea"],
  ["depressione", "depressione"],
  ["inappetenza", "inappetenza"],
  ["atassiche", "atassia"],
  ["atassici", "atassia"],
  ["atassico", "atassia"],
  ["pallore", "pallore"],
  ["ascite", "ascite"],
  ["salivazione", "salivazione"],
  ["congiuntiviti", "congiuntivite"],
  ["congiuntivite", "congiuntivite"],
  ["stomatiti", "stomatite"],
  ["ulcere", "ulcere"],
  ["pustole", "pustole"],
  ["croste", "croste"],
  ["circolari", "circolare"],
  ["mucosita", "mucosita"],
  ["pruriginoso", "prurito"],
  ["pruriginosa", "prurito"],
  ["pruriginosi", "prurito"],
  ["pruriginose", "prurito"],
  ["zoppo", "zoppia"],
  ["zoppa", "zoppia"],
  ["zoppica", "zoppia"],
  ["itterico", "ittero"],
  ["itterica", "ittero"],
  ["itterizia", "ittero"],
  ["piressia", "febbre"],
  ["ipertermia", "ipertermia"],
  ["disidratato", "disidratazione"],
  ["disidratata", "disidratazione"],
  ["disidratati", "disidratazione"],
  ["disidratate", "disidratazione"],
  ["deperimento", "deperimento"],
  // abbreviazioni cliniche ricorrenti
  ["ckd", "malattia_renale_cronica"],
  ["crf", "malattia_renale_cronica"],
  ["aki", "danno_renale_acuto"],
  ["arf", "danno_renale_acuto"],
  ["imha", "anemia_immunomediata"],
  ["ivdd", "malattia_del_disco_intervertebrale"],
  ["hcm", "cardiomiopatia_ipertrofica"],
  ["dcm", "cardiomiopatia_dilatativa"],
  ["mmvd", "malattia_mixomatosa_della_valvola_mitrale"],
  ["uti", "infezione_del_tratto_urinario_inferiore"],
  // typo frequenti
  ["letarggia", "letargia"],
  ["vomitto", "vomito"],
  ["diarreaa", "diarrea"],
  ["dissuria", "disuria"],
  ["stranguriaa", "stranguria"],
  ["convulsione", "convulsioni"],
  ["polidpsia", "polidipsia"],
  ["poliurua", "poliuria"],
  // Sintomi osservabili dal proprietario mancanti dal vocabolario: recuperano profili con
  // SEGNI_CLINICI ma 0 token estratti (gap estrazione, 2026-06-28). Forme di superficie -> canonico.
  ["cieco", "cecita"],
  ["cieca", "cecita"],
  ["ciechi", "cecita"],
  ["cieche", "cecita"],
  ["cecita", "cecita"],
  ["nodulo", "nodulo"],
  ["noduli", "nodulo"],
  ["nodulare", "nodulo"],
  ["nodulari", "nodulo"],
  ["emorragia", "emorragia"],
  ["emorragie", "emorragia"],
  ["emorragico", "emorragia"],
  ["emorragica", "emorragia"],
  ["sanguinamento", "emorragia"],
  ["secrezione", "scolo"],
  ["secrezioni", "scolo"],
  ["scolo", "scolo"],
  ["scoli", "scolo"],
  // Sintomi comportamentali (cluster malattie comportamentali: aggressione, ansia, marcatura).
  ["ansia", "ansia"],
  ["ansioso", "ansia"],
  ["ansiosa", "ansia"],
  ["ansiosi", "ansia"],
  ["ansiose", "ansia"],
  ["aggressivita", "aggressivita"],
  ["aggressivo", "aggressivita"],
  ["aggressiva", "aggressivita"],
  ["aggressivi", "aggressivita"],
  ["aggressive", "aggressivita"],
  ["aggressione", "aggressivita"],
  ["marcatura", "marcatura"],
  ["marcature", "marcatura"],
  // Sintomi neuro/urinari osservabili dal proprietario (mielopatia, uretere ectopico, idrocefalo, Shaker).
  ["incontinenza", "incontinenza"],
  ["incontinente", "incontinenza"],
  ["incontinenti", "incontinenza"],
  ["collasso", "collasso"],
  ["collassato", "collasso"],
  ["collassata", "collasso"],
  ["collassati", "collasso"],
  ["tremore", "tremori"],
  ["tremori", "tremori"],
  ["tremante", "tremori"],
  ["tremolante", "tremori"],
]);

const SYMPTOM_NEGATION_CUES = new Set([
  "no",
  "non",
  "nessun",
  "nessuna",
  "nessuno",
  "mai",
  "senza",
  "assente",
  "assenza",
]);

const SYMPTOM_NEGATION_BOUNDARIES = new Set([
  "clinicalboundary",
  "ma",
  "con",
  "mentre",
  "presenza",
  "presente",
  "presenti",
  "pero",
  "pero",
  "tuttavia",
  "anche",
  "invece",
  "oppure",
]);

// Parole che descrivono polarita, intensita o tempo: sono metadati del sintomo,
// non sintomi autonomi e non devono entrare nel ranking.
const CLINICAL_INPUT_METADATA_TOKENS = new Set([
  ...SYMPTOM_NEGATION_CUES,
  ...SYMPTOM_NEGATION_BOUNDARIES,
  "e",
  "o",
  "ed",
  "oppure",
  "presente",
  "presenti",
  "positivo",
  "positiva",
  "negativo",
  "negativa",
  "acuto",
  "acuta",
  "acuti",
  "acute",
  "subacuto",
  "subacuta",
  "cronico",
  "cronica",
  "cronici",
  "croniche",
  "persistente",
  "persistenti",
  "ricorrente",
  "ricorrenti",
  "grave",
  "gravi",
  "severo",
  "severa",
  "severi",
  "severe",
  "marcato",
  "marcata",
  "intenso",
  "intensa",
  "profondo",
  "profonda",
  "moderato",
  "moderata",
  "medio",
  "media",
  "lieve",
  "lievi",
  "modesto",
  "modesta",
  "oggi",
  "ieri",
  "ora",
  "ore",
  "giorno",
  "giorni",
  "settimana",
  "settimane",
  "mese",
  "mesi",
  "anno",
  "anni",
  "da",
  "di",
  "dal",
  "dalla",
  "nelle",
  "ultime",
  "rilevato",
  "rilevata",
  "rilevati",
  "rilevate",
  "osservato",
  "osservata",
  "osservati",
  "osservate",
  "evidenziato",
  "evidenziata",
  "evidenziati",
  "evidenziate",
  "riferito",
  "riferita",
  "riferiti",
  "riferite",
]);

const CLINICAL_RED_FLAG_CONTEXT_TOKENS = new Set([
  "acuto",
  "acuta",
  "acuti",
  "acute",
  "improvviso",
  "improvvisa",
]);

const CLINICAL_SEVERITY_HINTS = Object.freeze([
  { level: "severe", re: /\b(?:grave|gravi|severo|severa|severi|severe|marcato|marcata|intenso|intensa|profondo|profonda)\b/ },
  { level: "moderate", re: /\b(?:moderato|moderata|moderati|moderate|medio|media)\b/ },
  { level: "mild", re: /\b(?:lieve|lievi|mild|modesto|modesta)\b/ },
]);

const CLINICAL_DURATION_HINTS = Object.freeze([
  { bucket: "acute", re: /\b(?:acut\w*|improvvis\w*|sudden|oggi|ieri|ora|ore|48\s*h)\b/ },
  { bucket: "subacute", re: /\b(?:subacut\w*|giorni|1\s*2\s*settimane|7\s*14\s*giorni)\b/ },
  { bucket: "chronic", re: /\b(?:cronic\w*|da\s+(?:\d+\s+)?mesi|da\s+(?:\d+\s+)?settimane|persisten\w*|ricorrent\w*|recurrent)\b/ },
]);

const HEADER_SIGNATURE_TOKENS_IT = ["classe", "principio", "genere", "specie", "nomi", "comuni", "clinico", "panoramica", "trattamento", "segni"];
const HEADER_SIGNATURE_TOKENS_EN = ["class", "toxic", "principle", "genus", "species", "common", "clinical", "overview", "treatment", "signs"];

const CLINICAL_INPUT_SEVERITY_FACTOR = Object.freeze({
  mild: 0.86,
  moderate: 1.0,
  severe: 1.18,
  unknown: 1.0,
});

const CLINICAL_INPUT_DURATION_FACTOR = Object.freeze({
  acute: 1.05,
  subacute: 1.0,
  chronic: 1.06,
  unknown: 1.0,
});

const TRIAGE_TOP_CANDIDATES_LIMIT = 3;
const TRIAGE_PHRASE_QUESTION_MIN_WORDS = 2;
const TRIAGE_PHRASE_QUESTION_MAX_WORDS = 8;

const BAYES_PROFILE_PRIOR = Object.freeze({
  cardinal: 0.84,
  secondary: 0.62,
  differential: 0.54,
  tokenOnly: 0.46,
  missing: 0.12,
  presentCardinalHitBoost: 0.08,
  presentSecondaryHitBoost: 0.04,
  presentEvidenceHitBoost: 0.02,
  firstSymptomCardinalBoost: 0.06,
  firstSymptomSecondaryBoost: 0.03,
  weakSymptomCoveragePenalty: -0.05,
  coverageBiasMin: -0.08,
  coverageBiasMax: 0.34,
  minBackground: 0.03,
  maxBackground: 0.82,
  prevalenceBiasMin: -0.18,
  prevalenceBiasMax: 0.12,
  speciesMatchBoost: 0.18,
  speciesMismatchPenalty: -0.34,
  speciesUnknownPenalty: -0.06,
  ageMatchBoost: 0.14,
  ageMismatchPenalty: -0.2,
  ageUnknownPenalty: -0.04,
  sexMatchBoost: 0.1,
  sexMismatchPenalty: -0.18,
  sexUnknownPenalty: -0.03,
  chronicMatchBoost: 0.09,
  acuteMatchBoost: 0.07,
  durationMismatchPenalty: -0.08,
});

const BAYES_DECISION_EPS = 1e-6;
const PREVALENCE_TEXT_UNCERTAIN_RX =
  /\b(difficile da determinare|difficile determinare|sconosciut|non nota|not known|unknown|difficult to determine)\b/;
const PREVALENCE_SECTION_TAIL_RX =
  /\b(?:DISTRIBUZIONE GEOGRAFICA|GEOGRAPHIC DISTRIBUTION|SEGNALAZIONE|SIGNALMENT|FATTORI DI RISCHIO|RISK FACTORS)\b/i;
const PREVALENCE_COMPARATIVE_RX =
  /\b(piu comune di|more common than|second[ao] piu comune|most common of|comprendendo|constitute|costituisc)\b/;
const PREVALENCE_POSITIVE_HINTS = Object.freeze([
  { re: /\b(not uncommon|non e rara|non e raro)\b/g, delta: 0.08 },
  { re: /\b(molto comun[ei]|piu comun[ei]|common|commonly|molto frequent[ei]|piu frequent[ei]|higher incidence|high prevalence)\b/g, delta: 0.06 },
  { re: /\b(comun[ei]|frequent[ei]|frequentemente|prevalent|prevalenza elevata|incidenza elevata)\b/g, delta: 0.03 },
]);
const PREVALENCE_NEGATIVE_HINTS = Object.freeze([
  { re: /\b(estremamente rar[oa]|very rare)\b/g, delta: -0.18 },
  { re: /\b(non comune|uncommon|infrequent|bassa prevalenza|low prevalence|lower incidence)\b/g, delta: -0.12 },
  { re: /\b(rar[oaie]|raramente|rarely)\b/g, delta: -0.08 },
]);
const PREVALENCE_PERCENT_RX = /(\d+(?:[.,]\d+)?)\s*%/g;

const SYMPTOM_CANONICAL_SINGLE_TOKENS = new Set(
  [...SYMPTOM_TOKEN_ALIASES.values()]
    .map((x) => (x ?? "").toString().trim())
    .filter((x) => x && !x.includes(" ") && !x.includes("_"))
);

const SYMPTOM_CANONICAL_COMPOUND_TOKENS = new Set(
  [...SYMPTOM_TOKEN_ALIASES.values()]
    .map((x) => (x ?? "").toString().trim())
    .filter((x) => x.includes("_"))
);

const CONTROLLED_DIAGNOSTIC_COMPOUND_TOKENS = new Set([
  "malattia_renale_cronica",
  "danno_renale_acuto",
  "anemia_immunomediata",
  "malattia_del_disco_intervertebrale",
  "cardiomiopatia_ipertrofica",
  "cardiomiopatia_dilatativa",
  "malattia_mixomatosa_della_valvola_mitrale",
  "infezione_del_tratto_urinario_inferiore",
]);

const TRIAGE_STRONG_SINGLE_TOKENS = new Set([
  "vomito",
  "diarrea",
  "anoressia",
  "letargia",
  "febbre",
  "tosse",
  "dispnea",
  "tachipnea",
  "starnuti",
  "zoppia",
  "prurito",
  "ittero",
  "ematuria",
  "ematochezia",
  "melena",
  "ematemesi",
  "poliuria",
  "polidipsia",
  "polifagia",
  "disuria",
  "stranguria",
  "pollachiuria",
  "disidratazione",
  "convulsioni",
  "coma",
  "atassia",
  "sincope",
  "ascite",
  "distensione",
  "debolezza",
  "depressione",
  "epatomegalia",
  "linfoadenomegalia",
  "dolore",
  "edema",
  "alopecia",
]);

const SEARCH_TOPIC_SECTION_HINTS = new Set([
  "definizione",
  "definition",
  "panoramica",
  "overview",
  "sintesi",
  "causa",
  "cause",
  "diagnosi",
  "differenziale",
  "diagnosis",
  "differential",
  "sintomi",
  "symptoms",
]);

const TRIAGE_BAD_TOKEN_SUFFIXES = [
  "zione",
  "zioni",
  "sione",
  "sioni",
  "mento",
  "menti",
  "enza",
  "enze",
  "ismo",
  "ismi",
  "ita",
  "ico",
  "ica",
  "ici",
  "iche",
  "ale",
  "ali",
  "ario",
  "aria",
  "ari",
  "arie",
];

const CONTINUATION_NAME_SYMPTOM_HINTS = Object.freeze([
  { pattern: /calicivirus|herpesvirus/i, hints: ["starnuti", "rinite", "congiuntivite", "congiuntiva"] },
  { pattern: /urolitiasi|struvite/i, hints: ["urina", "disuria", "stranguria", "pollachiuria", "ematuria"] },
]);

const FUZZY_TOKEN_MIN_LEN = 5;
const FUZZY_TOKEN_MAX_SUGGESTIONS = 2;
const SECTION_LABEL_MAP = Object.freeze({
  ABBREVIAZIONI: "Abbreviazioni",
  ABBREVIATIONS: "Abbreviazioni",
  RISULTATI_ANOMALI: "Risultati anomali",
  "ABNORMAL FINDINGS": "Risultati anomali",
  ATTIVITA: "Attività",
  ACTIVITY: "Attività",
  FARMACI_ALTERNATIVI: "Farmaci alternativi",
  "ALTERNATIVE DRUG(S)": "Farmaci alternativi",
  ASSISTENZA_SANITARIA: "Assistenza sanitaria",
  "APPROPRIATE HEALTH CARE": "Assistenza sanitaria",
  NOZIONI_BASE: "Nozioni base",
  BASICS: "Nozioni base",
  CAUSE: "Cause",
  CAUSES: "Cause",
  CAUSA: "Cause",
  ESAMI_EMATOCHIMICI_URINE: "Esami ematochimici e urine",
  "CBC/BIOCHEMISTRY/URINALYSIS": "Esami ematochimici e urine",
  EDUCAZIONE_PROPRIETARIO: "Educazione proprietario",
  "CLIENT EDUCATION": "Educazione proprietario",
  CONTROINDICAZIONI: "Controindicazioni",
  CONTRAINDICATIONS: "Controindicazioni",
  VALORI_CRITICI: "Valori critici",
  "CRITICAL VALUES": "Valori critici",
  DEFINIZIONE: "Definizione",
  DEFINITION: "Definizione",
  DIAGNOSI: "Diagnosi",
  DIAGNOSIS: "Diagnosi",
  PROCEDURE_DIAGNOSTICHE: "Procedure diagnostiche",
  "DIAGNOSTIC PROCEDURES": "Procedure diagnostiche",
  DIETA: "Dieta",
  DIET: "Dieta",
  DIAGNOSI_DIFFERENZIALE: "Diagnosi differenziale",
  "DIFFERENTIAL DIAGNOSIS": "Diagnosi differenziale",
  FARMACI_SCELTA: "Farmaci di scelta",
  "DRUG(S) OF CHOICE": "Farmaci di scelta",
  CARATTERISTICHE_ECG: "Caratteristiche ECG",
  "ECG Features": "Caratteristiche ECG",
  FOLLOW_UP: "Controllo",
  "FOLLOW-UP": "Controllo",
  GENETICA: "Genetica",
  GENETICS: "Genetica",
  ANAMNESI: "Anamnesi",
  "HISTORICAL FINDINGS": "Anamnesi",
  "INCIDENZA_PREVALENZA": "Incidenza/Prevalenza",
  DIAGNOSTICA_IMMAGINI: "Diagnostica per immagini",
  IMAGING: "Diagnostica per immagini",
  "INCIDENZA/PREVALENZA": "Incidenza/Prevalenza",
  "INCIDENCE/PREVALENCE": "Incidenza/Prevalenza",
  INFLUENZE_SEGNALAZIONE: "Influenze segnalazione",
  "INFLUENCES OF SIGNALMENT": "Influenze segnalazione",
  FATTORI_INTERFERENZA: "Fattori di interferenza",
  "INTERFERING FACTORS": "Fattori di interferenza",
  FARMACI: "Farmaci",
  MEDICATIONS: "Farmaci",
  "DRUG_S_OF_CHOICE": "Farmaci di scelta",
  MISCELLANEA: "Miscellanea",
  MISCELLANEOUS: "Miscellanea",
  "RISK_FACTORS": "Fattori di rischio",
  "PATHOLOGIC_FINDINGS": "Risultati patologici",
  "PATIENT_MONITORING": "Monitoraggio paziente",
  "CLIENT_EDUCATION": "Educazione proprietario",
  "SYSTEMS_AFFECTED": "Sistemi coinvolti",
  "PREVENTION_AVOIDANCE": "Prevenzione",
  "SEE_ALSO": "Vedere anche",
  "APPROPRIATE_HEALTH_CARE": "Assistenza sanitaria",
  "SURGICAL_CONSIDERATIONS": "Considerazioni chirurgiche",
  "INCIDENCE_PREVALENCE": "Incidenza/Prevalenza",
  "NURSING_CARE": "Assistenza infermieristica",
  ASSISTENZA_INFERMIERISTICA: "Assistenza infermieristica",
  "NURSING CARE": "Assistenza infermieristica",
  ALTRI_TEST_LABORATORIO: "Altri test di laboratorio",
  "OTHER LABORATORY TESTS": "Altri test di laboratorio",
  PANORAMICA: "Panoramica",
  OVERVIEW: "Panoramica",
  RISULTATI_PATOLOGICI: "Risultati patologici",
  "PATHOLOGIC FINDINGS": "Risultati patologici",
  FISIOPATOLOGIA: "Fisiopatologia",
  PATHOPHYSIOLOGY: "Fisiopatologia",
  MONITORAGGIO_PAZIENTE: "Monitoraggio paziente",
  "PATIENT MONITORING": "Monitoraggio paziente",
  ESAME_OBIETTIVO: "Esame obiettivo",
  "PHYSICAL EXAMINATION FINDINGS": "Esame obiettivo",
  POSSIBILI_INTERAZIONI: "Possibili interazioni",
  "POSSIBLE INTERACTIONS": "Possibili interazioni",
  PRECAUZIONI: "Precauzioni",
  PRECAUTIONS: "Precauzioni",
  PREVENZIONE: "Prevenzione",
  "PREVENTION/AVOIDANCE": "Prevenzione",
  SPIEGAZIONE_PROCEDURA_FISIOLOGIA: "Spiegazione procedura e fisiologia",
  "PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY": "Spiegazione procedura e fisiologia",
  PROGNOSI: "Prognosi",
  PROGNOSIS: "Prognosi",
  DOMANDE_PROPRIETARIO: "Domande proprietario",
  "QUESTIONS TO ASK THE OWNER": "Domande proprietario",
  FATTORI_RISCHIO: "Fattori di rischio",
  "RISK FACTORS": "Fattori di rischio",
  VEDERE_ANCHE: "Vedere anche",
  "SEE ALSO": "Vedere anche",
  SEGNALAZIONE: "Segnalazione",
  SIGNALMENT: "Segnalazione",
  SEGNI_CLINICI: "Segni clinici",
  SIGNS: "Segni clinici",
  CONSIDERAZIONI_CHIRURGICHE: "Considerazioni chirurgiche",
  "SURGICAL CONSIDERATIONS": "Considerazioni chirurgiche",
  SISTEMI_COINVOLTI: "Sistemi coinvolti",
  "SYSTEMS AFFECTED": "Sistemi coinvolti",
  SPIEGAZIONE_TEST_FISIOLOGIA: "Spiegazione test e fisiologia",
  "TEST EXPLANATION AND RELATED PHYSIOLOGY": "Spiegazione test e fisiologia",
  TRATTAMENTO: "Trattamento",
  TREATMENT: "Trattamento",
  "TREATMENT PLAN": "Piano di trattamento",
  TIPO_PROCEDURA: "Tipo procedura",
  "TYPE OF PROCEDURE": "Tipo procedura",
  TIPO_CAMPIONE: "Tipo campione",
  "TYPE OF SPECIMEN": "Tipo campione",
  TESTO_COMPLETO: "Testo completo",
  FULL_TEXT: "Testo completo",
  full_text: "Testo completo",
  AGGIORNAMENTI_UE: "Aggiornamenti UE",
  AGGIORNAMENTI: "Aggiornamenti",
  FONTI_ESTERNE: "Fonti esterne",
  "CLINICAL SIGNS": "Segni clinici",
  "DISEASE DIFFERENTIALS": "Diagnosi differenziale",
});

function getUpdatesText(sections, fullText) {
  const parts = [];
  const sec = sections ?? {};

  if (sec["AGGIORNAMENTI_UE"]) {
    parts.push((sec["AGGIORNAMENTI_UE"] ?? "").toString());
  }

  for (const [name, value] of Object.entries(sec)) {
    if (name === "AGGIORNAMENTI_UE") continue;
    const txt = (value ?? "").toString();
    if (txt.includes(INLINE_UPDATES_MARKER)) parts.push(txt);
  }

  if (!parts.length) {
    const ft = (fullText ?? "").toString();
    if (ft.includes(INLINE_UPDATES_MARKER)) parts.push(ft);
  }

  return parts.join("\n\n").trim();
}

function showLoading(title, text) {
  $("loadingTitle").textContent = title;
  $("loadingText").textContent = text;
  $("loading").hidden = false;
}

function hideLoading() {
  $("loading").hidden = true;
}

function escapeHtml(text) {
  return (text ?? "")
    .toString()
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function stripInvisibleFormattingChars(text) {
  return (text ?? "")
    .toString()
    .replace(/[\u200B-\u200D\u2060\uFEFF]/g, "")
    .replace(/[ \t]+\n/g, "\n");
}

function normalizeForSearch(text) {
  const t = stripInvisibleFormattingChars(text).toLowerCase();
  return t
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9\s]/gi, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function containsNormalizedTerm(haystack, needle) {
  const hay = normalizeForSearch((haystack ?? "").toString().replaceAll("_", " "));
  const term = normalizeForSearch((needle ?? "").toString().replaceAll("_", " "));
  if (!hay || !term) return false;
  return ` ${hay} `.includes(` ${term} `);
}

function firstNonBlankValue(values) {
  for (const value of values) {
    if (value === null || value === undefined) continue;
    const s = (value ?? "").toString().trim();
    if (s) return s;
  }
  return "";
}

function normalizeSymptomText(text) {
  // Normalizzazione dedicata ai sintomi: conserva gli underscore dei concetti
  // canonici, quindi una seconda normalizzazione produce lo stesso risultato.
  let t = stripInvisibleFormattingChars(text)
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/\bpu\s*\/\s*pd\b/g, "poliuria polidipsia")
    .replace(/\bpoliuria\s*\/\s*polidipsia\b/g, "poliuria polidipsia")
    .replace(/\bpolidipsia\s*\/\s*poliuria\b/g, "poliuria polidipsia")
    .replace(/[^a-z0-9_\s]/gi, " ")
    .replace(/\s+/g, " ")
    .trim();
  if (!t) return "";
  for (const [rx, repl] of SYMPTOM_PHRASE_ALIASES) {
    t = t.replace(rx, ` ${repl} `);
  }
  return t.replace(/\s+/g, " ").trim();
}

function canonicalizeSymptomToken(token) {
  let t = (token ?? "").toString().trim();
  if (!t || t.includes("_")) return t;
  // Risolve le catene di alias fino al punto fisso (es. ipersalivazione->ptialismo->salivazione->saliva),
  // con guardia anti-ciclo: query e profili convergono sempre alla stessa forma canonica.
  const seen = new Set();
  while (!seen.has(t)) {
    seen.add(t);
    if (SYMPTOM_TOKEN_ALIASES.has(t)) {
      t = SYMPTOM_TOKEN_ALIASES.get(t);
      continue;
    }
    if (t.endsWith("s") && t.length > 4) {
      const singular = t.slice(0, -1);
      if (SYMPTOM_TOKEN_ALIASES.has(singular)) {
        t = SYMPTOM_TOKEN_ALIASES.get(singular);
        continue;
      }
    }
    break;
  }
  return t;
}

function detectClinicalSeverity(normText) {
  const src = (normText ?? "").toString();
  if (!src) return "unknown";
  for (const item of CLINICAL_SEVERITY_HINTS) {
    if (item.re.test(src)) return item.level;
  }
  return "unknown";
}

function detectClinicalDuration(normText) {
  const src = (normText ?? "").toString();
  if (!src) return "unknown";
  for (const item of CLINICAL_DURATION_HINTS) {
    if (item.re.test(src)) return item.bucket;
  }
  return "unknown";
}

function expandClinicalInputShorthand(rawText) {
  let text = stripInvisibleFormattingChars(rawText).toString();
  if (!text.trim()) return "";

  // Notazioni polarizzate accettate solo quando il segno e' esplicito.
  // "v/d" da solo resta intenzionalmente non interpretato (fail-safe).
  text = text.replace(/\bno\s+v\s*\/\s*d\b/gi, " senza vomito e diarrea clinicalboundary ");
  text = text.replace(/(^|[\s,;])v\s*-(?=$|[\s,;])/gi, "$1 senza vomito clinicalboundary ");
  text = text.replace(/(^|[\s,;])v\s*\+(?=$|[\s,;])/gi, "$1 clinicalboundary vomito clinicalboundary ");
  text = text.replace(/(^|[\s,;])d\s*-(?=$|[\s,;])/gi, "$1 senza diarrea clinicalboundary ");
  text = text.replace(/(^|[\s,;])d\s*\+(?=$|[\s,;])/gi, "$1 clinicalboundary diarrea clinicalboundary ");

  // La punteggiatura forte chiude lo scope di una negazione.
  return text.replace(/[;,.:]+/g, " clinicalboundary ");
}

function postposedNegationEnd(words, symptomIndex) {
  let cursor = symptomIndex + 1;
  while (cursor < words.length && CLINICAL_RED_FLAG_CONTEXT_TOKENS.has(words[cursor])) cursor += 1;
  const next = words[cursor] ?? "";
  if (/^assent(?:e|i)$/.test(next)) return cursor;
  const outcome = words[cursor + 1] ?? "";
  if (next === "non" && /^(?:present|rilevat|osservat|evidenziat|riferit)(?:e|o|a|i)?$/.test(outcome)) {
    return cursor + 1;
  }
  return -1;
}

function extractPolarizedSymptomTokens(normText) {
  const src = normalizeSymptomText(normText);
  if (!src) return { presentTokens: [], presentMatchTokens: [], negatedTokens: [], presentSurfaceText: "" };

  const words = src.split(" ").map((x) => x.trim()).filter(Boolean);
  const presentWords = [];
  const negatedWords = [];
  const presentSurfaceWords = [];
  let negatedScope = false;

  for (let i = 0; i < words.length; i++) {
    const word = words[i];
    if (SYMPTOM_NEGATION_BOUNDARIES.has(word)) {
      negatedScope = false;
      continue;
    }
    if (SYMPTOM_NEGATION_CUES.has(word)) {
      negatedScope = true;
      continue;
    }

    const canonical = canonicalizeSymptomToken(word);
    const negativeEnd = postposedNegationEnd(words, i);
    if (negativeEnd >= 0) {
      if (canonical && isMatchableSymptomToken(canonical)) negatedWords.push(word);
      i = negativeEnd;
      negatedScope = false;
      continue;
    }

    if (negatedScope) {
      if (canonical && isMatchableSymptomToken(canonical)) negatedWords.push(word);
      continue;
    }

    // La superficie positiva serve anche alle red flag multi-parola: conserva
    // le parole del segmento (incluse quelle generiche o connettive) dopo aver
    // rimosso gli scope negati. Il matching clinico resta invece conservativo.
    const isMetadata = CLINICAL_INPUT_METADATA_TOKENS.has(word) || /\d/.test(word);
    if (!isMetadata || CLINICAL_RED_FLAG_CONTEXT_TOKENS.has(word) || word === "di") {
      presentSurfaceWords.push(word);
    }
    if (isMetadata) continue;
    if (!canonical || !isMatchableSymptomToken(canonical)) continue;
    presentWords.push(word);
  }

  const negatedTokens = buildSymptomMatchTokens(negatedWords.join(" "));
  const negatedSet = new Set(negatedTokens);
  const presentTokens = extractQueryTokens(presentWords.join(" ")).filter((token) => !negatedSet.has(token));
  const presentMatchTokens = buildSymptomMatchTokens(presentWords.join(" ")).filter((token) => !negatedSet.has(token));
  return {
    presentTokens,
    presentMatchTokens,
    negatedTokens,
    presentSurfaceText: presentSurfaceWords.join(" ").replaceAll("_", " "),
  };
}

function extractNegatedTokens(normText) {
  return extractPolarizedSymptomTokens(normText).negatedTokens;
}

function parseClinicalSymptomInput(rawText) {
  const expandedText = expandClinicalInputShorthand(rawText);
  const normalizedText = normalizeSymptomText(expandedText);
  const severity = detectClinicalSeverity(normalizedText);
  const duration = detectClinicalDuration(normalizedText);
  const { presentTokens, presentMatchTokens, negatedTokens, presentSurfaceText } = extractPolarizedSymptomTokens(normalizedText);

  return {
    normalizedText,
    presentTokens,
    presentMatchTokens,
    // Alias retrocompatibile: non deve mai reintrodurre i token negati.
    matchTokens: presentMatchTokens,
    negatedTokens,
    presentSurfaceText,
    severity,
    duration,
    severityFactor: CLINICAL_INPUT_SEVERITY_FACTOR[severity] ?? 1.0,
    durationFactor: CLINICAL_INPUT_DURATION_FACTOR[duration] ?? 1.0,
  };
}

function boundedLevenshtein(a, b, maxDist) {
  const s = (a ?? "").toString();
  const t = (b ?? "").toString();
  if (!s || !t) return Number.POSITIVE_INFINITY;
  if (Math.abs(s.length - t.length) > maxDist) return Number.POSITIVE_INFINITY;
  if (s === t) return 0;

  const prev = new Array(t.length + 1);
  const curr = new Array(t.length + 1);
  for (let j = 0; j <= t.length; j++) prev[j] = j;

  for (let i = 1; i <= s.length; i++) {
    curr[0] = i;
    const sc = s.charCodeAt(i - 1);

    for (let j = 1; j <= t.length; j++) {
      const cost = sc === t.charCodeAt(j - 1) ? 0 : 1;
      const del = prev[j] + 1;
      const ins = curr[j - 1] + 1;
      const sub = prev[j - 1] + cost;
      const val = Math.min(del, ins, sub);
      curr[j] = val;
    }
    for (let j = 0; j <= t.length; j++) prev[j] = curr[j];
  }

  return prev[t.length];
}

function fuzzySymptomTokenCandidates(token, maxDist = 1) {
  const src = (token ?? "").toString().trim();
  if (!src || src.length < FUZZY_TOKEN_MIN_LEN || src.includes("_")) return [];
  const df = state.symptomDf ?? new Map();
  if (!df.size || df.has(src)) return [];

  const out = [];
  for (const [candidate, freq] of df.entries()) {
    const c = (candidate ?? "").toString().trim();
    if (!c || c.includes("_")) continue;
    if (isGenericTriageToken(c)) continue;
    if (Math.abs(c.length - src.length) > maxDist) continue;
    // filtro rapido: stessa iniziale per limitare rumore
    if (c[0] !== src[0]) continue;
    const dist = boundedLevenshtein(src, c, maxDist);
    if (!Number.isFinite(dist) || dist > maxDist) continue;
    out.push({ token: c, dist, freq: freq ?? 0 });
  }

  out.sort((a, b) => a.dist - b.dist || b.freq - a.freq || a.token.localeCompare(b.token));
  return out.slice(0, FUZZY_TOKEN_MAX_SUGGESTIONS);
}

function fuzzySymptomTokenSuggestions(token, maxDist = 1) {
  return fuzzySymptomTokenCandidates(token, maxDist).map((item) => item.token);
}

function resolveUnambiguousFuzzySymptomToken(token) {
  const src = (token ?? "").toString().trim();
  if (!src || src.includes("_")) return src;
  const df = state.symptomDf ?? new Map();
  if (!df.size || df.has(src) || src.length < FUZZY_TOKEN_MIN_LEN) return src;

  const maxDist = src.length >= 8 ? 2 : 1;
  const ranked = fuzzySymptomTokenCandidates(src, maxDist);
  if (!ranked.length) return src;
  const bestDistance = ranked[0].dist;
  const bestClinical = ranked.filter(
    (item) => item.dist === bestDistance && isActionableQuestionToken(item.token)
  );
  // Una sola alternativa clinica al miglior edit-distance; altrimenti fail-safe.
  return bestClinical.length === 1 ? bestClinical[0].token : src;
}

function prettyToken(token) {
  const t = (token ?? "").toString().trim();
  if (!t) return "";
  if (!t.includes("_")) return t;
  const parts = t.split("_").filter(Boolean);
  if (parts.length !== 2) return t.replaceAll("_", " ");
  const [a, b] = parts;
  if (!a || !b) return t.replaceAll("_", " ");

  // Migliora la leggibilita per i bigrammi basati su ancore.
  if (a === "perdita" || a === "aumento" || a === "diminuzione") return `${a} di ${b}`;
  if (a === "difficolta") return `difficolta a ${b}`;
  if (a === "sangue") return `sangue in ${b}`;
  return `${a} ${b}`;
}

// ── Domande cliniche leggibili ──
// Mappa token tecnici → domande comprensibili per il veterinario
const CLINICAL_QUESTION_MAP = new Map([
  // GI
  ["vomito", "Il paziente vomita?"],
  ["diarrea", "C'e' diarrea?"],
  ["melena", "Ci sono feci nere/catramose (melena)?"],
  ["ematemesi", "C'e' sangue nel vomito (ematemesi)?"],
  ["ematochezia", "C'e' sangue rosso vivo nelle feci?"],
  ["anoressia", "Il paziente rifiuta il cibo?"],
  ["inappetenza", "C'e' riduzione dell'appetito?"],
  ["polifagia", "C'e' appetito aumentato (polifagia)?"],
  ["tenesmo", "Ci sono sforzi a defecare (tenesmo)?"],
  ["rigurgito", "C'e' rigurgito (cibo non digerito)?"],
  ["scialorrea", "C'e' salivazione eccessiva?"],
  ["disfagia", "Ha difficolta' a deglutire?"],
  ["distensione", "L'addome e' disteso/gonfio?"],
  ["distensione_addominale", "L'addome e' disteso/gonfio?"],
  ["dolore_addominale", "C'e' dolore alla palpazione addominale?"],
  // Respiratorio
  ["tosse", "C'e' tosse?"],
  ["dispnea", "Ha difficolta' respiratorie (dispnea)?"],
  ["tachipnea", "La frequenza respiratoria e' aumentata?"],
  ["starnuti", "Ci sono starnuti?"],
  ["cianosi", "Le mucose sono cianotiche/blu?"],
  ["stridore", "C'e' rumore respiratorio (stridore)?"],
  // Cardiaco
  ["tachicardia", "La frequenza cardiaca e' aumentata?"],
  ["bradicardia", "La frequenza cardiaca e' ridotta?"],
  ["soffio", "C'e' un soffio cardiaco?"],
  ["aritmia", "Il ritmo cardiaco e' irregolare?"],
  ["sincope", "Ci sono stati episodi di svenimento (sincope)?"],
  ["ascite", "C'e' versamento addominale (ascite)?"],
  // Urinario
  ["poliuria", "La produzione di urina e' aumentata?"],
  ["polidipsia", "Il paziente beve piu' del solito?"],
  ["disuria", "Ha difficolta'/dolore a urinare?"],
  ["stranguria", "Ci sono sforzi a urinare (stranguria)?"],
  ["pollachiuria", "Urina frequentemente in piccole quantita'?"],
  ["ematuria", "C'e' sangue nelle urine?"],
  ["anuria", "Non produce urina (anuria)?"],
  ["oliguria", "La produzione di urina e' molto ridotta?"],
  ["periuria", "Urina fuori dalla lettiera/in posti inappropriati?"],
  // Neurologico
  ["convulsioni", "Ci sono state convulsioni?"],
  ["coma", "Il paziente presenta coma o grave alterazione dello stato di coscienza?"],
  ["atassia", "C'e' incoordinazione nei movimenti (atassia)?"],
  ["paresi", "C'e' debolezza degli arti (paresi)?"],
  ["paralisi", "C'e' paralisi di uno o piu' arti?"],
  ["tremori", "Ci sono tremori?"],
  ["nistagmo", "Gli occhi si muovono involontariamente (nistagmo)?"],
  ["head_tilt", "La testa e' inclinata da un lato?"],
  ["midriasi", "Le pupille sono dilatate?"],
  ["cecita", "C'e' perdita della vista?"],
  // Generale
  ["letargia", "Il paziente e' abbattuto/letargico?"],
  ["febbre", "C'e' febbre (temperatura >39.5°C)?"],
  ["ipertermia", "La temperatura corporea e' elevata (>40°C)?"],
  ["ipotermia", "La temperatura e' bassa (<37°C)?"],
  ["perdita_peso", "C'e' stata perdita di peso?"],
  ["disidratazione", "Il paziente e' disidratato?"],
  ["debolezza", "C'e' debolezza generalizzata?"],
  ["collasso", "Il paziente e' collassato?"],
  // Cute
  ["prurito", "C'e' prurito?"],
  ["alopecia", "C'e' perdita di pelo (alopecia)?"],
  ["eritema", "C'e' arrossamento cutaneo?"],
  ["noduli", "Ci sono noduli o masse cutanee?"],
  ["ulcere", "Ci sono ulcere o erosioni?"],
  // Oculare
  ["epifora", "C'e' lacrimazione eccessiva?"],
  ["blefarospasmo", "L'occhio e' chiuso/socchiuso per dolore?"],
  ["anisocoria", "Le pupille sono di dimensioni diverse?"],
  // Ematologico
  ["petecchie", "Ci sono puntini rossi sulla pelle/mucose (petecchie)?"],
  ["ittero", "Le mucose/sclere sono gialle (ittero)?"],
  ["pallore", "Le mucose sono pallide?"],
  ["linfoadenopatia", "I linfonodi sono ingrossati?"],
  ["splenomegalia", "La milza e' ingrossata alla palpazione?"],
  ["emorragia", "C'e' sanguinamento attivo?"],
  // Muscoloscheletrico
  ["zoppia", "C'e' zoppia?"],
  ["tumefazione", "C'e' gonfiore articolare?"],
  // Riproduttivo
  ["scolo_vaginale", "C'e' scolo vulvare/vaginale?"],
  ["distocia", "C'e' difficolta' nel parto?"],
  // Comportamentale
  ["aggressivita", "Il paziente mostra aggressivita'?"],
  ["ansia", "Ci sono segni di ansia?"],
  // Round 2 — token ad alta frequenza aggiunti dopo audit
  ["edema", "C'e' edema (gonfiore sottocutaneo)?"],
  ["mucose", "Le mucose presentano anomalie (pallore, ittero, cianosi, petecchie)?"],
  ["versamento", "C'e' versamento (addominale, pleurico o pericardico)?"],
  ["stomatite", "C'e' infiammazione del cavo orale (stomatite)?"],
  ["stomatiti", "C'e' infiammazione del cavo orale?"],
  ["saliva", "C'e' salivazione eccessiva (ptialismo)?"],
  ["salivazione", "C'e' salivazione eccessiva?"],
  ["ptialismo", "C'e' salivazione eccessiva (ptialismo)?"],
  ["squame", "C'e' desquamazione/forfora sulla cute?"],
  ["congiuntiva", "Le congiuntive sono arrossate o gonfie?"],
  ["epatomegalia", "Il fegato e' ingrossato alla palpazione?"],
  ["linfoadenomegalia", "I linfonodi sono ingrossati?"],
  ["foruncolosi", "Ci sono foruncoli/ascessi cutanei?"],
  ["circolare", "Le lesioni cutanee sono di forma circolare?"],
  ["anemia_immunomediata", "C'e' sospetto di anemia emolitica immunomediata?"],
  // Round 3 — tutti i token rimanenti dopo audit sistematico
  ["anemia", "C'e' anemia (mucose pallide, debolezza)?"],
  ["apnea", "Ci sono episodi di apnea (arresto del respiro)?"],
  ["aumento_peso", "C'e' stato un aumento di peso?"],
  ["buftalmia", "L'occhio e' ingrossato (buftalmia)?"],
  ["cachessia", "C'e' cachessia (emaciazione grave)?"],
  ["chemosi", "Le congiuntive sono gonfie (chemosi)?"],
  ["coma", "Il paziente e' in coma o non responsivo?"],
  ["congiuntivite", "C'e' congiuntivite (occhi arrossati, scolo)?"],
  ["coprofagia", "Il paziente mangia le feci?"],
  ["costipazione", "C'e' costipazione (difficolta' a defecare)?"],
  ["crepitio", "C'e' crepitio articolare alla palpazione?"],
  ["croste", "Ci sono croste sulla cute?"],
  ["deficit_propriocettivo", "Ci sono deficit propriocettivi (piedi che 'knuckling')?"],
  ["depressione", "Il paziente e' depresso/apatico?"],
  ["dermatite", "C'e' dermatite (infiammazione cutanea)?"],
  ["desquamazione", "C'e' desquamazione/forfora?"],
  ["disorientamento", "Il paziente e' disorientato?"],
  ["ecchimosi", "Ci sono lividi (ecchimosi)?"],
  ["edema_corneale", "La cornea e' opaca/edematosa?"],
  ["emottisi", "C'e' sangue nell'espettorato (emottisi)?"],
  ["epistassi", "C'e' sangue dal naso (epistassi)?"],
  ["flatulenza", "C'e' flatulenza eccessiva?"],
  ["fobia", "Ci sono reazioni fobiche (rumori, situazioni)?"],
  ["ginecomastia", "C'e' ingrossamento mammario nel maschio?"],
  ["incontinenza_urinaria", "C'e' incontinenza urinaria?"],
  ["intolleranza_esercizio", "C'e' intolleranza all'esercizio?"],
  ["iperpigmentazione", "C'e' iperpigmentazione cutanea?"],
  ["ipertensione", "La pressione arteriosa e' elevata?"],
  ["ipotensione", "La pressione arteriosa e' bassa?"],
  ["leccamento", "C'e' leccamento eccessivo?"],
  ["massa_addominale", "C'e' una massa palpabile nell'addome?"],
  ["massa_palpabile", "C'e' una massa palpabile?"],
  ["miosi", "Le pupille sono ristrette (miosi)?"],
  ["nausea", "Ci sono segni di nausea (leccamento labbra, deglutizione)?"],
  ["obesita", "Il paziente e' obeso/sovrappeso?"],
  ["ortopnea", "Il paziente respira meglio solo in posizione eretta (ortopnea)?"],
  ["papule", "Ci sono papule (rilievi cutanei)?"],
  ["paraparesi", "C'e' debolezza di entrambi gli arti posteriori?"],
  ["pica", "Il paziente ingerisce oggetti non alimentari (pica)?"],
  ["piodermite", "C'e' piodermite (infezione cutanea batterica)?"],
  ["prostrazione", "Il paziente e' prostrato/incapace di alzarsi?"],
  ["proteinuria", "C'e' proteinuria (proteine nelle urine)?"],
  ["pustole", "Ci sono pustole sulla cute?"],
  ["rigidita", "C'e' rigidita' muscolare o articolare?"],
  ["scolo_auricolare", "C'e' scolo dall'orecchio?"],
  ["scolo_nasale", "C'e' scolo nasale?"],
  ["scolo_oculare", "C'e' scolo oculare?"],
  ["seborrea", "C'e' seborrea (cute grassa o secca)?"],
  ["shock", "Il paziente e' in stato di shock?"],
  ["stupore", "Il paziente e' in stato di stupore?"],
  ["tetraparesi", "C'e' debolezza di tutti e quattro gli arti?"],
  ["trombocitopenia", "C'e' trombocitopenia (piastrine basse)?"],
  ["uveite", "C'e' uveite (infiammazione intraoculare)?"],
  ["versamento_pericardico", "C'e' versamento pericardico?"],
  ["versamento_pleurico", "C'e' versamento pleurico?"],
  ["vocalizzazione", "C'e' vocalizzazione eccessiva/anomala?"],
]);

// Categorizzazione per sistema corporeo
const TOKEN_SYSTEM_MAP = new Map([
  ["vomito", "GI"], ["diarrea", "GI"], ["melena", "GI"], ["ematemesi", "GI"],
  ["anoressia", "GI"], ["tenesmo", "GI"], ["rigurgito", "GI"], ["disfagia", "GI"],
  ["tosse", "Resp"], ["dispnea", "Resp"], ["tachipnea", "Resp"], ["starnuti", "Resp"], ["cianosi", "Resp"],
  ["tachicardia", "Cardio"], ["bradicardia", "Cardio"], ["soffio", "Cardio"], ["sincope", "Cardio"], ["aritmia", "Cardio"],
  ["poliuria", "Urinario"], ["polidipsia", "Urinario"], ["disuria", "Urinario"], ["ematuria", "Urinario"],
  ["convulsioni", "Neuro"], ["atassia", "Neuro"], ["paresi", "Neuro"], ["paralisi", "Neuro"], ["tremori", "Neuro"],
  ["prurito", "Cute"], ["alopecia", "Cute"], ["eritema", "Cute"],
  ["ittero", "Ematol"], ["pallore", "Ematol"], ["petecchie", "Ematol"],
  ["zoppia", "MSK"], ["tumefazione", "MSK"], ["rigidita", "MSK"], ["crepitio", "MSK"],
  ["anemia", "Ematol"], ["trombocitopenia", "Ematol"], ["ecchimosi", "Ematol"], ["epistassi", "Ematol"], ["emorragia", "Ematol"],
  ["epatomegalia", "GI"], ["ascite", "GI"], ["nausea", "GI"], ["costipazione", "GI"], ["flatulenza", "GI"], ["massa_addominale", "GI"],
  ["proteinuria", "Urinario"], ["incontinenza_urinaria", "Urinario"],
  ["edema_corneale", "Oculare"], ["uveite", "Oculare"], ["congiuntivite", "Oculare"], ["buftalmia", "Oculare"], ["chemosi", "Oculare"],
  ["dermatite", "Cute"], ["piodermite", "Cute"], ["seborrea", "Cute"], ["croste", "Cute"], ["desquamazione", "Cute"], ["pustole", "Cute"], ["papule", "Cute"],
  ["paralisi", "Neuro"], ["disorientamento", "Neuro"], ["coma", "Neuro"], ["stupore", "Neuro"], ["paraparesi", "Neuro"], ["tetraparesi", "Neuro"],
  ["shock", "Cardio"], ["ipertensione", "Cardio"], ["ipotensione", "Cardio"],
  ["versamento_pleurico", "Resp"], ["emottisi", "Resp"], ["ortopnea", "Resp"],
  ["versamento_pericardico", "Cardio"],
]);

function formatTriageQuestion(question) {
  if (!question) return { text: "", lead: "" };
  const norm = (question.norm ?? "").toString().trim();
  const label = (question.label ?? "").toString().trim();

  // 1. Cerca nella mappa delle domande cliniche
  const clinical = CLINICAL_QUESTION_MAP.get(norm);
  if (clinical) return { text: clinical, lead: "" };

  // 2. Per bigrammi, prova le due parti
  if (norm.includes("_")) {
    const parts = norm.split("_");
    for (const p of parts) {
      const q = CLINICAL_QUESTION_MAP.get(p);
      if (q) return { text: q.replace("?", ` (${prettyToken(norm)})?`), lead: "" };
    }
  }

  // 3. Fallback: usa il label con un lead per sistema
  const system = TOKEN_SYSTEM_MAP.get(norm) ?? TOKEN_SYSTEM_MAP.get(norm.split("_")[0] ?? "");
  const systemLabels = {
    "GI": "Apparato gastroenterico",
    "Resp": "Apparato respiratorio",
    "Cardio": "Apparato cardiovascolare",
    "Urinario": "Apparato urinario",
    "Neuro": "Sistema nervoso",
    "Cute": "Cute e annessi",
    "Ematol": "Ematologia",
    "MSK": "Muscoloscheletrico",
  };
  const lead = system ? systemLabels[system] ?? "" : "";
  const displayLabel = label || prettyToken(norm);
  return { text: `E' presente: ${displayLabel}?`, lead };
}

function isGenericTriageToken(token) {
  const t = (token ?? "").toString().trim();
  if (!t) return true;
  if (t.length < 3) return true;
  if (TRIAGE_BAD_QUESTION_TOKENS.has(t)) return true;
  if (SYMPTOM_TOKEN_STOPWORDS.has(t)) return true;
  if (/^\d+$/.test(t)) return true;
  // i sintomi forti standalone (es. dolore, debolezza) restano validi anche se figurano
  // tra le ancore di bigramma: vanno valutati prima dello short-circuit anchor.
  if (TRIAGE_STRONG_SINGLE_TOKENS.has(t)) return false;
  // non chiedere ancore vaghe come singolo token (meglio bigrammi)
  if (SYMPTOM_BIGRAM_ANCHORS.has(t)) return true;
  return false;
}

function isTriageBlockedTitle(name) {
  const n = normalizeForSearch(name);
  if (!n) return true;
  if (TRIAGE_BLOCKED_ENTRY_TITLES.has(n)) return true;
  if (n === "basics definition" || n === "basi definition") return true;
  if (/^bas(ic|i|y)(\s|$)/.test(n)) return true;
  return false;
}

function isLikelyTableHeaderTitle(name) {
  const n = normalizeForSearch(name);
  if (!n) return false;
  if (!n.includes(" ")) return false;

  const words = n.split(/\s+/).filter(Boolean);
  if (words.length < 6) return false;

  let itHits = 0;
  let enHits = 0;
  for (const tok of HEADER_SIGNATURE_TOKENS_IT) {
    if (n.includes(` ${tok} `) || n.startsWith(`${tok} `) || n.endsWith(` ${tok}`)) itHits++;
  }
  for (const tok of HEADER_SIGNATURE_TOKENS_EN) {
    if (n.includes(` ${tok} `) || n.startsWith(`${tok} `) || n.endsWith(` ${tok}`)) enHits++;
  }

  if (itHits >= 5 || enHits >= 5) return true;
  if (/(?:^|\s)(classe|class)(?:\s|$)/.test(n) && /(?:^|\s)(principio|principle|genere|genus|species|specie)(?:\s|$)/.test(n)) {
    return itHits + enHits >= 3;
  }
  return false;
}

function isLikelyNoisyHeader(name, fullText) {
  const n = normalizeForSearch(name);
  if (!n) return false;
  if (isLikelyTableHeaderTitle(name)) return true;
  if (n.length >= 70 && n.includes(" ")) {
    const colonCount = (n.match(/\b(per|for)\b/g) || []).length;
    if (colonCount >= 2 && /(classe|principio|principle|specie|species|tossico|toxic|clinico|clinical)/.test(n)) return true;
  }
  if (fullText) {
    const f = normalizeForSearch(fullText).slice(0, 260);
    if (f.includes("[testo_completo]") && isLikelyTableHeaderTitle(name)) return true;
  }
  return false;
}

function isLikelyIndexHeader(name) {
  const n = normalizeForSearch(name);
  if (!n) return false;
  const commaCount = (n.match(/,/g) || []).length;
  const tokenCount = n.split(/\s+/).length;

  if (/\b(client\s+education\s+handouts?|fiveminutevet|areavailable|y\s*o\s*u\s*t\s*o\s*d\s*o\s*w\s*n|www\.)\b/.test(name)) return true;

  if (/^(indice|index|table of contents|sommario|analytical index)\b/.test(n)) return true;
  if (/^(index|indice)\s+\d/.test(n)) return true;
  if (/^[ivx]{2,}\s+\d/.test(n)) return true;
  if (/^\d{2,5}\s/.test(n) && n.length > 110 && n.includes(",")) return true;
  if (isLikelyTableHeaderTitle(name)) return true;
  if (n.length > 140 && n.includes(",") && (n.includes(" per ") || n.includes(" for "))) return true;
  if (commaCount >= 4 && tokenCount >= 28) return true;
  if (commaCount >= 3 && n.length > 110 && /\b(per|for)\b/.test(n)) return true;
  if (commaCount >= 2 && /(\d{2,5}\b.*,|\b\d{2,5})\s/.test(n) && n.includes("(") && n.includes(")")) return true;

  return false;
}

function isSearchBlockedTitle(name) {
  const displayName = displayEntryName(name);
  if (displayName === "N/D") return true;
  if (isTriageBlockedTitle(name)) return true;
  if (isLikelyNoisyHeader(name)) return true;
  if (isTriageBlockedTitle(displayName)) return true;
  if (isLikelyNoisyHeader(displayName)) return true;
  return isLikelyIndexHeader(name);
}

// Voci non diagnostiche (vaccini/farmaci): mai candidati del triage differenziale.
// Il dataset le marca con escludi_da_triage=true (kind "farmaco"); restano ricercabili.
function isTriageExcludedEntry(entry) {
  if (!entry) return true;
  if (entry?.raw?.escludi_da_triage === true) return true;
  // procedure e lab_test appartengono all'asse degli esami discriminanti, non ai candidati
  // di diagnosi differenziale: vanno esclusi dai candidati triage in modo esplicito (invariante,
  // non per semplice assenza di sintomi nel testo).
  const kind = (entry?.kind ?? "").toString().toLowerCase();
  if (kind === "farmaco" || kind === "procedure" || kind === "lab_test") return true;
  // I capitoli [EM] (medicina d'urgenza) sono contenuto reference narrativo, non candidati di
  // diagnosi differenziale: escluderli dal triage (l'emergenza e gestita dai red-flag UI dedicati).
  if (/^\[EM\]/.test((entry?.name ?? entry?.raw?.nome ?? "").toString().trim())) return true;
  return false;
}

function isSearchBlockedEntry(entry) {
  if (!entry) return true;
  if (entry?.raw?.search_exclude === true) return true;
  if ((entry?.raw?.bucket ?? "").toString().toLowerCase() === "appendice") return true;
  if (entry?.raw?.contenuto_non_strutturato === true) return true;
  if (entry?.raw?.nome_da_verificare === true) return true;
  if (isSearchBlockedTitle(entry.name)) return true;
  if (isSearchBlockedTitle(entry.nameOriginal)) return true;
  const fullText = (entry.fullText ?? "").toString();
  const snippet = fullText.slice(0, 420).toLowerCase();
  if ((entry.name || "").length > 110 && /\bindexe?\b/.test(snippet) && snippet.length > 280) return true;
  const commaCount = ((entry.name || "").match(/,/g) || []).length;
  if (commaCount >= 4 && (entry.name || "").length > 110) return true;
  const longCommaName = ((entry.name || "").match(/,/g) || []).length >= 3 && (entry.name || "").length > 120;
  if (longCommaName) return true;
  if (isLikelyNoisyHeader(entry.name, entry.fullText)) return true;
  return false;
}

function isActionableQuestionToken(token) {
  const t = (token ?? "").toString().trim();
  if (!t) return false;
  if (isGenericTriageToken(t)) return false;

  if (t.includes("_")) {
    const parts = t.split("_").filter(Boolean);
    if (parts.length !== 2) return false;
    const [a, b] = parts;
    if (!a || !b) return false;
    if (isGenericTriageToken(a) || isGenericTriageToken(b)) return false;
    if (/^(di|da|con|senza|per)$/.test(a) || /^(di|da|con|senza|per)$/.test(b)) return false;
    if (TRIAGE_BAD_QUESTION_TOKENS.has(a) || TRIAGE_BAD_QUESTION_TOKENS.has(b)) return false;
    return true;
  }

  if (TRIAGE_STRONG_SINGLE_TOKENS.has(t)) return true;
  if (SYMPTOM_CANONICAL_SINGLE_TOKENS.has(t)) return true;
  if (/(are|ere|ire|ando|endo)$/.test(t)) return false;
  if (TRIAGE_BAD_TOKEN_SUFFIXES.some((suffix) => t.endsWith(suffix))) return false;

  // fallback conservativo: i monogrammi non classificati restano fuori dal questionario
  return false;
}

function cleanQuestionPhraseLabel(rawLabel) {
  const label = (rawLabel ?? "")
    .toString()
    .replace(/^[\s•\-\u2022]+/g, "")
    .replace(/\s+/g, " ")
    .trim();
  return label.replace(/[;:.,-]+$/g, "").trim();
}

function isActionableQuestionPhrase(phraseNorm) {
  const norm = normalizeSymptomText(phraseNorm);
  if (!norm) return false;
  if (isGenericTriagePhrase(norm)) return false;
  if (norm.length < 8 || norm.length > 78) return false;
  if (/\b(mg|kg|ml|mcg|ug|po|iv|im|sc|ui|iu|q[0-9]|ore|giorni?|settimane|mesi)\b/.test(norm)) return false;
  if (EXAM_HINT_WORDS.some((k) => norm.includes(k))) return false;

  const words = norm.split(/\s+/).filter(Boolean);
  if (words.length < TRIAGE_PHRASE_QUESTION_MIN_WORDS || words.length > TRIAGE_PHRASE_QUESTION_MAX_WORDS) return false;
  if (words.some((w) => TRIAGE_BAD_QUESTION_TOKENS.has(w))) return false;

  let informativeWords = 0;
  for (const w of words) {
    if (SYMPTOM_TOKEN_STOPWORDS.has(w)) continue;
    informativeWords += 1;
  }
  return informativeWords >= 2;
}

function compactQuestionTokenFromPhrase(phraseNorm) {
  const norm = normalizeSymptomText(phraseNorm);
  if (!norm) return "";
  if (!/[\/,]|\b(?:e|o)\b/.test(norm)) return "";
  const words = norm
    .split(/\s+/)
    .map((w) => canonicalizeSymptomToken(w))
    .filter((w) => !!w)
    .filter((w) => !SYMPTOM_TOKEN_STOPWORDS.has(w))
    .filter((w) => !TRIAGE_BAD_QUESTION_TOKENS.has(w));
  const unique = [];
  const seen = new Set();
  for (const word of words) {
    if (!word || seen.has(word)) continue;
    seen.add(word);
    unique.push(word);
  }
  if (unique.length !== 2) return "";
  const [a, b] = unique;
  if (!a || !b || a === b) return "";
  if (a.length < 3 || b.length < 3) return "";
  if (!TRIAGE_STRONG_SINGLE_TOKENS.has(a) || !TRIAGE_STRONG_SINGLE_TOKENS.has(b)) return "";
  return `${a}_${b}`;
}

function isValidSymptomTokenShape(token) {
  const value = (token ?? "").toString().trim();
  if (!value || value.length < 3 || value.length > 80 || /\d/.test(value)) return false;
  const parts = value.split("_").filter(Boolean);
  if (!parts.length || parts.some((part) => part.length < 2 || part.length > 28)) return false;
  return parts.length === 1 || !parts.some((part) => /^(?:di|da|con|senza|per)$/.test(part));
}

function extractQueryTokens(normText) {
  const src = normalizeSymptomText(normText);
  if (!src) return [];
  const toksRaw = src
    .split(" ")
    .map((x) => x.trim())
    .filter(Boolean)
    .filter((t) => isValidSymptomTokenShape(t))
    .filter((t) => !SYMPTOM_TOKEN_STOPWORDS.has(t));

  const seen = new Set();
  const out = [];
  for (const rawToken of toksRaw) {
    const canonical = canonicalizeSymptomToken(rawToken);
    if (!isValidSymptomTokenShape(canonical)) continue;
    if (!canonical.includes("_") && isGenericTriageToken(canonical)) continue;
    const resolved = resolveUnambiguousFuzzySymptomToken(canonical);
    if (!isValidSymptomTokenShape(resolved) || seen.has(resolved)) continue;
    seen.add(resolved);
    out.push(resolved);
  }

  return out.slice(0, 12);
}

function isMatchableSymptomToken(token) {
  const t = (token ?? "").toString().trim();
  if (!isValidSymptomTokenShape(t)) return false;
  if (SYMPTOM_TOKEN_STOPWORDS.has(t)) return false;
  if (t.includes("_")) {
    const parts = t.split("_").filter(Boolean);
    return parts.length >= 2;
  }

  if (isGenericTriageToken(t)) {
    return TRIAGE_STRONG_SINGLE_TOKENS.has(t) || SYMPTOM_BIGRAM_ANCHORS.has(t);
  }

  return true;
}

function buildSymptomMatchTokens(normText) {
  const normalized = normalizeSymptomText(normText);
  if (!normalized) return [];

  const out = [];
  const seen = new Set();
  const queryTokens = extractQueryTokens(normalized);
  const { tokens: tokenSetTokens } = buildSymptomTokenSet(normalized);

  const sources = [...queryTokens, ...(tokenSetTokens ?? [])];
  for (const sourceToken of sources) {
    const token = resolveUnambiguousFuzzySymptomToken(sourceToken);
    if (!isMatchableSymptomToken(token) || seen.has(token)) continue;
    seen.add(token);
    out.push(token);
    if (out.length >= 14) break;
  }

  return out;
}

function collectContinuationSymptomHints(entryName, fullText) {
  const name = normalizeForSearch(entryName);
  if (!name.includes("(continua") && !/\bcontinua\b/.test(name) && !/\bcontinued\b/.test(name)) return [];

  const text = normalizeForSearch(fullText || "");
  const out = new Set();
  for (const rule of CONTINUATION_NAME_SYMPTOM_HINTS) {
    if (!rule.pattern.test(name)) continue;
    for (const rawHint of rule.hints ?? []) {
      const normalizedHint = normalizeForSearch(rawHint);
      if (!normalizedHint) continue;
      const hintParts = normalizedHint
        .split(/\s+/)
        .map((part) => canonicalizeSymptomToken(part))
        .filter((part) => !!part);
      for (const hint of hintParts) {
        if (hint.length < 3) continue;
        if (!isMatchableSymptomToken(hint)) continue;
        if (!text || text.includes(hint) || /starnuti|rinite|urina/.test(normalizedHint)) out.add(hint);
      }
    }
  }

  return [...out];
}

function buildSymptomTokenSet(symptomsSearch) {
  const txt = normalizeSymptomText(symptomsSearch);
  if (!txt) return { tokens: [], tokenSet: new Set() };

  const baseRaw = txt
    .split(" ")
    .map((x) => x.trim())
    .filter(Boolean)
    .filter((t) => isValidSymptomTokenShape(t))
    .filter((t) => !SYMPTOM_TOKEN_STOPWORDS.has(t));

  const base = [];
  for (const t of baseRaw) {
    const canon = canonicalizeSymptomToken(t);
    if (!canon) continue;
    if (!isValidSymptomTokenShape(canon)) continue;
    if (SYMPTOM_TOKEN_STOPWORDS.has(canon)) continue;
    base.push(canon);
  }

  const bigrams = [];
  for (let i = 0; i < base.length - 1; i++) {
    const a = base[i];
    const b = base[i + 1];
    if (!a || !b) continue;
    if (a.includes("_") || b.includes("_")) continue;
    if (a === b) continue;
    if (!SYMPTOM_BIGRAM_ANCHORS.has(a) && !SYMPTOM_BIGRAM_ANCHORS.has(b)) continue;
    const bi = `${a}_${b}`;
    if (bi.length > 64) continue;
    bigrams.push(bi);
  }

  const tokenSet = new Set();
  for (const t of base) tokenSet.add(t);
  for (const bi of bigrams) tokenSet.add(bi);
  const tokens = [...tokenSet].slice(0, 220);
  return { tokens, tokenSet };
}

function clampSnippet(text, maxLen = 220) {
  const t = (text ?? "").toString().replace(/\s+/g, " ").trim();
  if (t.length <= maxLen) return t;
  return t.slice(0, maxLen - 3) + "...";
}

function contextSnippet(text, queryLower, maxLen = 240) {
  const raw = (text ?? "").toString();
  const clean = raw.replace(/\s+/g, " ").trim();
  if (!clean) return "";
  if (!queryLower) return clampSnippet(clean, maxLen);

  const hay = clean.toLowerCase();
  const idx = hay.indexOf(queryLower);
  if (idx === -1) return clampSnippet(clean, maxLen);

  const radius = Math.floor((maxLen - 1) / 2);
  const start = Math.max(0, idx - radius);
  const end = Math.min(clean.length, idx + queryLower.length + radius);
  const prefix = start > 0 ? "..." : "";
  const suffix = end < clean.length ? "..." : "";
  return prefix + clean.slice(start, end).trim() + suffix;
}

function highlight(text, query) {
  const q = (query ?? "").trim();
  if (!q) return escapeHtml(text);
  const safe = escapeHtml(text);
  // escape regex special chars
  const rx = new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "ig");
  return safe.replace(rx, (m) => `<span class="hl">${m}</span>`);
}

function localizeSearchText(text, sectionName = "") {
  const raw = (text ?? "").toString();
  if (!raw) return "";

  let normalized = localizeResidualEnglish(raw);
  if (sectionName && /CAUSE|CAUSES|CAUSA/.test(sectionName.toUpperCase())) {
    normalized = localizeCauseSectionEnglish(normalized);
  }
  return normalized;
}

function sectionLabel(name) {
  const raw = (name ?? "").toString().trim();
  if (!raw) return "";
  const mapped = localizeSectionToken(raw);
  if (mapped) return mapped;
  const normalized = localizeResidualEnglish(raw.replace(/\[|\]/g, "").replaceAll("_", " "));
  return normalized.replace(/\s{2,}/g, " ").trim() || raw;
}

function normalizeSectionLookupToken(raw) {
  const value = (raw ?? "").toString().trim();
  if (!value) return "";

  return value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/\[/g, "")
    .replace(/\]/g, "")
    .replace(/[^\w\s/]/g, " ")
    .replace(/_/g, " ")
    .replace(/\//g, " / ")
    .replace(/-/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .toUpperCase();
}

function localizeSectionToken(raw) {
  const value = (raw ?? "").toString().trim();
  if (!value) return "";

  const normalized = normalizeSectionLookupToken(value);
  const normalizedNoSlash = normalized.replace(/\//g, " ");
  const candidates = [
    value,
    value.toUpperCase(),
    normalized,
    normalizedNoSlash,
    normalizedNoSlash.replace(/\s+/g, "_"),
    normalized.replace(/\s+/g, "_"),
    normalized.replace(/\s+/g, "-"),
    value.replace(/[^\w\s]/g, " ").replace(/_/g, " ").trim(),
  ].filter(Boolean);

  for (const key of candidates) {
    if (SECTION_LABEL_MAP[key]) return SECTION_LABEL_MAP[key];
    const upper = key.toUpperCase();
    if (SECTION_LABEL_MAP[upper]) return SECTION_LABEL_MAP[upper];
  }

  return "";
}

function removeTitleNoiseForDisplay(rawTitle) {
  let title = (rawTitle ?? "").toString().trim();
  if (!title) return "";

  const noisePrefix = /^\s*(?:[ivxlcdm]+\s+)?\d+\s+/i;
  title = title.replace(noisePrefix, "");

  title = title.replace(
    /\bclient\s+education\s+handouts?\b[\s\S]*?\b(?:for|per)\b[\s\S]*?\b(?:practice|pratica)\b[^\w]*/gi,
    ""
  );
  title = title.replace(/\bclient\s+education\s+handouts?\b[\s\S]*?(?:—|–|-|:|\.|$)/gi, "");
  title = title.replace(/\b(?:https?:\/\/|www\.)\S+\s*/gi, "");
  title = title.replace(/\bare\s+available\b/i, "");
  title = title.replace(/\bareavailable\b/i, "");
  title = title.replace(/\by\s*o\s*u\s*t\s*o\s*d\s*o\s*w\s*n\b/gi, "");
  title = title.replace(/\bareavailable\b/i, "");
  title = title.replace(/^\s*disponibile\s+online\s+/gi, "");
  title = title.replace(/^\s*on-?line\s+/gi, "");
  return title;
}

function stripTitleContinuationSuffix(rawTitle) {
  let title = (rawTitle ?? "").toString().trim();
  if (!title) return "";

  const before = title;
  let changed = false;
  const next = title.replace(/\s*[\[\(]\s*(?:continua|continued)\s*[\]\)]\s*/gi, " ");
  if (next !== title) changed = true;
  title = next;

  const next2 = title.replace(/[\s\-\u2014\u2013,:]\s*(?:continua|continued)\s*$/gi, "");
  if (next2 !== title) changed = true;
  title = next2;

  const next3 = title.replace(/\s*\b(?:continua|continued)\s*$/gi, "");
  if (next3 !== title) changed = true;
  title = next3;

  if (changed) {
    title = title.replace(/[\s\-\u2014\u2013,:]+$/gi, "").trim();
  }

  if (title === before) return before;
  return title.trim();
}

function normalizeDisplayEntryName(rawTitle) {
  let name = removeTitleNoiseForDisplay(rawTitle);
  name = stripTitleContinuationSuffix(name);
  return name.replace(/\s{2,}/g, " ").trim();
}

function displayEntryName(rawName) {
  const base = normalizeDisplayEntryName(rawName);
  if (!base) return "N/D";
  return localizeResidualEnglish(base).replace(/\s{2,}/g, " ").trim() || "N/D";
}

function localizeResidualEnglish(text) {
  let t = (text ?? "").toString();
  if (!t) return "";

  const blockedEnglishReplacements = new Set([
    "\\ba\\b",
    "\\ban\\b",
    "\\ba\\s+cause\\b",
  ]);

  const preReplacements = [
    [/\band\/or\b/gi, "e/o"],
    [/\bmethylxanthine\b/gi, "metilxantina"],
    [/\bmethylxanthines\b/gi, "metilxantine"],
    [/\bas an? [a-z]+(?:\\-[a-z]+)* trait\b/gi, (m) => m.replace(/^as an?\s+/i, "come ")],
    [/\band this\b/gi, "e questo"],
    [/\bperformed on\b/gi, "eseguito su"],
    [/\bperformed\b/gi, "eseguito"],
    [/\bnon be\b/gi, "non essere"],
    [/\bcannot\b/gi, "non può"],
    [/\bcan not\b/gi, "non può"],
    [/\bhistory and Segni clinici are usually sufficient for DIAGNOSI\b/gi, "anamnesi e segni clinici sono generalmente sufficienti per la diagnosi"],
    [/\bhistory and clinical signs are usually sufficient for diagnosis\b/gi, "anamnesi e segni clinici sono generalmente sufficienti per la diagnosi"],
    [/\bas history and segni clinici are usually sufficient for DIAGNOSI\b/gi, "l'anamnesi e i segni clinici sono generalmente sufficienti per la diagnosi"],
    [/\bmay be seen\b/gi, "può essere visto"],
    [/\bmay occur in\b/gi, "può verificarsi in"],
    [/\bmay be associated\b/gi, "può essere associato a"],
    [/\bmay be required\b/gi, "può essere necessario"],
    [/\bmay be considered\b/gi, "può essere considerato"],
    [/\bmay be\b/gi, "può essere"],
    [/\bcan be used\b/gi, "può essere utilizzato"],
    [/\bcan be considered\b/gi, "può essere considerato"],
    [/\bcan be\b/gi, "può essere"],
    [/\bshould be\b/gi, "dovrebbe essere"],
    [/\bmay need\b/gi, "può necessitare"],
    [/\bshould monitor\b/gi, "monitorare"],
    [/\bmay also\b/gi, "può anche"],
    [/\bexpected\b/gi, "previsto"],
    [/\bneed to be\b/gi, "necessitare di essere"],
    [/\bneed to\b/gi, "necessità"],
    [/\bwith respect to\b/gi, "per quanto riguarda"],
    [/\bas a\b/gi, "come"],
    [/\bas\b/gi, "come"],
  ];

  for (const [rx, repl] of preReplacements.filter(([rx]) => !blockedEnglishReplacements.has(rx.source))) {
    t = t.replace(rx, repl);
  }

  const enforcedResidualReplacements = [
    [/\bExpected course and prognosis\b/gi, "CORSO PREVISTO E PROGNOSI"],
    [/\bExpected course and\b/gi, "CORSO PREVISTO E"],
    [/\bSuggested Reading\b/gi, "Letture consigliate"],
    [/\bSUGGESTED READING\b/gi, "Letture consigliate"],
    [/\bInternet Resources\b/gi, "Risorse online"],
    [/\bINTERNET RESOURCES\b/gi, "Risorse online"],
    [/\bClient Education Handout available online\b/gi, "Manuale educativo disponibile online"],
    [/\bconsulting editors\b/gi, "redattori consulenti"],
    [/\bconsulting editor\b/gi, "redattore consulente"],
    [/\backnowledgments?\b/gi, "ringraziamenti"],
    [/\backnowledge\b/gi, "ha riconosciuto"],
    [/\bauthors\b/gi, "autori"],
    [/\bauthor\b/gi, "autore"],
    [/\bFOLLOW-UP\b/gi, "CONTROLLO"],
    [/\bFOLLOW UP\b/gi, "CONTROLLO"],
    [/\bCONTINUED\b/gi, "CONTINUA"],
    [/\(CONTINUED\)/gi, "(continua)"],
    [/\bPossible complications\b/gi, "POSSIBILI COMPLICANZE"],
    [/\bSee\b/gi, "Vedi"],
    [/\bTable\s+(\d+)\b/gi, "Tabella $1"],
    [/\bTable\b/gi, "Tabella"],
    [/\bTables?\b/gi, "Tabelle"],
    [/\bFigure\s+(\d+)\b/gi, "Figura $1"],
    [/\bFigure\b/gi, "Figura"],
    [/\bFigures\b/gi, "Figura"],
    [/\bMigration di testes\b/gi, "migrazione testicolare"],
    [/\bMigration di testicoli\b/gi, "migrazione testicolare"],
    [/\bMigration of testes\b/gi, "migrazione testicolare"],
    [/\bmigrazione di testicoli\b/gi, "migrazione testicolare"],
    [/\bMigration\b/gi, "migrazione"],
  ];
  for (const [rx, repl] of enforcedResidualReplacements) {
    t = t.replace(rx, repl);
  }

  t = t.replace(/\[(.*?)\]/g, (match, sectionName) => {
    const localized = localizeSectionToken(sectionName);
    return localized || match;
  });

  const residualHeadingPattern = [
    "NOTE",
    "HISTORY",
    "ACTIVITY",
    "ASSOCIATED CONDITIONS",
    "AGE-RELATED FACTORS",
    "AGE RELATED FACTORS",
    "PREGNANCY\\/FERTILITY\\/BREEDING",
    "PREGNANCY\\s+FERTILITY\\s+BREEDING",
    "SYNONYMS",
    "EXPECTED COURSE AND",
    "PROGNOSIS",
    "PATHOLOGIC FINDINGS",
    "TREATMENT",
    "ALTERNATIVE DRUG\\(S\\)",
    "DRUG\\(S\\) OF CHOICE",
    "APPROPRIATE HEALTH CARE",
    "NURSING CARE",
    "CLIENT EDUCATION",
    "RISK FACTORS",
    "PATIENT MONITORING",
    "SURGICAL CONSIDERATIONS",
    "SEE ALSO",
    "FOLLOW-UP",
    "FOLLOW UP",
    "POSSIBLE COMPLICATIONS",
    "DIAGNOSTIC PROCEDURES",
    "PROCEDURE EXPLANATION AND RELATED PHYSIOLOGY",
    "TEST EXPLANATION AND RELATED PHYSIOLOGY",
    "DIFFERENTIAL DIAGNOSIS",
    "DISEASE DIFFERENTIALS",
    "INFLUENCES OF SIGNALMENT",
    "DIET",
    "TYPE OF SPECIMEN",
    "TYPE OF PROCEDURE",
    "CONTRAINDICATIONS",
    "CONTRAINDICATIONS\\/POSSIBLE INTERACTIONS",
    "POSSIBLE INTERACTIONS",
    "POSSIBLE INTERACTION",
    "PREVENTION\\/AVOIDANCE",
    "RELATED PHYSIOLOGY",
    "PERCENTILE",
    "HISTORICAL FINDINGS",
    "PHYSICAL EXAMINATION FINDINGS",
    "GENERAL COMMENTS",
    "BEHAVIOR THERAPY",
    "SUGGESTED READING",
    "REFERENCES",
    "REFERENCE",
    "CONTINUED",
    "CLIENT EDUCATION HANDOUT AVAILABLE ONLINE",
  ];
  const headingResidualRegex = new RegExp(
    `(?:^|\\n)\\s*(${residualHeadingPattern.join("|")})\\s*:?(?=\\s*(?:\\n|\\.|;|:|$))`,
    "gi"
  );
  t = t.replace(headingResidualRegex, "\n$1\n");
  const inlineHeadingSplitRegex = new RegExp(
    `(?:^|\\n)\\s*(${residualHeadingPattern.join("|")})\\s*[•\\u2022\\-–—]\\s*`,
    "gi"
  );
  t = t.replace(inlineHeadingSplitRegex, "\n$1\n");

  const replacements = [
    [/\bNOTE\b/gi, "NOTA"],
    [/\bNote\b/gi, "Nota"],
    [/\bHistory\b/gi, "Anamnesi"],
    [/\bHISTORY\b/gi, "ANAMNESI"],
    [/\bSIGNS\b/gi, "SEGNI CLINICI"],
    [/\bSigns\b/gi, "Segni clinici"],
    [/\bhistory\b/gi, "anamnesi"],
    [/\bhistory\b/gi, "anamnesi"],
    [/\bHISTORICAL\b/gi, "ANAMNESI"],
    [/\bHISTORICAL FINDINGS\b/gi, "ANAMNESI"],
    [/\bDIAGNOSIS\b/gi, "DIAGNOSI"],
    [/\bDiagnosis\b/gi, "Diagnosi"],
    [/\bdisease\b/gi, "patologia"],
    [/\bdiseases\b/gi, "patologie"],
    [/\bDiseases\b/gi, "Patologie"],
    [/\bTreatment\b/gi, "Trattamento"],
    [/\bCAUSES?\b/gi, "Cause"],
    [/\bCause\b/gi, "Cause"],
    [/\bCASES\b/gi, "CASI"],
    [/\bCase\b/gi, "Caso"],
    [/\bcases\b/gi, "casi"],
    [/\bcase\b/gi, "caso"],
    [/\bnormal\b/gi, "normale"],
    [/\bnormally\b/gi, "normalmente"],
    [/\babnormal\b/gi, "anormale"],
    [/\babnormalities?\b/gi, "anomalie"],
    [/\babnormality\b/gi, "anormalità"],
    [/\bClinical\b/gi, "Clinico"],
    [/\bclinical\b/gi, "clinico"],
    [/\bSymptoms?\b/gi, "Sintomi"],
    [/\bsymptom(s)?\b/gi, "sintomi"],
    [/\bSigns?\b/gi, "Segni"],
    [/\bsigns?\b/gi, "segni"],
    [/\battack\b/gi, "attacco"],
    [/\battacks\b/gi, "attacchi"],
    [/\bbite\b/gi, "morso"],
    [/\bbites\b/gi, "morsi"],
    [/\bsmall\b/gi, "piccoli"],
    [/\bsmall\b/gi, "piccolo"],
    [/\brequires\b/gi, "richiede"],
    [/\brequires\s+that\b/gi, "richiede che"],
    [/\brequired\b/gi, "necessario"],
    [/\bapproach\b/gi, "approccio"],
    [/\bfocus\b/gi, "focus"],
    [/\bManage(?:ment)?\b/gi, "Gestione"],
    [/\bmanage(?:ment)?\b/gi, "gestione"],
    [/\bmanage(?:ment)?/gi, "gestione"],
    [/\brecurrence\b/gi, "recidiva"],
    [/\brecurring\b/gi, "ricorrente"],
    [/\bhousehold\b/gi, "casa"],
    [/\bHousehold\b/gi, "Casa"],
    [/\bpeople\b/gi, "persone"],
    [/\bOwners\b/gi, "Proprietari"],
    [/\bowners\b/gi, "proprietari"],
    [/\bowner\b/gi, "proprietario"],
    [/\bOwner\b/gi, "Proprietario"],
    [/\bgain\b/gi, "guadagnare"],
    [/\bsafety\b/gi, "sicurezza"],
    [/\bsafet[\w]*\b/gi, "sicurezza"],
    [/\bsafely\b/gi, "in sicurezza"],
    [/\baggression\b/gi, "aggressione"],
    [/\baggressive\b/gi, "aggressivo"],
    [/\baggressive\b/gi, "aggressivo"],
    [/\baggress\b/gi, "aggressività"],
    [/\baggresssive\b/gi, "aggressivo"],
    [/\bpossible\b/gi, "possibile"],
    [/\blikely\b/gi, "probabile"],
    [/\bmay occur\b/gi, "può verificarsi"],
    [/\bmay occur in\b/gi, "può verificarsi in"],
    [/\bmay be associated with\b/gi, "può essere associato a"],
    [/\bmay be associated\b/gi, "può essere associato a"],
    [/\bmay be\b/gi, "può essere"],
    [/\bcan occur\b/gi, "può verificarsi"],
    [/\bcan be seen\b/gi, "può essere osservato"],
    [/\bcan be\b/gi, "può essere"],
    [/\bcan\b/gi, "può"],
    [/\bcould\b/gi, "potrebbe"],
    [/\bshould\b/gi, "dovrebbe"],
    [/\bmust\b/gi, "deve"],
    [/\bmay also\b/gi, "può anche"],
    [/\bmay be\b/gi, "può essere"],
    [/\bcan be\b/gi, "può essere"],
    [/\bcan be considered\b/gi, "può essere considerato"],
    [/\bonly\b/gi, "solo"],
    [/\bfollow-up\b/gi, "controllo"],
    [/\bfollow up\b/gi, "controllo"],
    [/\bfollow\b/gi, "seguire"],
    [/\bmonitoring\b/gi, "monitoraggio"],
    [/\bmonitor\b/gi, "monitorare"],
    [/\bmonitor(?:ing|s)?\b/gi, "monitorare"],
    [/\bpain\b/gi, "dolore"],
    [/\bPain\b/gi, "Dolore"],
    [/\bpresent/gi, "presente"],
    [/\bpresenting\b/gi, "presentazione"],
    [/\bpresented\b/gi, "presentato"],
    [/\bprognosis\b/gi, "prognosi"],
    [/\bassociated\b/gi, "associato"],
    [/\bassociation\b/gi, "associazione"],
    [/\bincluding\b/gi, "inclusi"],
    [/\binclude\b/gi, "includere"],
    [/\bincludes\b/gi, "include"],
    [/\bincluded\b/gi, "incluso"],
    [/\bsuggested\b/gi, "suggerito"],
    [/\bsuggests\b/gi, "suggerisce"],
    [/\bconsidered\b/gi, "considerato"],
    [/\bresults?\b/gi, "risultati"],
    [/\bresult(ed)?\b/gi, "risulta"],
    [/\bresulting\b/gi, "risultando"],
    [/\boften\b/gi, "spesso"],
    [/\bgenerally\b/gi, "generalmente"],
    [/\binflammation\b/gi, "infiammazione"],
    [/\bvascular\b/gi, "vascolare"],
    [/\btherapy\b/gi, "terapia"],
    [/\btherapeutic\b/gi, "terapeutico"],
    [/\bTreatment\b/gi, "Trattamento"],
    [/\bPotential\b/gi, "Potenziale"],
    [/\bPOSSIBLE\b/gi, "POSSIBILE"],
    [/\bpossible\b/gi, "possibile"],
    [/\bcommon\b/gi, "comune"],
    [/\bmost\b/gi, "più"],
    [/\bfrequent\b/gi, "frequente"],
    [/\bfrequently\b/gi, "frequentemente"],
    [/\busually\b/gi, "generalmente"],
    [/\btypically\b/gi, "tipicamente"],
    [/\bmultiple\b/gi, "multipli"],
    [/\bgradually\b/gi, "gradualmente"],
    [/\bgradual\b/gi, "graduale"],
    [/\bevidence\b/gi, "evidenza"],
    [/\bpresented as\b/gi, "presentato come"],
    [/\breported\b/gi, "riportato"],
    [/\breportedly\b/gi, "secondo riporti"],
    [/\bevidence-based\b/gi, "basato su evidenze"],
    [/\bsolitary\b/gi, "solitario"],
    [/\bscratch\b/gi, "graffiare"],
    [/\bscratching\b/gi, "graffiare"],
    [/\bscratch­ing\b/gi, "graffiare"],
    [/\bscratch\b/gi, "graffio"],
    [/\bsurveillance\b/gi, "sorveglianza"],
    [/\banimal\b/gi, "animale"],
    [/\banimalistic\b/gi, "animale"],
    [/\banimals\b/gi, "animali"],
    [/\bpathologic\b/gi, "patologico"],
    [/\bpathology\b/gi, "patologia"],
    [/\bpathology\b/gi, "patologia"],
    [/\bpathophysiology\b/gi, "fisiopatologia"],
    [/\bpathophysiologic\b/gi, "fisiopatologico"],
    [/\bblood\b/gi, "sangue"],
    [/\bbloods\b/gi, "sangue"],
    [/\bsurgical\b/gi, "chirurgico"],
    [/\bsmall intestine\b/gi, "intestino tenue"],
    [/\bseizure\b/gi, "convulsione"],
    [/\bseizures\b/gi, "convulsioni"],
    [/\bvomiting\b/gi, "vomito"],
    [/\bvomit\b/gi, "vomitare"],
    [/\bvomited\b/gi, "ha vomitato"],
    [/\bdiarrhea\b/gi, "diare"],
    [/\bdiarrhoea\b/gi, "diare"],
    [/\bdiarrheal\b/gi, "diarroico"],
    [/\btachycardia\b/gi, "tachicardia"],
    [/\barrhythmia\b/gi, "aritmia"],
    [/\barrhythmias\b/gi, "aritmie"],
    [/\barrhythmic\b/gi, "aritmico"],
    [/\bbeta\b/gi, "beta"],
    [/\bbaseline\b/gi, "base"],
    [/\bbehaviour\b/gi, "comportamento"],
    [/\bbehavior\b/gi, "comportamento"],
    [/\bbehavioral\b/gi, "comportamentale"],
    [/\bbehavior therapy\b/gi, "terapia comportamentale"],
    [/\btherapy\b/gi, "terapia"],
    [/\btherapeutic\b/gi, "terapeutico"],
    [/\bmonitor\b/gi, "monitorare"],
    [/\bALTRI_TEST_LABORATORIO\b/gi, "ALTRI TEST DI LABORATORIO"],
    [/\bALTRI TESTS\b/gi, "ALTRI TEST"],
    [/\bCONTRAINDICATIONS\/POSSIBLE INTERACTIONS\b/gi, "CONTROINDICAZIONI/POSSIBILI INTERAZIONI"],
    [/\bAGE RELATED FACTORS\b/gi, "FATTORI LEGATI ALL'ETÀ"],
    [/\bASSOCIATED CONDITIONS\b/gi, "CONDIZIONI ASSOCIATE"],
    [/\bAGE-RELATED FACTORS\b/gi, "FATTORI LEGATI ALL'ETÀ"],
    [/\bZOONOTIC POTENTIAL\b/gi, "POTENZIALE ZOONOTICO"],
    [/\bPREGNANCY\/FERTILITY\/BREEDING\b/gi, "GRAVIDANZA/FERTILITA/ALLEVAMENTO"],
    [/\bSYNONYMS\b/gi, "SINONIMI"],
    [/\bEXPECTED COURSE AND\b/gi, "CORSO PREVISTO E"],
    [/\bPROGNOSIS\b/gi, "PROGNOSI"],
    [/\bPATHOLOGIC FINDINGS\b/gi, "RISULTATI PATOLOGICI"],
    [/\bDRUG\(S\) OF CHOICE\b/gi, "FARMACI DI SCELTA"],
    [/\bALTERNATIVE DRUG\(S\)/gi, "FARMACI ALTERNATIVI"],
    [/\bALTERNATIVE DRUGS?\b/gi, "FARMACI ALTERNATIVI"],
    [/\[DIET\]/gi, "DIETA"],
    [/\[ACTIVITY\]/gi, "ATTIVITÀ"],
    [/\[DISEASE DIFFERENTIALS\]/gi, "DIAGNOSI DIFFERENZIALE"],
    [/\bTREATMENT\b/gi, "TRATTAMENTO"],
    [/\bTREATMENT PLAN\b/gi, "PIANO DI TRATTAMENTO"],
    [/\bAPPROPRIATE HEALTH CARE\b/gi, "ASSISTENZA SANITARIA"],
    [/\bNURSING CARE\b/gi, "ASSISTENZA INFERMIERISTICA"],
    [/\bCLIENT EDUCATION\b/gi, "EDUCAZIONE PROPRIETARIO"],
    [/\bSURGICAL CONSIDERATIONS\b/gi, "CONSIDERAZIONI CHIRURGICHE"],
    [/\bINFLUENCES OF SIGNALMENT\b/gi, "INFLUENZE DELLA SEGNALAZIONE"],
    [/\bPROCEDURE DIAGNOSTICHE\b/gi, "PROCEDURE DIAGNOSTICHE"],
    [/\bDIAGNOSTIC PROCEDURES\b/gi, "PROCEDURE DIAGNOSTICHE"],
    [/\bTEST EXPLANATION AND RELATED PHYSIOLOGY\b/gi, "SPIEGAZIONE TEST E FISIOLOGIA"],
    [/\bPROCEDURE EXPLANATION AND RELATED PHYSIOLOGY\b/gi, "SPIEGAZIONE PROCEDURA E FISIOLOGIA"],
    [/\bDIFFERENTIAL DIAGNOSIS\b/gi, "DIAGNOSI DIFFERENZIALE"],
    [/\bDISEASE DIFFERENTIALS\b/gi, "DIAGNOSI DIFFERENZIALE"],
    [/\bAvoid stress and limit\b/gi, "Evitare lo stress e limitare"],
    [/\buntil recovered\b/gi, "fino al recupero"],
    [/\bhistory and Segni clinici are usually sufficient for DIAGNOSI\b/gi, "anamnesi e segni clinici sono generalmente sufficienti per la diagnosi"],
    [/\bMethylxanthine assay\b/gi, "dosaggio delle metilxantine"],
    [/\brarely necessary\b/gi, "raramente necessario"],
    [/\bcan be performed on\b/gi, "può essere eseguito su"],
    [/\bstomach contents\b/gi, "contenuto dello stomaco"],
    [/\bserum\b/gi, "siero"],
    [/\burine\b/gi, "urina"],
    [/\bliver\b/gi, "fegato"],
    [/\bExcessive\b/gi, "Eccessiva"],
    [/\bingestion of\b/gi, "ingestione di"],
    [/\bchocolate\b/gi, "cioccolato"],
    [/\bmetilxanthine\b/gi, "metilxantina"],
    [/\bother\b/gi, "altri"],
    [/\bproducts?\b/gi, "prodotti"],
    [/\bcan be\b/gi, "può essere"],
    [/\bATTIVITÀ restriction only\b/gi, "La restrizione dell'attività è necessaria solo"],
    [/\bDIET\b/gi, "DIETA"],
    [/\bACTIVITY\b/gi, "ATTIVITÀ"],
    [/\bRISK FACTORS\b/gi, "FATTORI DI RISCHIO"],
    [/\bFOLLOW-UP\b/gi, "CONTROLLO"],
    [/\bFOLLOW UP\b/gi, "CONTROLLO"],
    [/\bPATIENT MONITORING\b/gi, "MONITORAGGIO PAZIENTE"],
    [/\bCONTINUED\b/gi, "CONTINUA"],
    [/\(CONTINUED\)/gi, "(continua)"],
    [/\bHISTORICAL FINDINGS\b/gi, "ANAMNESI"],
    [/\bPHYSICAL EXAMINATION FINDINGS\b/gi, "ESAME OBIETTIVO"],
    [/\bPHYSICAL EXAMINATION\b/gi, "ESAME OBIETTIVO"],
    [/\bGENERAL COMMENTS\b/gi, "NOTE"],
    [/\bGENERAL COMMENT\b/gi, "NOTA"],
    [/\bBEHAVIOR THERAPY\b/gi, "TERAPIA COMPORTAMENTALE"],
    [/\bSUGGESTED READING\b/gi, "LETTURE CONSIGLIATE"],
    [/\bRECOMMENDED READING\b/gi, "LETTURE CONSIGLIATE"],
    [/\bREFERENCE(?:S)?\b/gi, "RIFERIMENTI"],
    [/\bCLIENT EDUCATION\b/gi, "EDUCAZIONE PROPRIETARIO"],
    [/\bCLIENT EDUCATION HANDOUT AVAILABLE ONLINE\b/gi, "MANUALE EDUCATIVO DISPONIBILE ONLINE"],
    [/\bPOSSIBLE INTERACTIONS\b/gi, "POSSIBILI INTERAZIONI"],
    [/\bMONITORING AND TREATMENT\b/gi, "MONITORAGGIO E TRATTAMENTO"],
    [/\bDIAGNOSIS\b/gi, "DIAGNOSI"],
    [/\bDIFFERENTIAL DIAGNOSIS\b/gi, "DIAGNOSI DIFFERENZIALE"],
    [/\bPOSSIBLE COMPLICATIONS\b/gi, "POSSIBILI COMPLICANZE"],
    [/\bSEE ALSO\b/gi, "VEDERE ANCHE"],
    [/\bAGE-RELATED FACTORS\b/gi, "FATTORI LEGATI ALL'ETÀ"],
    [/\bAGE RELATED FACTORS\b/gi, "FATTORI LEGATI ALL'ETÀ"],
    [/\bPREGNANCY\/FERTILITY\/BREEDING\b/gi, "GRAVIDANZA/FERTILITA/ALLEVAMENTO"],
    [/\bPREGNANCY FERTILITY BREEDING\b/gi, "GRAVIDANZA/FERTILITA/ALLEVAMENTO"],
    [/\bDogs and Cats\b/gi, "CANI E GATTI"],
    [/\bDogs\b/gi, "cani"],
    [/\bCats\b/gi, "gatti"],
    [/\bDOGS\b/gi, "CANI"],
    [/\bCATS\b/gi, "GATTI"],
    [/\bdogs\b/gi, "cani"],
    [/\bcats\b/gi, "gatti"],
    [/\bCanines?\b/gi, "CANE"],
    [/\bFelines?\b/gi, "GATTO"],
    [/\bCanine\b/gi, "Canino"],
    [/\bFeline\b/gi, "Felino"],
    [/\bTable\b/gi, "Tabella"],
    [/\bTables?\b/gi, "Tabelle"],
    [/\bReference interval\b/gi, "Intervallo di riferimento"],
    [/\bReference intervals?\b/gi, "Intervalli di riferimento"],
    [/\bConversion table\b/gi, "Tabella di conversione"],
    [/\bConversion tables?\b/gi, "Tabelle di conversione"],
    [/\bReference range(s)?\b/gi, "Intervallo di riferimento"],
    [/\bReference interval(s)?\b/gi, "Intervallo di riferimento"],
    [/\bTraditional SI\*/gi, "SI tradizionale"],
    [/\bSI\*/gi, "SI"],
    [/\bSI to Traditional/gi, "Da SI a tradizionale"],
    [/\bTraditional to SI/gi, "Da tradizionale a SI"],
    [/\bSI to SI\/USA/gi, "Da SI a SI americani"],
    [/\bSI to Conventional/gi, "Da SI a convenzionale"],
    [/\bConventional to SI/gi, "Da convenzionale a SI"],
    [/\bExample Values Conversion Factors\b/gi, "Valori di esempio - fattori di conversione"],
    [/\bExample conversion factors\b/gi, "Fattori di conversione"],
    [/\bReference Intervals?\b/gi, "Intervalli di riferimento"],
    [/\bconversion factor(s)?\b/gi, "fattore/i di conversione"],
    [/\bTable\\s+(\\d+)\\b/gi, "Tabella $1"],
    [/\bLaboratory Tests?\b/gi, "Test di laboratorio"],
    [/\bLaboratory\b/gi, "Laboratorio"],
    [/\bMiscellaneous\b/gi, "Miscellanea"],
    [/\bMISCELLANEA\b/gi, "MISCELLANEA"],
    [/\bMigration\b/gi, "Migrazione"],
    [/\bTestes\b/gi, "testicoli"],
    [/\bscrotum\b/gi, "scroto"],
    [/\bafter\b/gi, "dopo"],
    [/\brare\b/gi, "raro"],
    [/\bunlikely\b/gi, "improbabile"],
    [/\bis\b/gi, "è"],
    [/\bmonths?\b/gi, "mesi"],
    [/\bthe\b/gi, "il"],
    [/\ba\b/gi, "un"],
    [/\ban\b/gi, "un"],
    [/\bto\b/gi, "a"],
    [/\bthis\b/gi, "questo"],
    [/\bthat\b/gi, "quello"],
    [/\bare\b/gi, "sono"],
    [/\bwas\b/gi, "era"],
    [/\bwere\b/gi, "erano"],
    [/\bhas\b/gi, "ha"],
    [/\bhave\b/gi, "ha"],
    [/\bdid\b/gi, "ha"],
    [/\bdoes\b/gi, "fa"],
    [/\bby\b/gi, "da"],
    [/\bwhich\b/gi, "che"],
    [/\bMedication(s)?\b/gi, "Farmaci"],
    [/\bfor example\b/gi, "ad esempio"],
    [/\bInternet Resources\b/gi, "Risorse online"],
    [/\bINTERNET RESOURCES\b/gi, "Risorse online"],
    [/\bSuggested Reading\b/gi, "Lettura consigliata"],
    [/\bSUGGESTED READING\b/gi, "Lettura consigliata"],
    [/\bForeign objects?\b/gi, "corpi estranei"],
    [/\bPyogenic\b/gi, "suppurativi"],
    [/\bsnake envenomation\b/gi, "avvelenamento da veleno di serpente"],
    [/\bAs needed and clinically justifiable\b/gi, "se necessario e clinicamente giustificabile"],
    [/\bas needed and clinically justifiable\b/gi, "se necessario e clinicamente giustificabile"],
    [/\bselected serotonin reuptake inhibitor\b/gi, "inibitore selettivo della ricaptazione della serotonina"],
    [/\bmonoamine oxidase\b/gi, "monoamino ossidasi"],
    [/\bstinging\b/gi, "puntura"],
    [/\bN\/A\b/gi, "N/D"],
    [/\bNo abnormalities detected\b/gi, "Nessuna anomalia rilevata"],
    [/\bNo abnormalities are detected\b/gi, "Nessuna anomalia rilevata"],
    [/\bNo significant abnormalities\b/gi, "Nessuna anomalia significativa"],
    [/\bunremarkable\b/gi, "Nessun rilievo"],
    [/\bPatient\b/gi, "Paziente"],
    [/\bPatients\b/gi, "Pazienti"],
    [/\bpatient\b/gi, "paziente"],
    [/\bpatients\b/gi, "pazienti"],
    [/\brestriction\b/gi, "restrizione"],
    [/\brequired\b/gi, "necessaria"],
    [/\brequired only\b/gi, "necessaria solo"],
    [/\blimit(ed)?\b/gi, "limitare"],
    [/\bAvoid\b/gi, "Evitare"],
    [/\bDrug of choice\b/gi, "farmaco di scelta"],
    [/\bAlternative drugs?\b/gi, "farmaci alternativi"],
    [/\bDrug(s)?\b/gi, "farmaco/i"],
    [/\bdrug(s)?\b/gi, "farmaco/i"],
    [/\bDosage\b/gi, "Dosaggio"],
    [/\bdosage\b/gi, "dosaggio"],
    [/\bTable\b/gi, "Tabella"],
    [/\btable\b/gi, "tabella"],
    [/\bCanine\b/gi, "cane"],
    [/\bcanine\b/gi, "cani"],
    [/\bDogs\b/gi, "cani"],
    [/\bdogs\b/gi, "cani"],
    [/\bDogs?\b/gi, "cane"],
    [/\bCats?\b/gi, "gatto"],
    [/\bcats?\b/gi, "gatti"],
    [/\bFeline\b/gi, "felino"],
    [/\bfeline\b/gi, "felino"],
    [/\bCanids\b/gi, "cani"],
    [/\bConventional\b/gi, "convenzionale"],
    [/\bconventional\b/gi, "convenzionale"],
    [/\bClinical findings\b/gi, "riscontri clinici"],
    [/\bClinical finding\b/gi, "riscontro clinico"],
    [/\bClinical Signs\b/gi, "Segni clinici"],
    [/\bClinical signs\b/gi, "Segni clinici"],
    [/\bclient education handouts?[^\\n]{0,220}?(?:for|per)[^\\n]{0,220}(?:practice|pratica)\s*/gi, ""],
    [/\bClient Education Handout available online\b/gi, "Manuale educativo disponibile online"],
    [/\bSuggested Reading\b/gi, "Letture consigliate"],
    [/\[Internet Resources\]/gi, "Risorse internet"],
    [/\bInternet Resources\b/gi, "Risorse internet"],
    [/\bInternet resources\b/gi, "Risorse internet"],
    [/\bInternet Resource\b/gi, "Risorsa internet"],
    [/\bunits?\b/gi, "unità"],
    [/\bUnit(s)?\b/gi, "Unità"],
    [/\bFindings?\b/gi, "Riscontri"],
    [/\bDIAGNOSTIC\b/gi, "Diagnostico"],
    [/\bDIAGNOSTIC FINDINGS?\b/gi, "Riscontri diagnostici"],
    [/\bClinical findings\b/gi, "riscontri clinici"],
    [/\bClinical Findings\b/gi, "Riscontri clinici"],
    [/\bClinical signs\b/gi, "Segni clinici"],
    [/\bCommon\b/gi, "Comune"],
    [/\bcommon\b/gi, "comune"],
    [/\bAcute\b/gi, "acuto"],
    [/\bacute\b/gi, "acuto"],
    [/\bChronic\b/gi, "cronico"],
    [/\bchronic\b/gi, "cronico"],
    [/\bMild\b/gi, "lieve"],
    [/\bmild\b/gi, "lieve"],
    [/\bSevere\b/gi, "grave"],
    [/\bsevere\b/gi, "grave"],
    [/\bModerate\b/gi, "moderato"],
    [/\bmoderate\b/gi, "moderato"],
    [/\bassociated\b/gi, "associato"],
    [/\bAssociated\b/gi, "Associato"],
    [/\bComplications\b/gi, "Complicanze"],
    [/\bcomplications\b/gi, "complicanze"],
    [/\bPotential\b/gi, "Potenziale"],
    [/\bpotential\b/gi, "potenziale"],
    [/\bPossibile\b/gi, "Possibile"],
    [/\bpossible\b/gi, "possibile"],
    [/\bfrequently\b/gi, "frequentemente"],
    [/\bfrequent\b/gi, "frequente"],
    [/\busually\b/gi, "generalmente"],
    [/\btypically\b/gi, "tipicamente"],
    [/\bnormally\b/gi, "normalmente"],
    [/\boften\b/gi, "spesso"],
    [/\bless\b/gi, "meno"],
    [/\bmore\b/gi, "più"],
    [/\blesser\b/gi, "minore"],
    [/\bmostly\b/gi, "principalmente"],
    [/\brarely\b/gi, "raramente"],
    [/\bGenerally\b/gi, "Generalmente"],
    [/\bRelatively\b/gi, "Relativamente"],
    [/\bUsually\b/gi, "Generalmente"],
    [/\bmay\b/gi, "può"],
    [/\bMay\b/gi, "Può"],
    [/\bcould\b/gi, "potrebbe"],
    [/\bcould\b/gi, "potrebbe"],
    [/\bshould\b/gi, "dovrebbe"],
    [/\bmust\b/gi, "deve"],
    [/\bcan\b/gi, "può"],
    [/\bwould\b/gi, "sarebbe"],
    [/\bmay\s+be\b/gi, "può essere"],
    [/\bcan\s+be\b/gi, "può essere"],
    [/\bshould\s+be\b/gi, "dovrebbe essere"],
    [/\bmay\s+need\b/gi, "può necessitare"],
    [/\bmay\s+also\b/gi, "può anche"],
    [/\bneed\s+to\s+be\b/gi, "necessitare di essere"],
    [/\bneed\s+to\b/gi, "necessità"],
    [/\bshould\s+monitor\b/gi, "monitorare"],
    [/\bif\b/gi, "se"],
    [/\bthen\b/gi, "quindi"],
    [/\bwith\b/gi, "con"],
    [/\bfor\b/gi, "per"],
    [/\bfrom\b/gi, "da"],
    [/\binto\b/gi, "in"],
    [/\binto\b/gi, "in"],
    [/\binto\b/gi, "in"],
    [/\bof\b/gi, "di"],
    [/\bwith\s+respect\s+to\b/gi, "per quanto riguarda"],
    [/\bbecause\b/gi, "poiché"],
    [/\band\b/gi, "e"],
    [/\bor\b/gi, "o"],
    [/\bnot\b/gi, "non"],
    [/\bincreased\b/gi, "aumentato"],
    [/\bdecreased\b/gi, "ridotto"],
    [/\bincreased\b/gi, "aumentato"],
    [/\bhigher\b/gi, "più alto"],
    [/\blower\b/gi, "più basso"],
    [/\byoung(ter)?\b/gi, "più giovane"],
    [/\byounger\b/gi, "più giovane"],
    [/\bYounger\b/gi, "Più giovane"],
    [/\bOlder\b/gi, "Più anziano"],
    [/\bolder\b/gi, "più anziano"],
    [/\badult\b/gi, "adulto"],
    [/\bAdult\b/gi, "Adulto"],
    [/\bcommonly\b/gi, "comunemente"],
    [/\brisk factors\b/gi, "fattori di rischio"],
    [/\brisk factor\b/gi, "fattore di rischio"],
    [/\bRadiographic Findings\b/gi, "Riscontri radiografici"],
    [/\bRadiographs?\b/gi, "Radiografie"],
    [/\bUltrasonographic Findings\b/gi, "Riscontri ultrasonografici"],
    [/\bCross-Sectional Imaging Studies\b/gi, "Studi di imaging trasversali"],
    [/\bImaging Studies\b/gi, "Studi di imaging"],
    [/\bCT\b/gi, "TC"],
    [/\bMRI\b/gi, "RM"],
    [/\bDIAGNOSI DI DIFFERENZIALE\b/gi, "Diagnosi differenziale"],
    [/\bDiagnosis Differentials?\b/gi, "Diagnosi differenziali"],
    [/\bPOSSIBLE\b/gi, "Possibile"],
    [/\blikely\b/gi, "probabilmente"],
    [/\bprobable\b/gi, "probabile"],
    [/\btendency\b/gi, "tendenza"],
    [/\bseem(s|ed)?\b/gi, "sembra"],
    [/\bappear(s|ed)?\b/gi, "apparire"],
    [/\bappear\b/gi, "appare"],
    [/\bmay appear\b/gi, "può apparire"],
    [/\bcan be seen\b/gi, "può essere visto"],
    [/\bmay be seen\b/gi, "può essere visto"],
    [/\bmay occur\b/gi, "può verificarsi"],
    [/\bmay occur in\b/gi, "può verificarsi in"],
    [/\bmay be associated\b/gi, "può essere associato a"],
    [/\bmay be required\b/gi, "può essere necessario"],
    [/\bcan be used\b/gi, "può essere utilizzato"],
    [/\bcan be considered\b/gi, "può essere considerato"],
    [/\bmay be considered\b/gi, "può essere considerato"],
    [/\bas a\b/gi, "come"],
    [/\bfor example\b/gi, "ad esempio"],
  ];

  for (const [rx, repl] of replacements.filter(([rx]) => !blockedEnglishReplacements.has(rx.source))) {
    t = t.replace(rx, repl);
  }
  return t;
}

function localizeCauseSectionEnglish(text) {
  let t = (text ?? "").toString();
  if (!t) return "";

  const replacements = [
    [/\bSee Pathophysiology\.?/gi, "Vedi fisiopatologia."],
    [/\bBPH\b/g, "IPB"],
    [/\bSquamous metaplasia\b/gi, "Metaplasia squamosa"],
    [/\bTransitional cell carcinoma\b/gi, "Carcinoma a cellule transizionali"],
    [/\bMetastatic neoplasia\b/gi, "Neoplasia metastatica"],
    [/\bAcute or chronic bacterial prostatitis\b/gi, "Prostatite batterica acuta o cronica"],
    [/\bProstatic abscess\b/gi, "Ascesso prostatico"],
    [/\bProstatic cyst\b/gi, "Cisti prostatica"],
    [/\bMyxomatous valve disease\b/gi, "Malattia valvolare mixomatosa"],
    [/\bCongenital heart disease\b/gi, "Cardiopatia congenita"],
    [/\bCongenital developmental vascular malformations?\b/gi, "Malformazioni vascolari congenite dello sviluppo"],
    [/\bCardiomyopathy\b/gi, "Cardiomiopatia"],
    [/\bDigoxin toxicity\b/gi, "Tossicità da digossina"],
    [/\bVentricular preexcitation\b/gi, "Pre-eccitazione ventricolare"],
    [/\bParaneoplastic\b/gi, "Paraneoplastica"],
    [/\bCAUSES?\b/gi, "Cause"],
    [/\bExcessive\b/gi, "Eccessiva"],
    [/\bingestion\b/gi, "ingestione"],
    [/\bInfectious\b/gi, "Infettive"],
    [/\bNoninfectious\b/gi, "Non infettive"],
    [/\bBacterial\b/gi, "Batteriche"],
    [/\bProtozoal\b/gi, "Protozoarie"],
    [/\bViral\b/gi, "Virali"],
    [/\bParasitic\b/gi, "Parassitarie"],
    [/\bToxic\b/gi, "Tossiche"],
    [/\bIdiopathic\b/gi, "Idiopatiche"],
    [/\bCongenital\b/gi, "Congenita"],
    [/\bHereditary\b/gi, "Ereditarie"],
    [/\bGenetic\b/gi, "Genetiche"],
    [/\bNeoplastic\b/gi, "Neoplastiche"],
    [/\bMetabolic\b/gi, "Metaboliche"],
    [/\bInflammatory\b/gi, "Infiammatorie"],
    [/\bMalignant\b/gi, "Maligne"],
    [/\bBenign\b/gi, "Benigne"],
    [/\bDrug-induced\b/gi, "Indotte da farmaci"],
    [/\bDrug\b/gi, "Farmaci"],
    [/\bIatrogenic\b/gi, "Iatrogene"],
    [/\bTraumatic\b/gi, "Traumatiche"],
    [/\bNutritional\b/gi, "Nutrizionali"],
    [/\bToxicity\b/gi, "Tossicità"],
    [/\bVascular\b/gi, "Vascolari"],
    [/\bDegenerative\b/gi, "Degenerative"],
    [/\bDegenerate\b/gi, "Degenerative"],
    [/\bCardiovascular\b/gi, "Cardiovascolari"],
    [/\bRespiratory\b/gi, "Respiratorie"],
    [/\bGastrointestinal\b/gi, "Gastrointestinali"],
    [/\bAllergic\b/gi, "Allergiche"],
    [/\bAge-related\b/gi, "Correlate all'età"],
    [/\bImmune-mediated\b/gi, "Immunomediata"],
    [/\bImmune related\b/gi, "Correlate al sistema immunitario"],
    [/\bEndocrine\b/gi, "Endocrine"],
    [/\bAutoimmune\b/gi, "Autoimmune"],
    [/\bInherited\b/gi, "Ereditarie"],
    [/\bHereditary anomalies\b/gi, "Anomalie ereditarie"],
    [/\bEnvironmental\b/gi, "Ambientali"],
    [/\bPrimary\b/gi, "Primarie"],
    [/\bSecondary\b/gi, "Secondarie"],
    [/\bForeign objects?\b/gi, "Corpi estranei"],
    [/\bPyogenic\b/gi, "Suppurativi"],
    [/\bSnake envenomation\b/gi, "Avvelenamento da veleno di serpente"],
    [/\bStinging\b/gi, "Puntura"],
  ];

  for (const [rx, repl] of replacements) t = t.replace(rx, repl);
  return t;
}

function normalizeSupportSectionKey(sectionName = "") {
  return (sectionName ?? "").toString().trim().toUpperCase();
}

function looksMostlyEnglishSupportText(text, sectionName = "") {
  const key = normalizeSupportSectionKey(sectionName);
  if (!SUPPORT_SECTION_KEYS.has(key)) return false;
  const words = ((text ?? "").toString().toLowerCase().match(/[a-z][a-z'-]+/g) ?? []).filter(
    (word) => !/^[ivxlcdm]+$/.test(word)
  );
  if (words.length < 6) return false;
  let hits = 0;
  for (const word of words) {
    if (RESIDUAL_SUPPORT_ENGLISH_WORDS.has(word)) hits += 1;
  }
  return hits >= 4 && hits / words.length >= 0.22;
}

function trimSupportSectionTail(text, sectionName = "") {
  const key = normalizeSupportSectionKey(sectionName);
  if (!SUPPORT_SECTION_TRIM_KEYS.has(key)) return (text ?? "").toString();
  const src = (text ?? "").toString();
  const match = src.match(SUPPORT_SECTION_TAIL_MARKER_RX);
  if (!match || match.index == null) return src;
  return src.slice(0, match.index).trimEnd();
}

function normalizeSupportSectionText(text, sectionName = "") {
  const key = normalizeSupportSectionKey(sectionName);
  let out = (text ?? "").toString();
  if (!out || !SUPPORT_SECTION_KEYS.has(key)) return out;

  if (key === "ATTIVITA") {
    out = out
      .replace(/^Restricted$/i, "Attivita limitata.")
      .replace(/^Minimize activity and stimuli\.$/i, "Ridurre al minimo attivita e stimoli.")
      .replace(/^Restricted until resolution of symptoms\.$/i, "Attivita limitata fino alla risoluzione dei sintomi.")
      .replace(/^Avoid offending allergens when possible\.$/i, "Evitare gli allergeni scatenanti quando possibile.")
      .replace(/^Limited, to reduce spread\.$/i, "Limitare l'attivita per ridurre la diffusione.")
      .replace(
        /^Restricted with CHF\.$/i,
        "Attivita limitata in caso di insufficienza cardiaca congestizia."
      )
      .replace(
        /^Avoid stress and limit activity until recovered\.$/i,
        "Evitare lo stress e limitare l'attivita fino al recupero."
      )
      .replace(/^Limited by disease severity\.$/i, "Attivita limitata in base alla gravita della malattia.")
      .replace(
        /^Restricted for first 10[\u2010-\u2014-]14 days post surgery\.$/i,
        "Attivita limitata per i primi 10-14 giorni dopo l'intervento chirurgico."
      )
      .replace(
        /^Restricted; initial cage rest in some disorders\.$/i,
        "Attivita limitata; in alcuni disturbi e indicato inizialmente il riposo in gabbia."
      )
      .replace(/^Animals with dyspnea[\u2010-\u2014-]reduce\.$/i, "Negli animali con dispnea, ridurre l'attivita.")
      .replace(
        /^Avoid unnecessary stress and exertion during an Addisonian crisis\.$/i,
        "Evitare stress e sforzi non necessari durante una crisi addisoniana."
      )
      .replace(/^Minimize patient exertion\.$/i, "Ridurre al minimo lo sforzo del paziente.")
      .replace(
        /[â€¢\u2022]\s*Restricted\.\s*[â€¢\u2022]\s*Avoid hard concussive activities \(e\.g\., running on concrete\)\./i,
        "• Attivita limitata.\n• Evitare attivita ad alto impatto (ad es. corsa sul cemento)."
      );
  } else if (key === "FOLLOW_UP") {
    out = out.replace(/^Depends on disease\.$/i, "Dipende dalla malattia.");
  } else if (key === "POSSIBILI_INTERAZIONI") {
    out = out.replace(
      /^Avoid aspirin and other nonsteroidal anti-inflammatory drugs \(NSAIDs\)\.$/i,
      "Evitare aspirina e altri farmaci antinfiammatori non steroidei (FANS)."
    );
  } else if (key === "CARATTERISTICHE_ECG") {
    out = out.replace(
      /^to confirm, monitor for arrhythmias\.$/i,
      "Per confermare, monitorare l'eventuale comparsa di aritmie."
    );
  } else if (key === "PROGNOSI") {
    out = out.replace(/^Vary with underlying cause\.$/i, "Variabile in base alla causa sottostante.");
  } else if (key === "MISCELLANEA") {
    out = out
      .replace(/^Depends on the underlying disorder\.$/i, "Dipende dal disturbo di base.")
      .replace(
        /Rupture of the excretory system and irreversible renal damage\./gi,
        "Rottura del sistema escretore e danno renale irreversibile."
      );
  }

  out = out
    .replace(/\bASSOCIATED CONDITIONS\b/gi, "CONDIZIONI ASSOCIATE")
    .replace(/\bSYNONYMS\b/gi, "SINONIMI")
    .replace(/\bAGE[\s-]RELATED FACTORS\b/gi, "FATTORI LEGATI ALL'ETA")
    .replace(/\bZOONOTIC POTENTIAL\b/gi, "POTENZIALE ZOONOTICO")
    .replace(/\bPREGNANCY\/FERTILITY\/BREEDING\b/gi, "GRAVIDANZA/FERTILITA/ALLEVAMENTO")
    .replace(/\bPREGNANCY\/FERTILITY\b/gi, "GRAVIDANZA/FERTILITA")
    .replace(/\bPOSSIBLE COMPLICATIONS\b/gi, "POSSIBILI COMPLICAZIONI")
    .replace(/\bEXPECTED COURSE AND PROGNOSIS\b/gi, "DECORSO ATTESO E PROGNOSI")
    .replace(/\bEXPECTED COURSE AND\b/gi, "DECORSO ATTESO E")
    .replace(/\bThese laboratories offer DNA-based tests:/gi, "Questi laboratori offrono test genetici basati sul DNA:")
    .replace(/\bacute respiratory distress syndrome\b/gi, "sindrome da distress respiratorio acuto")
    .replace(/\bacute hypoxemic respiratory failure\b/gi, "insufficienza respiratoria ipossiemica acuta")
    .replace(/\bacute interstitial pneumonia\b/gi, "polmonite interstiziale acuta")
    .replace(/\badult respiratory distress syndrome\b/gi, "sindrome da distress respiratorio dell'adulto")
    .replace(/\bhigh[\u2010-\u2014-]?protein pulmonary edema\b/gi, "edema polmonare ad alto contenuto proteico")
    .replace(/\bshock lung\b/gi, "polmone da shock")
    .replace(/\bhypercalcemia as paraneoplastic syndrome\b/gi, "ipercalcemia come sindrome paraneoplastica")
    .replace(/\bheavy metal toxicity\b/gi, "tossicita da metalli pesanti")
    .replace(/\besophagitis\b/gi, "esofagite")
    .replace(/\besophageal stricture\b/gi, "stenosi esofagea")
    .replace(/\besophageal perforation\b/gi, "perforazione esofagea")
    .replace(/\bgastrointestinal obstruction\b/gi, "ostruzione gastrointestinale")
    .replace(/\bintestinal obstruction\b/gi, "ostruzione intestinale")
    .replace(/\bbiliary obstruction\b/gi, "ostruzione biliare")
    .replace(/\bpancreatic abscess\b/gi, "ascesso pancreatico")
    .replace(/\bperitonitis\b/gi, "peritonite")
    .replace(/\bmetastasis\b/gi, "metastasi")
    .replace(/\bmultiple organ dysfunction syndrome\b/gi, "sindrome da disfunzione multiorgano")
    .replace(/\bsepsis\b/gi, "sepsi")
    .replace(/\bRupture of the excretory system and irreversible renal damage\./gi, "Rottura del sistema escretore e danno renale irreversibile.")
    .replace(/\bSIGNORI,\s*sindrome da disfunzione multiorgano,\s*sepsi\b/gi, "SIRS, sindrome da disfunzione multiorgano, sepsi")
    .replace(/\bI SINONIMI\b/gi, "SINONIMI")
    .replace(
      /\bBehavioral conditions associated with fear, anxiety, and aggression contexts\./gi,
      "Condizioni comportamentali associate a contesti di paura, ansia e aggressivita."
    )
    .replace(
      /\bBehavioral conditions associated with fear, anxiety, and aggression\./gi,
      "Condizioni comportamentali associate a paura, ansia e aggressivita."
    )
    .replace(/\bacute alveolar failure\b/gi, "insufficienza alveolare acuta")
    .replace(/\bacute lung injury\b/gi, "danno polmonare acuto")
    .replace(/\bcapillary leak syndrome\b/gi, "sindrome da perdita capillare")
    .replace(/\bcongestive atelectasis\b/gi, "atelettasia congestizia")
    .replace(/\bhemorrhagic lung syndrome\b/gi, "sindrome polmonare emorragica")
    .replace(/\bprogressive respiratory distress\b/gi, "distress respiratorio progressivo")
    .replace(/\btraumatic wet lung\b/gi, "polmone umido traumatico")
    .replace(/\bstroke\b/gi, "ictus")
    .replace(/\bbad breath\b/gi, "alito cattivo")
    .replace(/\bfoul breath\b/gi, "alito fetido")
    .replace(/\bmalodor\b/gi, "cattivo odore")
    .replace(/\bheat exhaustion\b/gi, "esaurimento da calore")
    .replace(/\bheat prostration\b/gi, "prostrazione da calore")
    .replace(/\bheat related disease\b/gi, "malattia correlata al calore")
    .replace(/\bheat stroke\b/gi, "colpo di calore")
    .replace(/\bmonoclonal gammopathy\b/gi, "gammopatia monoclonale")
    .replace(/\bbleeding\b/gi, "sanguinamento")
    .replace(/\bhemorrhagic diatheses\b/gi, "diatesi emorragiche")
    .replace(/\bidiopathic cerebellitis\b/gi, "cerebellite idiopatica")
    .replace(/\bwhite shaker syndrome\b/gi, "sindrome del cane bianco tremante")
    .replace(/\bidiopathic generalized tremor syndrome\b/gi, "sindrome da tremore generalizzato idiopatico")
    .replace(/\bfeline diffuse iris melanoma\b/gi, "melanoma diffuso dell'iride felina")
    .replace(/\biris melanoma\b/gi, "melanoma dell'iride")
    .replace(/\bboxer cardiomyopathy\b/gi, "cardiomiopatia del Boxer")
    .replace(/\bCertain infectious agents of concern\./gi, "Alcuni agenti infettivi di rilievo.")
    .replace(
      /\bInfection with N\. salmincola does not itself cause severe clinical disease\./gi,
      "L'infezione da N. salmincola di per se non causa una grave malattia clinica."
    )
    .replace(
      /\bN\. salmincola can cause gastrointestinal disturbances and eosinophilia in humans; N\. helminthoeca does not cause human disease\./gi,
      "N. salmincola puo causare disturbi gastrointestinali ed eosinofilia nell'uomo; N. helminthoeca non causa malattia nell'uomo."
    )
    .replace(
      /\bThis site reviews the mixed results of clinical trials using various NSAIDs in humans\./gi,
      "Questo sito riassume i risultati contrastanti degli studi clinici sull'uso di vari FANS nell'uomo."
    )
    .replace(
      /\bUsually a retrospective diagnosis by exclusion of all other causes of late-term abortion \(see Abortion, Spontaneous\) prompting midterm proactive tocodynamometry at the next pregnancy\./gi,
      "Di solito si tratta di una diagnosi retrospettiva, ottenuta per esclusione di tutte le altre cause di aborto tardivo (vedi Aborto spontaneo), che giustifica una tocodinamometria proattiva a meta gestazione nella gravidanza successiva."
    )
    .replace(
      /\bFear and Defensive Behaviors Due to Lack of Early Socialization\b/gi,
      "Paura e comportamenti difensivi dovuti alla mancanza di socializzazione precoce"
    )
    .replace(
      /\bDuring the sensitive period, between 3 and 7 weeks, the kitten must be exposed to people to prevent fearful and defensive responses to them\./gi,
      "Durante il periodo sensibile, tra 3 e 7 settimane, il gattino deve essere esposto alle persone per prevenire risposte paurose e difensive nei loro confronti."
    )
    .replace(/\bGreater concern in neonates\./gi, "Maggiore rilevanza clinica nei neonati.");

  if (key === "ABBREVIAZIONI") {
    out = out
      .replace(/\badrenocorticotropic hormone\b/gi, "ormone adrenocorticotropo")
      .replace(/\bexocrine pancreatic insufficiency\b/gi, "insufficienza pancreatica esocrina")
      .replace(/\bgastrointestinal\b/gi, "gastrointestinale")
      .replace(/\bnon-?\s*steroidal anti-inflammatory(?: drug)?\b/gi, "farmaco antinfiammatorio non steroideo")
      .replace(/\bdisseminated intravascular coagulation\b/gi, "coagulazione intravascolare disseminata")
      .replace(/\bpulmonary artery occlusion pressure\b/gi, "pressione di occlusione dell'arteria polmonare")
      .replace(/\bformerly pulmonary capillary wedge pressure\b/gi, "precedentemente pressione di incuneamento capillare polmonare")
      .replace(/\bpositive end[\u2010-\u2014-]?expiratory pressure\b/gi, "pressione positiva di fine espirazione")
      .replace(/\bpositive[\u2010-\u2014-]?pressure ventilation\b/gi, "ventilazione a pressione positiva")
      .replace(/\bsystemic inflammatory response syndrome\b/gi, "sindrome da risposta infiammatoria sistemica")
      .replace(/\bpolyuria\/polydipsia\b/gi, "poliuria/polidipsia")
      .replace(/\banemia of inflammatory disease\b/gi, "anemia da malattia infiammatoria")
      .replace(/\balkaline phosphatase\b/gi, "fosfatasi alcalina")
      .replace(/\balanine aminotransferase\b/gi, "alanina aminotransferasi")
      .replace(/\baspartate aminotransferase\b/gi, "aspartato aminotransferasi")
      .replace(/\bchronic kidney disease\b/gi, "malattia renale cronica")
      .replace(/\bextramedullary hematopoiesis\b/gi, "emopoiesi extramidollare")
      .replace(/\berythropoietin\b/gi, "eritropoietina")
      .replace(/\bfeline leukemia virus\b/gi, "virus della leucemia felina")
      .replace(/\bfeline immunodeficiency virus\b/gi, "virus dell'immunodeficienza felina")
      .replace(/\bcanine distemper virus\b/gi, "virus del cimurro canino")
      .replace(/\bof canine distemper\b/gi, "del cimurro canino")
      .replace(/\bcerebrospinal fluid\b/gi, "liquido cerebrospinale")
      .replace(/\bimmunoglobulin\b/gi, "immunoglobulina")
      .replace(/\breverse transcriptase polymerase chain reaction\b/gi, "reazione a catena della polimerasi con trascrittasi inversa")
      .replace(/\bkeratoconjunctivitis sicca\b/gi, "cheratocongiuntivite secca")
      .replace(/\bimmunofluorescent antibody\b/gi, "anticorpo immunofluorescente")
      .replace(/\bselective serotonin reuptake inhibitor\b/gi, "inibitore selettivo della ricaptazione della serotonina")
      .replace(/\btricyclic antidepressant\b/gi, "antidepressivo triciclico")
      .replace(/\bangiotensin-converting enzyme\b/gi, "enzima di conversione dell'angiotensina")
      .replace(/\bangiotensin receptor blocker\b/gi, "bloccante del recettore dell'angiotensina")
      .replace(/\bhyaluronic acid synthase 2\b/gi, "sintasi 2 dell'acido ialuronico")
      .replace(/\bhyaluronic acid\b/gi, "acido ialuronico")
      .replace(/\bfeline herpesvirus\b/gi, "herpesvirus felino")
      .replace(/\bfeline panleukopenia virus\b/gi, "virus della panleucopenia felina")
      .replace(/\bmodified live virus\b/gi, "virus vivo modificato")
      .replace(/\bactivated partial thromboplastin time\b/gi, "tempo di tromboplastina parziale attivata")
      .replace(/\bprothrombin time\b/gi, "tempo di protrombina")
      .replace(/\bpartial thromboplastin time\b/gi, "tempo di tromboplastina parziale")
      .replace(/\bred blood cell\b/gi, "globulo rosso")
      .replace(/\bblood glucose\b/gi, "glicemia")
      .replace(/\bdiabetes mellitus\b/gi, "diabete mellito")
      .replace(/\bpacked cell volume\b/gi, "volume delle cellule impaccate")
      .replace(/\bpupillary light reflex\b/gi, "riflesso pupillare alla luce")
      .replace(/\bretinal pigment epithelium\b/gi, "epitelio pigmentato retinico")
      .replace(/\bsudden acquired retinal degeneration syndrome\b/gi, "sindrome da degenerazione retinica acquisita improvvisa")
      .replace(/\bsystemic lupus erythematosus\b/gi, "lupus eritematoso sistemico")
      .replace(/\belectroencephalogram\b/gi, "elettroencefalogramma")
      .replace(/\bIV lipid emulsion\b/gi, "emulsione lipidica endovenosa");
  }

  out = trimSupportSectionTail(out, key);
  out = out.replace(/\bN\/A\b/gi, "N/D");
  out = out.replace(/\bFARMACI ALTERNATIVI\s+N\/D(?:\s+SEGUITO)?\b/gi, "");
  out = out.replace(/\bSEGUITO\b$/i, "");
  out = out.replace(/^\s*(?:N\/A(?:\s+FARMACI ALTERNATIVI\s+N\/A)?|N\/D(?:\s+FARMACI ALTERNATIVI\s+N\/D)?|\.)\s*$/i, "");
  out = out.replace(/\bDECORSO ATTESO E\s*$/i, "");
  out = out.replace(/\bLettura consigliata\s*$/i, "");
  out = out.replace(/^\s*RISORSE INTERNET\s*$/i, "");
  out = out.replace(/\n{3,}/g, "\n\n").trim();

  if (!out) return "";
  if (/^(?:https?:\/\/|www\.)/i.test(out)) return "";
  if (looksMostlyEnglishSupportText(out, key)) return "";
  return out;
}

function normalizeSectionDisplayText(text, sectionName = "") {
  let normalizedText = normalizeSupportSectionText((text ?? "").toString(), sectionName);
  normalizedText = normalizedText.replace(INLINE_SECTION_MARKER_RX, " ");
  normalizedText = localizeResidualEnglish(normalizedText);
  normalizedText = normalizeSupportSectionText(normalizedText, sectionName);
  normalizedText = normalizedText.replaceAll(INLINE_UPDATES_MARKER, " ").trim();
  normalizedText = normalizedText.replace(/^\s*&\s*$/gm, "").trim();
  normalizedText = normalizedText.replace(/\n{3,}/g, "\n\n");


  if (!normalizedText || /^N\/D$/i.test(normalizedText) || /^N\/A$/i.test(normalizedText)) return "";
  return normalizedText;
}

function formatSectionHtml(text, query, sectionName = "") {
  const normalizedText = normalizeSectionDisplayText(text, sectionName);
  if (!normalizedText) return "";

  const lines = normalizedText.replaceAll("\r\n", "\n").split("\n");
  const blocks = [];
  const paragraph = [];
  let listType = null;
  let listItems = [];
  const inlineBulletRx = /\s*[•\u2022]\s+/;
  const splitInlineBullets = (value) =>
    (value ?? "")
      .toString()
      .split(inlineBulletRx)
      .map((x) => x.trim())
      .filter(Boolean);

  const flushParagraph = () => {
    if (!paragraph.length) return;
    const content = paragraph.join("\n").trim();
    if (content) blocks.push({ type: "p", content });
    paragraph.length = 0;
  };

  const flushList = () => {
    if (!listType || !listItems.length) {
      listType = null;
      listItems = [];
      return;
    }
    blocks.push({ type: listType, items: [...listItems] });
    listType = null;
    listItems = [];
  };

  for (const rawLine of lines) {
    const line = (rawLine ?? "").toString();
    const trimmed = line.trim();

    if (!trimmed) {
      flushParagraph();
      flushList();
      continue;
    }

    const inlineParts = splitInlineBullets(trimmed);
    if (inlineParts.length > 1 && !/^\s*[-*\u2022]\s+/.test(line)) {
      if (listType) flushList();
      if (inlineParts[0]) {
        paragraph.push(inlineParts[0]);
        flushParagraph();
      }
      blocks.push({ type: "ul", items: inlineParts.slice(1) });
      continue;
    }

    const unordered = line.match(/^\s*[-*\u2022]\s+(.+)$/);
    const ordered = line.match(/^\s*\d+[\.\)]\s+(.+)$/);
    if (unordered || ordered) {
      const nextListType = unordered ? "ul" : "ol";
      if (paragraph.length) flushParagraph();
      if (listType && listType !== nextListType) flushList();
      listType = nextListType;
      if (unordered) {
        listItems.push(...splitInlineBullets(unordered[1]));
      } else {
        listItems.push((ordered[1] ?? "").trim());
      }
      continue;
    }

    if (listType) flushList();
    paragraph.push(trimmed);
  }

  flushParagraph();
  flushList();

  if (!blocks.length) return "";

  return blocks
    .map((block) => {
      if (block.type === "p") {
        return `<p>${highlight(block.content, query).replaceAll("\n", "<br />")}</p>`;
      }
      if (block.type === "ul" || block.type === "ol") {
        const items = block.items.map((item) => `<li>${highlight(item, query)}</li>`).join("");
        return `<${block.type}>${items}</${block.type}>`;
      }
      return "";
    })
    .join("");
}

function safeExternalSourceUrl(value) {
  const raw = (value ?? "").toString().trim();
  if (!raw) return "";
  try {
    const parsed = new URL(raw);
    return parsed.protocol === "https:" || parsed.protocol === "http:" ? parsed.href : "";
  } catch {
    return "";
  }
}

function formatExternalSourcesHtml(entry, query) {
  const references = Array.isArray(entry?.raw?.fonti_esterne) ? entry.raw.fonti_esterne : [];
  if (!references.length) return "";
  const catalog = new Map((state.db?.fonti_catalogo ?? []).map((source) => [source?.id, source]));

  const rows = references.map((reference) => {
    const canonical = catalog.get(reference?.fonte_id) || {};
    const title = canonical.titolo || reference?.titolo || reference?.fonte_id || "Fonte senza titolo";
    const url =
      safeExternalSourceUrl(canonical.canonical_url) ||
      safeExternalSourceUrl(reference?.url) ||
      safeExternalSourceUrl(canonical.url);
    const metadata = [];
    const year = canonical.anno || reference?.anno;
    const category = canonical.categoria || reference?.categoria;
    const pages = Array.isArray(reference?.pagine) ? reference.pagine.filter((page) => page !== "") : [];
    if (year) metadata.push(String(year));
    if (category) metadata.push(String(category));
    if (pages.length) metadata.push(`pagine ${pages.join(", ")}`);
    const titleHtml = url
      ? `<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${highlight(title, query)}<span class="sr-only"> (apre in una nuova scheda)</span></a>`
      : `<span>${highlight(title, query)}</span>`;
    return `<li>${titleHtml}${metadata.length ? `<div class="external-source__meta">${escapeHtml(metadata.join(" · "))}</div>` : ""}</li>`;
  });

  return `<p class="external-sources__notice">Riferimenti associati alla voce; non equivalgono a citazioni puntuali di ogni affermazione.</p><ul class="external-sources">${rows.join("")}</ul>`;
}

// ── Cross-link: trasforma nomi di voci in link navigabili ──
const CROSSLINK_SECTION_KEYS = new Set([
  "VEDERE_ANCHE", "SEE_ALSO", "DIAGNOSI_DIFFERENZIALE", "DIFFERENTIAL DIAGNOSIS",
  "POSSIBILI_COMPLICAZIONI", "POSSIBLE COMPLICATIONS", "VARIE", "MISCELLANEOUS",
]);

function buildCrossLinkIndex() {
  if (state._crossLinkIndex) return state._crossLinkIndex;
  const index = new Map();
  for (const entry of state.normalized ?? []) {
    if (isSearchBlockedEntry(entry)) continue;
    const nameNorm = normalizeForSearch(entry.name);
    if (nameNorm && nameNorm.length >= 4 && !index.has(nameNorm)) {
      index.set(nameNorm, entry.idx);
    }
  }
  state._crossLinkIndex = index;
  return index;
}

function linkifyCrossReferences(html, sectionName) {
  if (!CROSSLINK_SECTION_KEYS.has(sectionName)) return html;
  const index = buildCrossLinkIndex();
  if (!index.size) return html;

  // Estrai i nomi candidati dal testo (separati da punto, virgola, bullet)
  const tempDiv = document.createElement("div");
  tempDiv.innerHTML = html;
  const textContent = tempDiv.textContent || "";

  // Split per separatori comuni nelle sezioni VEDERE_ANCHE
  const candidates = textContent
    .split(/[•\u2022.,;\n]+/)
    .map(s => s.trim())
    .filter(s => s.length >= 4 && s.length <= 80);

  let result = html;
  const linked = new Set();
  for (const candidate of candidates) {
    const candidateNorm = normalizeForSearch(candidate);
    if (!candidateNorm || candidateNorm.length < 4) continue;
    if (linked.has(candidateNorm)) continue;

    // Match esatto
    let matchIdx = index.get(candidateNorm);

    // Match parziale: cerca se il candidato è contenuto in un nome di voce
    if (matchIdx === undefined) {
      for (const [nameNorm, idx] of index) {
        if (nameNorm.includes(candidateNorm) || candidateNorm.includes(nameNorm)) {
          if (Math.min(nameNorm.length, candidateNorm.length) / Math.max(nameNorm.length, candidateNorm.length) > 0.5) {
            matchIdx = idx;
            break;
          }
        }
      }
    }

    if (matchIdx !== undefined) {
      const escaped = escapeHtml(candidate).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      const rx = new RegExp(`(?<![<\\w])${escaped}(?![\\w>])`, "i");
      const replacement = `<a href="#" class="crosslink" data-idx="${matchIdx}">${escapeHtml(candidate)}</a>`;
      const newResult = result.replace(rx, replacement);
      if (newResult !== result) {
        result = newResult;
        linked.add(candidateNorm);
      }
    }
  }
  return result;
}

function toLowerSafe(s) {
  return (s ?? "").toString().toLowerCase();
}

function getFirstSectionValue(sections, keys) {
  const src = sections ?? {};
  for (const key of keys) {
    const value = src[key];
    if (value == null) continue;
    const txt = value.toString().trim();
    if (txt) return txt;
  }
  return "";
}

function splitClinicalPhrases(text) {
  const src = (text ?? "").toString();
  if (!src) return [];
  const clean = src
    .replaceAll("\r\n", "\n")
    .replace(/[•\u2022]/g, "\n")
    .replace(/[;|]/g, "\n")
    .replace(/\u2013|\u2014/g, "-");

  const chunksWithSentenceBreaks = clean.replace(/([.!?])\s+(?=[A-ZÀ-Ý])/g, "$1\n");
  const rawChunks = chunksWithSentenceBreaks.split(/\n+/g);
  const out = [];

  for (const raw of rawChunks) {
    let item = raw.trim();
    if (!item) continue;

    item = item
      .replace(/\([^)]*\)/g, " ")
      .replace(/\[[^\]]*\]/g, " ")
      .replace(/\b(ad es\.?|ad esempio|es\.?)\b/gi, " ")
      .replace(/\s+/g, " ")
      .trim();

    if (!item) continue;
    const norm = normalizeForSearch(item);
    if (!norm) continue;
    if (norm.length < 5 || norm.length > 96) continue;
    if (/\b(mg|kg|ml|mcg|ug|po|iv|im|sc|ui|iu|q[0-9]|ore|giorni?)\b/.test(norm)) continue;
    if (/^[0-9\s.\-]+$/.test(norm)) continue;
    if (isGenericTriagePhrase(norm)) continue;

    const words = norm.split(" ").filter(Boolean);
    if (words.length < 2 || words.length > 14) continue;

    out.push(item);
  }

  return out;
}

function isGenericTriagePhrase(norm) {
  const n = (norm ?? "").trim();
  if (!n) return true;
  if (TRIAGE_GENERIC_PHRASES.has(n)) return true;
  if (/^risultati? dell/.test(n)) return true;
  if (/^(risultati?|esame|diagnosi|trattamento|farmaci|prognosi|prevenzione|monitoraggio|anamnesi)\b/.test(n))
    return true;
  if (/\b(follow up|abbreviazioni|panoramica|definizione|fisiopatologia|genetica)\b/.test(n)) return true;
  return false;
}

function isLikelyExamPhrase(norm) {
  const n = (norm ?? "").trim();
  if (!n) return false;
  if (isGenericTriagePhrase(n)) return false;
  if (/\b(figura|figure|tabella|table|lettura|autore|ringraziamenti|capitolo)\b/.test(n)) return false;
  if (n.length < 6 || n.length > 88) return false;
  const words = n.split(" ").filter(Boolean);
  if (words.length < 2 || words.length > 12) return false;
  return EXAM_HINT_WORDS.some((k) => n.includes(k));
}

function examSuggestionIdFromDescriptor(descriptor, rawNorm = "") {
  if (descriptor?.id) return `${EXAM_SUGGESTION_ID_PREFIX}${descriptor.id}`;
  return (rawNorm ?? "").toString().trim();
}

function getExamDescriptorBySuggestionNorm(norm) {
  const raw = (norm ?? "").toString().trim();
  if (!raw) return null;
  if (raw.startsWith(EXAM_SUGGESTION_ID_PREFIX)) {
    const id = raw.slice(EXAM_SUGGESTION_ID_PREFIX.length);
    return EXAM_CANONICAL_BY_ID.get(id) ?? null;
  }
  return {
    id: "",
    label: prettyToken(raw),
    patterns: [raw],
    contextTokens: [],
    fallbackFindings: [prettyToken(raw)],
    negativeFallback: "assenza del reperto atteso nel ramo positivo",
  };
}

function matchesExamPattern(norm, pattern) {
  const src = (norm ?? "").toString().trim();
  if (!src || !pattern) return false;
  if (Array.isArray(pattern)) return pattern.every((token) => src.includes((token ?? "").toString().trim()));
  return src.includes((pattern ?? "").toString().trim());
}

function matchesExamDescriptorNorm(norm, descriptor) {
  if (!descriptor) return false;
  const src = (norm ?? "").toString().trim();
  if (!src) return false;
  return (descriptor.patterns ?? []).some((pattern) => matchesExamPattern(src, pattern));
}

function isNonActionableExamPhrase(norm) {
  const n = (norm ?? "").toString().trim();
  if (!n) return true;
  if (EXAM_NON_ACTIONABLE_RX.test(n)) return true;
  if (/^(reperti|findings)\b/.test(n)) return true;
  if (/\b(follow up|monitoraggio|regolarmente|periodicamente)\b/.test(n)) return true;
  return false;
}

function findExamDescriptorsForPhrase(norm, label = "") {
  const src = (norm ?? label ?? "").toString().trim();
  if (!src || !isLikelyExamPhrase(src) || isNonActionableExamPhrase(src)) return [];
  const hits = EXAM_CANONICAL_DEFINITIONS.filter((descriptor) => matchesExamDescriptorNorm(src, descriptor));
  if (hits.length) return hits;
  if (!EXAM_FINDING_HINT_RX.test(src)) return [];
  return [
    {
      id: "",
      label: prettyToken(label || src),
      patterns: [src],
      contextTokens: [],
      fallbackFindings: [prettyToken(label || src)],
      negativeFallback: "assenza del reperto descritto nel ramo positivo",
    },
  ];
}

function entryMatchesExamDescriptor(entry, descriptor) {
  if (!entry || !descriptor) return false;
  const search = entry.examSearch || normalizeForSearch(entry.examText || "");
  if (matchesExamDescriptorNorm(search, descriptor)) return true;
  for (const item of entry?.pathologyProfile?.discriminatingExams ?? []) {
    if (matchesExamDescriptorNorm(item?.norm ?? "", descriptor)) return true;
  }
  for (const rawNorm of entry.examPhraseNorms ?? []) {
    if (matchesExamDescriptorNorm(rawNorm, descriptor)) return true;
  }
  return false;
}

function isExamFindingContent(norm, descriptor) {
  const n = (norm ?? "").toString().trim();
  if (!n || n.length < 12) return false;
  if (isGenericTriagePhrase(n) || isNonActionableExamPhrase(n)) return false;
  if (matchesExamDescriptorNorm(n, descriptor) && !EXAM_FINDING_HINT_RX.test(n)) return false;
  if (EXAM_FINDING_HINT_RX.test(n)) return true;
  return (descriptor?.contextTokens ?? []).some((token) => n.includes(token));
}

function cleanExamEvidenceText(text, maxLen = 168) {
  const compact = (text ?? "")
    .toString()
    .replace(/\s+/g, " ")
    .replace(/^[\u2022\-:;,\s.]+/, "")
    .replace(/\s+[;:,\-]+$/, "")
    .trim();
  return clampSnippet(compact, maxLen);
}

function collectExamEvidenceFromEntry(entry, descriptor, maxItems = 4) {
  const phrases =
    Array.isArray(entry?.examPhrases) && entry.examPhrases.length ? entry.examPhrases : splitClinicalPhrases(entry?.examText ?? "");
  if (!phrases.length || !descriptor) return [];

  const found = [];
  let carry = 0;

  for (const phrase of phrases) {
    const norm = normalizeForSearch(phrase);
    if (!norm) continue;

    const directHit = matchesExamDescriptorNorm(norm, descriptor);
    const phraseLooksLikeExam = isLikelyExamPhrase(norm);

    if (directHit) carry = 3;
    else if (phraseLooksLikeExam && carry > 0) carry = 0;

    const contextualHit = carry > 0 && !phraseLooksLikeExam;
    const informative = isExamFindingContent(norm, descriptor);

    if ((directHit || contextualHit) && informative) {
      let score = 1;
      if (directHit) score += 2.4;
      if (contextualHit) score += 1.1;
      if (EXAM_FINDING_HINT_RX.test(norm)) score += 1.6;
      for (const token of descriptor.contextTokens ?? []) {
        if (norm.includes(token)) score += 0.35;
      }
      found.push({
        norm,
        text: cleanExamEvidenceText(phrase),
        score,
      });
    }

    if (carry > 0 && !directHit) carry -= 1;
  }

  const deduped = new Map();
  for (const item of found) {
    const prev = deduped.get(item.norm);
    if (!prev || item.score > prev.score) deduped.set(item.norm, item);
  }
  return [...deduped.values()]
    .sort((a, b) => b.score - a.score || a.text.length - b.text.length)
    .slice(0, maxItems);
}

function summarizeExamEvidence(rows, descriptor, maxItems = 3) {
  const map = new Map();
  for (const row of rows ?? []) {
    const rowWeight = Math.max(0.25, (Number(row?.probability) || 0) / 100);
    for (const item of collectExamEvidenceFromEntry(row?.entry, descriptor, 4)) {
      const prev = map.get(item.norm) ?? {
        text: item.text,
        score: 0,
        sources: 0,
      };
      prev.score += item.score + rowWeight;
      prev.sources += 1;
      map.set(item.norm, prev);
    }
  }

  return [...map.values()]
    .sort((a, b) => b.score - a.score || b.sources - a.sources || a.text.length - b.text.length)
    .slice(0, maxItems)
    .map((item) => item.text);
}

function hasExamPhrase(entry, examNorm) {
  if (!entry || !examNorm) return false;
  const descriptor = getExamDescriptorBySuggestionNorm(examNorm);
  if (descriptor?.id) return entryMatchesExamDescriptor(entry, descriptor);
  if (entry?.pathologyProfile?.discriminatingExams) {
    for (const item of entry.pathologyProfile.discriminatingExams) {
      if ((item?.norm ?? "") === examNorm) return true;
    }
  }
  const norms = entry?.examPhraseNorms;
  if (!Array.isArray(norms)) return false;
  return norms.includes(examNorm);
}

function dedupePhrases(items, maxItems = 42) {
  const seen = new Set();
  const out = [];
  for (const item of items) {
    const norm = normalizeForSearch(item);
    if (!norm || seen.has(norm)) continue;
    seen.add(norm);
    out.push(item);
    if (out.length >= maxItems) break;
  }
  return out;
}

function computeSymptomDocumentFrequency(entries) {
  const df = new Map();
  for (const entry of entries ?? []) {
    const local = new Set([
      ...(entry.symptomTokenSet ?? new Set(entry.symptomTokens ?? [])),
      ...(entry.differentialTokenSet ?? new Set(entry.differentialTokens ?? [])),
    ]);
    for (const token of local) {
      const t = (token ?? "").toString().trim();
      if (!t) continue;
      df.set(t, (df.get(t) ?? 0) + 1);
    }
  }
  return df;
}

function computeSymptomPhraseDocumentFrequency(entries) {
  const df = new Map();
  for (const entry of entries ?? []) {
    const local = new Set(entry.symptomPhraseNorms ?? []);
    for (const norm of local) {
      const t = (norm ?? "").toString().trim();
      if (!t) continue;
      df.set(t, (df.get(t) ?? 0) + 1);
    }
  }
  return df;
}

function computeExamPhraseDocumentFrequency(entries) {
  const df = new Map();
  for (const entry of entries ?? []) {
    const local = new Set(entry.examPhraseNorms ?? []);
    for (const norm of local) {
      const t = (norm ?? "").toString().trim();
      if (!t) continue;
      df.set(t, (df.get(t) ?? 0) + 1);
    }
  }
  return df;
}

function hasTokenInSection(entry, sectionKey, tokenNorm) {
  const sec = normalizeForSearch(entry?.sections?.[sectionKey] ?? "");
  if (!sec || !tokenNorm) return false;
  const txt = tokenNorm.includes("_") ? tokenNorm.replaceAll("_", " ") : tokenNorm;
  return containsNormalizedTerm(sec, txt);
}

function detectProfileDuration(symptomsSearch, fullSearch) {
  const blob = `${symptomsSearch ?? ""} ${fullSearch ?? ""}`.trim();
  if (!blob) return "unknown";
  const acute = /\b(?:acut\w*|improvvis\w*|sudden|recent\w*|nelle\s+ultime\s+ore)\b/.test(blob);
  const chronic = /\b(?:cronic\w*|persisten\w*|ricorrent\w*|da\s+settimane|da\s+mesi)\b/.test(blob);
  if (acute && !chronic) return "acute";
  if (chronic && !acute) return "chronic";
  if (acute && chronic) return "mixed";
  return "unknown";
}

function countRegexHits(text, re) {
  const src = (text ?? "").toString();
  if (!src) return 0;
  const flags = re.flags.includes("g") ? re.flags : `${re.flags}g`;
  const rx = new RegExp(re.source, flags);
  return [...src.matchAll(rx)].length;
}

function scorePrevalenceText(rawText) {
  const src = (rawText ?? "").toString();
  const trimmed = (() => {
    const match = src.match(PREVALENCE_SECTION_TAIL_RX);
    if (!match || match.index == null) return src;
    return src.slice(0, match.index).trimEnd();
  })();
  let norm = normalizeForSearch(trimmed);
  if (!norm) return 0;

  let score = 0;
  for (const item of PREVALENCE_NEGATIVE_HINTS) {
    const hits = countRegexHits(norm, item.re);
    if (!hits) continue;
    score += hits * item.delta;
    norm = norm.replace(item.re, " ");
  }
  for (const item of PREVALENCE_POSITIVE_HINTS) {
    const hits = countRegexHits(norm, item.re);
    if (!hits) continue;
    score += hits * item.delta;
  }

  const pctValues = [...trimmed.matchAll(PREVALENCE_PERCENT_RX)]
    .map((m) => Number.parseFloat((m?.[1] ?? "").replace(",", ".")))
    .filter((v) => Number.isFinite(v));
  if (pctValues.length) {
    const minPct = Math.min(...pctValues);
    const maxPct = Math.max(...pctValues);
    if (maxPct >= 20) score += 0.12;
    else if (maxPct >= 10) score += 0.08;
    else if (maxPct >= 3) score += 0.04;
    else if (maxPct < 0.5) score -= 0.16;
    else if (maxPct < 1) score -= 0.1;

    if (minPct < 2 && maxPct >= 10) score *= 0.35;
  }

  if (PREVALENCE_TEXT_UNCERTAIN_RX.test(norm)) score *= 0.6;
  if (PREVALENCE_COMPARATIVE_RX.test(norm) && score > 0) score *= 0.55;
  return clampNumber(score, BAYES_PROFILE_PRIOR.prevalenceBiasMin, BAYES_PROFILE_PRIOR.prevalenceBiasMax);
}

function computePathologyPrevalenceBias(entry) {
  if ((entry?.kind ?? "").toString().toLowerCase() !== "disease") return 0;
  const prevalenceText = getFirstSectionValue(entry?.sections, PREVALENCE_SECTION_KEYS);
  if (!prevalenceText) return 0;
  return scorePrevalenceText(prevalenceText);
}

function computeTokenLikelihoodFromEvidence(item) {
  const evidenceScore = Math.max(0, Number(item?.score) || 0);
  const strength = Math.min(1.55, Math.log1p(evidenceScore));
  const sectionBoost =
    (item?.inSigns ? 0.1 : 0) +
    (item?.inPhysical ? 0.08 : 0) +
    (item?.inHistory ? 0.04 : 0);
  const base = item?.inSigns || item?.inPhysical ? 0.57 : item?.inHistory ? 0.52 : 0.48;
  return clampNumber(base + 0.09 * strength + sectionBoost, 0.46, 0.9);
}

function computeDifferentialLikelihoodFromEvidence(item) {
  const evidenceScore = Math.max(0, Number(item?.score) || 0);
  const strength = Math.min(1.25, Math.log1p(evidenceScore));
  return clampNumber(0.44 + 0.06 * strength, 0.43, 0.62);
}

function buildPathologyProfile(entry, symptomDf, examDf, totalN) {
  const N = Math.max(1, totalN || 1);
  const tokenScores = [];
  for (const token of entry.symptomTokenSet ?? []) {
    const norm = (token ?? "").toString().trim();
    if (!norm) continue;
    if (isGenericTriageToken(norm)) continue;
    if (!isActionableQuestionToken(norm)) continue;

    const df = symptomDf.get(norm) ?? 1;
    const idf = Math.log((N + 1) / (df + 1));
    const inSigns = hasTokenInSection(entry, "SEGNI_CLINICI", norm) || hasTokenInSection(entry, "SIGNS", norm);
    const inHistory = hasTokenInSection(entry, "ANAMNESI", norm) || hasTokenInSection(entry, "HISTORICAL FINDINGS", norm);
    const inPhysical =
      hasTokenInSection(entry, "ESAME_OBIETTIVO", norm) || hasTokenInSection(entry, "PHYSICAL EXAMINATION FINDINGS", norm);
    const sectionWeight = (inSigns ? 1.15 : 0) + (inHistory ? 0.8 : 0) + (inPhysical ? 1.0 : 0) + (!inSigns && !inHistory && !inPhysical ? 0.6 : 0);
    const score = Math.max(0, sectionWeight) * (0.35 + idf);
    tokenScores.push({ norm, score, inSigns, inHistory, inPhysical });
  }

  tokenScores.sort((a, b) => b.score - a.score || a.norm.localeCompare(b.norm));
  const cardinal = tokenScores
    .filter((x) => x.score >= 0.9 && (x.inSigns || x.inPhysical))
    .slice(0, 6)
    .map((x) => x.norm);
  const secondary = tokenScores
    .filter((x) => !cardinal.includes(x.norm))
    .slice(0, 14)
    .map((x) => x.norm);

  const differentialScores = [];
  for (const token of entry.differentialTokenSet ?? []) {
    const norm = (token ?? "").toString().trim();
    if (!norm) continue;
    if (isGenericTriageToken(norm)) continue;
    if (!isActionableQuestionToken(norm)) continue;
    if (cardinal.includes(norm) || secondary.includes(norm)) continue;

    const df = symptomDf.get(norm) ?? 1;
    const idf = Math.log((N + 1) / (df + 1));
    // I token dalla diagnosi differenziale sono utili per ranking, ma meno affidabili dei segni clinici.
    const score = 0.5 * (0.3 + idf);
    differentialScores.push({ norm, score });
  }
  differentialScores.sort((a, b) => b.score - a.score || a.norm.localeCompare(b.norm));
  const differential = differentialScores.slice(0, 10).map((x) => x.norm);
  const symptomLikelihoodByNorm = Object.create(null);
  for (const item of tokenScores.slice(0, 28)) {
    symptomLikelihoodByNorm[item.norm] = {
      likelihood: computeTokenLikelihoodFromEvidence(item),
      score: Number((Number(item.score) || 0).toFixed(3)),
      tier: cardinal.includes(item.norm) ? "cardinal" : "secondary",
    };
  }
  for (const item of differentialScores.slice(0, 12)) {
    if (symptomLikelihoodByNorm[item.norm]) continue;
    symptomLikelihoodByNorm[item.norm] = {
      likelihood: computeDifferentialLikelihoodFromEvidence(item),
      score: Number((Number(item.score) || 0).toFixed(3)),
      tier: "differential",
    };
  }

  const examItems = [];
  for (const norm of new Set(entry.examPhraseNorms ?? [])) {
    if (!isLikelyExamPhrase(norm)) continue;
    const df = examDf.get(norm) ?? 1;
    const idf = Math.log((N + 1) / (df + 1));
    examItems.push({
      norm,
      label: entry.examPhraseLabels?.get(norm) ?? norm,
      score: idf,
    });
  }
  examItems.sort((a, b) => b.score - a.score || a.label.localeCompare(b.label));

  return {
    cardinalSymptoms: cardinal,
    secondarySymptoms: secondary,
    differentialSymptoms: differential,
    discriminatingExams: examItems.slice(0, 10).map((x) => ({ norm: x.norm, label: x.label })),
    symptomLikelihoodByNorm,
    prevalenceBias: computePathologyPrevalenceBias(entry),
    species: entry.species,
    age: entry.ageProfile,
    sex: entry.sexProfile,
    durationHint: detectProfileDuration(entry.symptomsSearch, entry.fullSearch),
  };
}

function detectSpecies(name, sections, fullText) {
  const signalment = getFirstSectionValue(sections, SIGNALMENT_SECTION_KEYS);
  const blob = normalizeForSearch(`${name} ${signalment} ${(fullText ?? "").toString().slice(0, 1300)}`);
  const dog = /\b(cane|cani|canina|canino|canine|dog|dogs)\b/.test(blob);
  const cat = /\b(gatto|gatti|felina|felino|feline|cat|cats)\b/.test(blob);
  return { dog, cat };
}

function detectAgeProfile(name, sections, fullText) {
  const signalment = getFirstSectionValue(sections, SIGNALMENT_SECTION_KEYS);
  const blob = normalizeForSearch(`${name} ${signalment} ${(fullText ?? "").toString().slice(0, 1800)}`);
  let young = /\b(cucciol|gattin|puppy|kitten|juvenil|neonat|pediatric|pediatr|young|lattant)\b/.test(blob);
  let adult = /\b(adult|adulto|adulta|adulti)\b/.test(blob);
  let senior = /\b(senior|geriatr|anzian|old|aged|vecchi|vecchio|older)\b/.test(blob);

  if (!young && /\b([1-9]|10|11)\s*(mese|mesi|month|months)\b/.test(blob)) young = true;
  if (!senior && /\b(10|11|12|13|14|15|16|17|18|19|20)\s*(anni|anno|year|years)\b/.test(blob)) senior = true;
  if (!adult && /\b([2-9])\s*(anni|anno|year|years)\b/.test(blob) && !senior) adult = true;

  return { young, adult, senior };
}

function detectSexProfile(name, sections, fullText) {
  const signalment = getFirstSectionValue(sections, SIGNALMENT_SECTION_KEYS);
  const blob = normalizeForSearch(`${name} ${signalment} ${(fullText ?? "").toString().slice(0, 1700)}`);
  const male = /\b(maschio|maschi|male|males|stallion|stud|tom|castrato|neutered male)\b/.test(blob);
  const female = /\b(femmina|femmine|female|females|bitch|queen|dam|pregnan|gravid)\b/.test(blob);
  return { male, female };
}

function speciesMatch(entry, species) {
  if (species === "all") return true;
  const spec = entry?.species ?? { dog: false, cat: false };
  const unknown = !spec.dog && !spec.cat;
  if (species === "dog") return spec.dog || unknown;
  if (species === "cat") return spec.cat || unknown;
  return true;
}

function ageMatch(entry, ageFilter) {
  if (!ageFilter || ageFilter === "all") return true;
  const age = entry?.ageProfile ?? { young: false, adult: false, senior: false };
  const known = age.young || age.adult || age.senior;
  // Profilo sconosciuto (euristiche regex su testo rumoroso): mai escludere ciò che non si conosce.
  if (!known) return true;

  // Filtro tollerante ma non no-op: accetta la fascia richiesta e la fascia adiacente,
  // esclude solo i profili chiaramente incompatibili (fallback finale false).
  const active = ageFilter === "young" ? age.young : ageFilter === "adult" ? age.adult : ageFilter === "senior" ? age.senior : false;
  if (active) return true;

  // Tolleranza per fascia ADIACENTE: young<->adult e adult<->senior sono contigue,
  // young<->senior no: si esclude solo l'estremo opposto a quello richiesto.
  if (ageFilter === "young" && age.adult) return true;
  if (ageFilter === "adult" && (age.young || age.senior)) return true;
  if (ageFilter === "senior" && age.adult) return true;

  return false;
}

function sexBaseSex(sexFilter) {
  if (sexFilter === "male" || sexFilter === "male_intact" || sexFilter === "male_neutered") return "male";
  if (sexFilter === "female" || sexFilter === "female_intact" || sexFilter === "female_spayed") return "female";
  return "all";
}

function sexMatch(entry, sexFilter) {
  if (sexFilter === "all") return true;
  const base = sexBaseSex(sexFilter);
  if (base === "all") return true;
  const sex = entry?.sexProfile ?? { male: false, female: false };
  const known = sex.male || sex.female;
  if (base === "male") return sex.male || !known;
  if (base === "female") return sex.female || !known;
  return true;
}

function ageFilterLabel(ageFilter) {
  if (ageFilter === "young") return "giovane";
  if (ageFilter === "adult") return "adulto";
  if (ageFilter === "senior") return "senior";
  return "tutte";
}

function sexFilterLabel(sexFilter) {
  if (sexFilter === "male_intact") return "maschio intero";
  if (sexFilter === "male_neutered") return "maschio castrato";
  if (sexFilter === "female_intact") return "femmina intera";
  if (sexFilter === "female_spayed") return "femmina sterilizzata";
  if (sexFilter === "male") return "maschio";
  if (sexFilter === "female") return "femmina";
  return "tutti";
}

function matchesControlledDiagnosticName(entry, token) {
  if (!CONTROLLED_DIAGNOSTIC_COMPOUND_TOKENS.has(token)) return false;
  return containsNormalizedTerm(entry?.nameSearch ?? "", prettyToken(token));
}

function hasSymptom(entry, symptomNorm, opts = {}) {
  const q = (symptomNorm ?? "").trim();
  if (!q) return false;
  const strict = opts.strict !== false;
  const allowNameMatch = opts.allowNameMatch === true || (!strict && opts.allowNameMatch !== false);
  const qNorm = normalizeSymptomText(q);
  const qText = q.includes("_") ? prettyToken(q) : q;
  const symptomsSearch = entry.symptomsSearch ?? entry.signsSearch ?? "";
  const symptomTokenSet = entry.symptomTokenSet ?? new Set();
  const symptomCandidates = new Set();
  const addCandidate = (value) => {
    const normalized = normalizeSymptomText(value ?? "");
    if (!normalized || normalized.length < 3) return;
    if (normalized.length > 80) return;
    symptomCandidates.add(normalized);
    const canonical = canonicalizeSymptomToken(normalized);
    if (canonical) symptomCandidates.add(canonical);
  };

  addCandidate(q);
  if (q !== qText) addCandidate(qText);
  addCandidate(qNorm);
  addCandidate(qText);

  for (const candidate of symptomCandidates) {
    if (CONTROLLED_DIAGNOSTIC_COMPOUND_TOKENS.has(candidate)) {
      if (allowNameMatch && matchesControlledDiagnosticName(entry, candidate)) return true;
      continue;
    }
    if (symptomTokenSet.has(candidate)) return true;
    const spaced = candidate.replaceAll("_", " ");
    if (containsNormalizedTerm(symptomsSearch, spaced)) return true;
    if (allowNameMatch && containsNormalizedTerm(entry.nameSearch, spaced)) return true;

    // Un token composto controllato rappresenta un singolo concetto: richiede
    // il token o la frase contigua. Lo split in parole sparse produrrebbe falsi
    // positivi (es. danno + renale + acuto citati in punti diversi). Le query
    // multi-sintomo esplicite sono gia separate a monte e restano in AND.
  }

  if (!strict && qNorm.length >= FUZZY_TOKEN_MIN_LEN && !qNorm.includes(" ") && state.symptomDf) {
    const sugg = resolveUnambiguousFuzzySymptomToken(qNorm);
    if (sugg && sugg !== qNorm) {
      if (symptomTokenSet.has(sugg) || containsNormalizedTerm(symptomsSearch, sugg)) return true;
      if (allowNameMatch && containsNormalizedTerm(entry.nameSearch, sugg)) return true;
    }
  }
  return false;
}

function hasSymptomForQuestion(entry, symptomNorm) {
  // Domande interattive: match conservativo per ridurre falsi positivi da testo narrativo/titolo.
  return hasSymptom(entry, symptomNorm, { strict: true, allowNameMatch: false });
}

function hasSymptomPhraseForQuestion(entry, phraseNorm) {
  const norm = normalizeSymptomText(phraseNorm);
  if (!norm) return false;
  const phraseNorms = entry?.symptomPhraseNorms;
  if (Array.isArray(phraseNorms) && phraseNorms.includes(norm)) return true;
  const symptomsSearch = entry?.symptomsSearch ?? "";
  return !!symptomsSearch && containsNormalizedTerm(symptomsSearch, norm);
}

function hasInteractiveQuestion(entry, question) {
  if (!entry || !question) return false;
  if (question.kind === "phrase") return hasSymptomPhraseForQuestion(entry, question.norm);
  return hasSymptomForQuestion(entry, question.norm);
}

function matchesInitialSymptom(entry, symptomNorm, queryTokens) {
  if (isTriageBlockedTitle(entry.name)) return false;
  const q = (symptomNorm ?? "").toString().trim();
  const tokens = Array.isArray(queryTokens) ? queryTokens : [];
  if (!q && !tokens.length) return false;
  if (!tokens.length) return false;

  // I sintomi esplicitamente inseriti sono congiuntivi: ogni token clinico
  // presente deve essere supportato dalla scheda. Nessun fallback al testo
  // bibliografico o a sottostringhe.
  return tokens.every((token) => {
    if (CONTROLLED_DIAGNOSTIC_COMPOUND_TOKENS.has(token)) {
      return matchesControlledDiagnosticName(entry, token);
    }
    return hasSymptom(entry, token, {
      strict: false,
      allowNameMatch: SYMPTOM_CANONICAL_COMPOUND_TOKENS.has(token),
    });
  });
}

function filterInitialTriageCandidates(entries, queryTokens) {
  const tokens = Array.isArray(queryTokens) ? queryTokens.filter(Boolean) : [];
  if (!tokens.length) return [...(entries ?? [])];
  return (entries ?? []).filter((entry) => matchesInitialSymptom(entry, tokens.join(" "), tokens));
}

function entropyFromWeights(weights) {
  const vals = (weights ?? []).map((x) => Number(x) || 0).filter((x) => x > 0);
  const sum = vals.reduce((a, b) => a + b, 0);
  if (!sum) return 0;
  let h = 0;
  for (const w of vals) {
    const p = w / sum;
    h -= p * Math.log2(p);
  }
  return h;
}

function pickNextQuestion(candidateEntries, askedSet, probabilityByIdx = null) {
  const n = candidateEntries.length;
  if (n < 2) return null;

  // Evita domande con rami troppo piccoli, ma conserva anche sintomi rarissimi ma potenzialmente molto discriminativi.
  // A pochi candidati (n<=6) basta 1 per lato, altrimenti la domanda non potrebbe MAI essere proposta (zona morta a n=3).
  const minSide = n <= 6 ? 1 : Math.max(2, Math.round(n * 0.02));
  const minBranchMass = 0.02;

  const baseProb = new Map();
  const uniform = 100 / n;
  let effectiveProbByIdx = probabilityByIdx;
  if ((!effectiveProbByIdx || !effectiveProbByIdx.size) && state.interactive?.active) {
    try {
      effectiveProbByIdx = scoreInteractiveEntries(candidateEntries).probabilityByIdx;
    } catch {
      effectiveProbByIdx = probabilityByIdx;
    }
  }
  for (const entry of candidateEntries) {
    const fallback = uniform;
    const p = effectiveProbByIdx?.get(entry.idx);
    baseProb.set(entry.idx, Number.isFinite(p) ? Math.max(0, p) : fallback);
  }
  const priorEntropy = entropyFromWeights([...baseProb.values()]);

  const counts = new Map();
  for (const entry of candidateEntries) {
    const localTokenSet = new Set([
      ...(entry.pathologyProfile?.cardinalSymptoms ?? []),
      ...(entry.pathologyProfile?.secondarySymptoms ?? []).slice(0, 12),
      ...(entry.pathologyProfile?.differentialSymptoms ?? []).slice(0, 8),
      ...(entry.symptomTokenSet ?? new Set(entry.symptomTokens ?? [])),
    ]);
    for (const token of localTokenSet) {
      const norm = (token ?? "").toString().trim();
      const key = `token:${norm}`;
      if (!norm || askedSet.has(norm) || askedSet.has(key)) continue;
      if (!isActionableQuestionToken(norm)) continue;
      const curr = counts.get(key) ?? {
        key,
        kind: "token",
        norm,
        label: prettyToken(norm),
        count: 0,
        idxs: new Set(),
      };
      curr.count += 1;
      curr.idxs.add(entry.idx);
      counts.set(key, curr);
    }

    const localPhraseSet = new Set((entry.symptomPhraseNorms ?? []).slice(0, 18));
    for (const phraseNorm of localPhraseSet) {
      const norm = normalizeSymptomText(phraseNorm);
      const compactToken = compactQuestionTokenFromPhrase(norm);
      const useAsToken = compactToken && isActionableQuestionToken(compactToken);
      if (!useAsToken) continue;
      const key = useAsToken ? `token:${compactToken}` : `phrase:${norm}`;
      if (!norm) continue;
      if (useAsToken && (askedSet.has(compactToken) || askedSet.has(key))) continue;
      const label = cleanQuestionPhraseLabel(entry.symptomPhraseLabels?.get(norm) ?? norm);
      if (!label) continue;
      const curr = counts.get(key) ?? {
        key,
        kind: useAsToken ? "token" : "phrase",
        norm: useAsToken ? compactToken : norm,
        label,
        count: 0,
        idxs: new Set(),
      };
      curr.count += 1;
      curr.idxs.add(entry.idx);
      counts.set(key, curr);
    }
  }

  const N = state.symptomN || state.normalized.length || 1;
  const dfMap = state.symptomDf ?? new Map();
  const phraseDfMap = state.symptomPhraseDf ?? new Map();
  const candidates = [];
  for (const item of counts.values()) {
    // item.count e un limite superiore lasco (membership in profilo/tokenSet): il conteggio REALE del
    // ramo "si" usa la partizione stretta hasInteractiveQuestion. Pre-filtro sicuro: strict <= item.count.
    if (item.count < minSide) continue;

    const yesWeights = [];
    const noWeights = [];
    const question = { kind: item.kind, norm: item.norm };
    for (const entry of candidateEntries) {
      const p = baseProb.get(entry.idx) ?? uniform;
      if (hasInteractiveQuestion(entry, question)) yesWeights.push(p);
      else noWeights.push(p);
    }
    const yesCount = yesWeights.length;
    const noCount = noWeights.length;
    if (yesCount < minSide || yesCount >= n) continue;
    if (noCount < minSide) continue;

    const totalMass = yesWeights.reduce((a, b) => a + b, 0) + noWeights.reduce((a, b) => a + b, 0);
    if (!totalMass) continue;
    const pYes = yesWeights.reduce((a, b) => a + b, 0) / totalMass;
    const pNo = 1 - pYes;
    if (pYes < minBranchMass || pNo < minBranchMass) continue;

    const expectedEntropy = pYes * entropyFromWeights(yesWeights) + pNo * entropyFromWeights(noWeights);
    const infoGain = Math.max(0, priorEntropy - expectedEntropy);
    const df = item.kind === "phrase" ? phraseDfMap.get(item.norm) ?? item.count : dfMap.get(item.norm) ?? item.count;
    const idf = Math.log((N + 1) / (df + 1));
    const phraseFactor = item.kind === "phrase" ? 0.78 : 1.06;
    const tokenBoost = item.kind === "token" ? 1.0 + 0.12 * Math.max(0, idf) : 1.0;
    const score = infoGain * (1 + 0.24 * idf) * phraseFactor * tokenBoost;
    candidates.push({
      ...item,
      ratio: yesCount / n,
      score,
      infoGain,
      yesCount,
      noCount,
      yesProb: pYes,
      noProb: pNo,
    });
  }

  if (!candidates.length) return null;
  candidates.sort(
    (a, b) =>
      (b.score ?? 0) - (a.score ?? 0) ||
      (b.infoGain ?? 0) - (a.infoGain ?? 0) ||
      b.count - a.count ||
      a.label.length - b.label.length
  );
  return candidates[0];
}

function buildExamSuggestions(candidateEntries, limit = 8) {
  const map = new Map();
  for (const entry of candidateEntries) {
    const local = new Set();
    for (const norm of new Set(entry.examPhraseNorms ?? [])) {
      const label = entry.examPhraseLabels?.get(norm) ?? norm;
      for (const descriptor of findExamDescriptorsForPhrase(norm, label)) {
        const key = examSuggestionIdFromDescriptor(descriptor, norm);
        if (!key || local.has(key)) continue;
        local.add(key);
        const prev = map.get(key) ?? {
          norm: key,
          label: descriptor.label || label || norm,
          count: 0,
          descriptor,
        };
        prev.count += 1;
        map.set(key, prev);
      }
    }
  }
  const items = [...map.values()]
    .filter((x) => x.count >= 2)
    .sort((a, b) => b.count - a.count || a.label.localeCompare(b.label))
    .slice(0, limit);
  return items;
}

function buildDiscriminativeExamSuggestions(topResults, limit = 6) {
  const top = (topResults ?? []).slice(0, TRIAGE_TOP_CANDIDATES_LIMIT);
  if (!top.length) return [];

  const totalProb = top.reduce((acc, item) => acc + (Number(item.probability) || 0), 0) || 1;
  const map = new Map();
  for (const item of top) {
    const entry = item.entry;
    const prob = Number(item.probability) || 0;
    const local = new Set();
    const rawItems =
      entry?.pathologyProfile?.discriminatingExams?.map((x) => ({
        norm: x?.norm ?? "",
        label: x?.label ?? entry?.examPhraseLabels?.get(x?.norm ?? "") ?? x?.norm ?? "",
      })) ??
      (entry?.examPhraseNorms ?? []).map((norm) => ({
        norm,
        label: entry?.examPhraseLabels?.get(norm) ?? norm,
      }));

    for (const rawItem of rawItems) {
      for (const descriptor of findExamDescriptorsForPhrase(rawItem.norm, rawItem.label)) {
        const key = examSuggestionIdFromDescriptor(descriptor, rawItem.norm);
        if (!key || local.has(key)) continue;
        local.add(key);
        const prev = map.get(key) ?? {
          norm: key,
          label: descriptor.label || rawItem.label || rawItem.norm,
          descriptor,
          count: 0,
          probMass: 0,
        };
        prev.count += 1;
        prev.probMass += prob;
        map.set(key, prev);
      }
    }
  }

  const out = [];
  const topBranchRows = (rows, maxItems = 3) =>
    rows.slice(0, maxItems).map((row) => ({
      name: displayEntryName(row.entry?.name),
      probability: Number(row.probability) || 0,
    }));

  for (const item of map.values()) {
    if (item.count <= 0 || item.count >= top.length) continue;
    const pYes = item.probMass / totalProb;
    const split = pYes * (1 - pYes);
    if (split < 0.08) continue;
    const yesRows = top.filter((row) => hasExamPhrase(row.entry, item.norm));
    const noRows = top.filter((row) => !hasExamPhrase(row.entry, item.norm));
    if (!yesRows.length || !noRows.length) continue;

    yesRows.sort((a, b) => {
      const byScore = (b.probability ?? 0) - (a.probability ?? 0);
      if (byScore) return byScore;
      return (displayEntryName(a.entry?.name) || "N/D").localeCompare(displayEntryName(b.entry?.name) || "N/D");
    });
    noRows.sort((a, b) => {
      const byScore = (b.probability ?? 0) - (a.probability ?? 0);
      if (byScore) return byScore;
      return (displayEntryName(a.entry?.name) || "N/D").localeCompare(displayEntryName(b.entry?.name) || "N/D");
    });

    const yesMass = yesRows.reduce((acc, row) => acc + (Number(row.probability) || 0), 0);
    const noMass = noRows.reduce((acc, row) => acc + (Number(row.probability) || 0), 0);
    const massTotal = yesMass + noMass || 1;
    const focusFindings = summarizeExamEvidence(yesRows, item.descriptor, 3);
    const noFindings = summarizeExamEvidence(noRows, item.descriptor, 2);
    const detailCount = focusFindings.length + noFindings.length;
    if (!detailCount && !(item.descriptor?.fallbackFindings ?? []).length) continue;

    out.push({
      ...item,
      split,
      detailCount,
      yesCount: yesRows.length,
      noCount: noRows.length,
      yesTop: displayEntryName(yesRows[0]?.entry?.name),
      noTop: displayEntryName(noRows[0]?.entry?.name),
      yesTopProb: yesRows[0]?.probability ?? 0,
      noTopProb: noRows[0]?.probability ?? 0,
      yesTopRows: topBranchRows(yesRows),
      noTopRows: topBranchRows(noRows),
      yesMass: yesMass,
      noMass: noMass,
      yesMassPct: (yesMass / massTotal) * 100,
      noMassPct: (noMass / massTotal) * 100,
      focusFindings: focusFindings.length ? focusFindings : [...(item.descriptor?.fallbackFindings ?? [])].slice(0, 3),
      yesFindings: focusFindings.length ? focusFindings : [...(item.descriptor?.fallbackFindings ?? [])].slice(0, 2),
      noFindings: noFindings.length ? noFindings : [item.descriptor?.negativeFallback || "assenza dei reperti del ramo positivo"],
    });
  }
  out.sort(
    (a, b) =>
      b.split - a.split ||
      b.detailCount - a.detailCount ||
      b.count - a.count ||
      a.label.localeCompare(b.label)
  );
  return out.slice(0, limit);
}

function kindLabel(kind) {
  const k = (kind ?? "").toString().toLowerCase();
  if (k === "disease") return "malattia";
  if (k === "procedure") return "procedura";
  if (k === "lab_test") return "test lab";
  if (k === "farmaco") return "farmaco";
  return kind ?? "";
}

function detectFormat(db) {
  if (db && typeof db === "object") {
    if (Array.isArray(db.voci)) return "it";
    if (db.voci && typeof db.voci === "object") return "it";
    if (Array.isArray(db.entries)) return "en";
  }
  return "unknown";
}

function isExternalSourceSectionKey(key) {
  return (key ?? "")
    .toString()
    .trim()
    .toUpperCase()
    .replace(/[\s-]+/g, "_") === "FONTI_ESTERNE";
}

function stripExternalSourcesFromFullText(value) {
  const lines = stripInvisibleFormattingChars(value).split(/\r?\n/);
  const kept = [];
  let skipping = false;
  for (const line of lines) {
    const markerMatch = /\[FONTI[\s_-]+ESTERNE\]/i.exec(line);
    if (markerMatch?.index != null) {
      const before = line.slice(0, markerMatch.index).trimEnd();
      if (before) kept.push(before);
      skipping = true;
      continue;
    }
    const sectionHeader = line.match(/^\s*\[([A-Z0-9_ -]+)\]\s*$/i);
    if (skipping && sectionHeader && !isExternalSourceSectionKey(sectionHeader[1])) {
      skipping = false;
    }
    if (!skipping) kept.push(line);
  }
  return kept.join("\n").trim();
}

function normalizeEntries(db) {
  const format = detectFormat(db);
  const rawEntries =
    format === "it"
      ? Array.isArray(db.voci)
        ? db.voci
        : Object.entries(db.voci ?? {})
            .map(([slug, entry]) =>
              entry && typeof entry === "object" ? { ...entry, __slug: slug } : null
            )
            .filter(Boolean)
      : format === "en"
        ? db.entries
        : [];

  const skippedInvalid = rawEntries.filter((e) => !e || typeof e !== "object").length;
  if (skippedInvalid > 0) {
    console.warn(`normalizeEntries: ignorate ${skippedInvalid} voci non valide (non-oggetto)`);
  }
  const normalizedBase = rawEntries
    .filter((e) => e && typeof e === "object")
    .map((e, idx) => {
    const name = stripInvisibleFormattingChars(e.nome ?? e.nome_italiano ?? e.name ?? "");
    const nameOriginal = stripInvisibleFormattingChars(e.nome_originale ?? e.name ?? "");
    const page = firstNonBlankValue([e.numero_pagina, e.page_number, e.pageNumber, e.page]);
    const kind = e.tipo_contenuto ?? e.content_type ?? "";
    const rawSections = e.sezioni ?? e.sections ?? {};
    const sections = Object.fromEntries(
      Object.entries(rawSections).map(([k, v]) => [k, typeof v === "string" ? stripInvisibleFormattingChars(v) : v])
    );
    const fullText = stripInvisibleFormattingChars(e.testo_completo ?? e.full_text ?? e.fullText ?? "");
    const clinicalSections = Object.fromEntries(
      Object.entries(sections).filter(([key]) => !isExternalSourceSectionKey(key))
    );
    const clinicalFullText = stripExternalSourcesFromFullText(fullText);
    const updatesText = getUpdatesText(clinicalSections, clinicalFullText);
    const hasUpdates = !!updatesText;
    const signsText = getFirstSectionValue(sections, SIGNS_SECTION_KEYS);
    const historyText = getFirstSectionValue(sections, HISTORY_SECTION_KEYS);
    const physicalText = getFirstSectionValue(sections, PHYSICAL_SECTION_KEYS);
    const differentialText = getFirstSectionValue(sections, DIFFERENTIAL_SECTION_KEYS);
    const symptomsText = [signsText, historyText, physicalText].filter(Boolean).join("\n");
    let symptomsSearch = normalizeSymptomText(symptomsText);
    let { tokens: symptomTokens, tokenSet: symptomTokenSet } = buildSymptomTokenSet(symptomsSearch);
    const differentialSearch = normalizeSymptomText(differentialText);
    const { tokens: differentialTokens, tokenSet: differentialTokenSet } = buildSymptomTokenSet(differentialSearch);
    if (symptomTokens.length <= 2) {
      const continuationHints = collectContinuationSymptomHints(name, clinicalFullText);
      if (continuationHints.length) {
        const nextSet = new Set([...symptomTokenSet, ...continuationHints]);
        symptomTokenSet = nextSet;
        symptomTokens = [...nextSet];
        if (symptomsSearch) {
          symptomsSearch = normalizeSymptomText(`${symptomsText}\n${continuationHints.join(" ")}`);
        } else {
          symptomsSearch = normalizeSymptomText(clinicalFullText);
        }
      }
    }
    const examText = EXAM_SECTION_KEYS.map((k) => (sections?.[k] ?? "").toString()).filter(Boolean).join("\n");
    const symptomPhrasesRaw = dedupePhrases(splitClinicalPhrases(symptomsText), 44);
    const examPhrasesRaw = dedupePhrases(splitClinicalPhrases(examText), 34);
    const symptomPhraseNorms = symptomPhrasesRaw.map((x) => normalizeForSearch(x)).filter(Boolean);
    const examPhraseNorms = examPhrasesRaw.map((x) => normalizeForSearch(x)).filter(Boolean);
    const symptomPhraseLabels = new Map(symptomPhrasesRaw.map((x) => [normalizeForSearch(x), x]));
    const examPhraseLabels = new Map(examPhrasesRaw.map((x) => [normalizeForSearch(x), x]));
    const species = detectSpecies(name, clinicalSections, clinicalFullText);
    const ageProfile = detectAgeProfile(name, clinicalSections, clinicalFullText);
    const sexProfile = detectSexProfile(name, clinicalSections, clinicalFullText);

    const sectionKeys = Object.keys(sections ?? {});
    const defaultSection = hasUpdates
      ? "AGGIORNAMENTI"
      : sectionKeys.includes("AGGIORNAMENTI_UE")
        ? "AGGIORNAMENTI_UE"
        : sectionKeys.includes("PANORAMICA")
          ? "PANORAMICA"
          : sectionKeys.includes("OVERVIEW")
            ? "OVERVIEW"
            : sectionKeys[0] ?? null;
    const snippetSource = defaultSection === "AGGIORNAMENTI" ? updatesText : defaultSection ? sections[defaultSection] : fullText;

    return {
      idx,
      raw: e,
      name,
      nameOriginal,
      page,
      kind,
      sections,
      fullText,
      clinicalFullText,
      nameDisplay: displayEntryName(name),
      signsText,
      historyText,
      physicalText,
      differentialText,
      symptomsText,
      examText,
      updatesText,
      hasUpdates,
      species,
      ageProfile,
      sexProfile,
      symptomsSearch,
      symptomTokens,
      symptomTokenSet,
      differentialSearch,
      differentialTokens,
      differentialTokenSet,
      symptomPhrases: symptomPhrasesRaw,
      symptomPhraseNorms,
      symptomPhraseLabels,
      examPhrases: examPhrasesRaw,
      examPhraseNorms,
      examPhraseLabels,
      examSearch: normalizeForSearch(examText),
      nameSearch: normalizeForSearch(name + " " + (nameOriginal || "")),
      signsSearch: normalizeForSearch(signsText),
      fullSearch: normalizeForSearch(clinicalFullText),
      updatesSearch: normalizeForSearch(updatesText),
      sectionsSearch: Object.fromEntries(
        Object.entries(sections ?? {}).map(([k, v]) => [k, normalizeForSearch(v)])
      ),
      sectionsConcatSearch: normalizeForSearch(Object.values(clinicalSections).join("\n")),
      fallbackSnippet: clampSnippet(snippetSource ?? ""),
    };
  })
    .filter((entry) => !isSearchBlockedEntry(entry));

  // pathologyProfile e' costoso (df + build su tutte le voci) e serve solo a triage/dettaglio:
  // calcolo LAZY alla prima selezione o avvio triage (ensurePathologyProfiles).
  return { format, rawEntries, normalized: normalizedBase };
}

let __pathologyProfilesBuilt = false;
function ensurePathologyProfiles() {
  if (__pathologyProfilesBuilt) return;
  const normalized = state.normalized;
  if (!Array.isArray(normalized) || !normalized.length) return;
  if (normalized[0] && normalized[0].pathologyProfile) {
    __pathologyProfilesBuilt = true;
    return;
  }
  const symptomDf = computeSymptomDocumentFrequency(normalized);
  const examDf = computeExamPhraseDocumentFrequency(normalized);
  const n = normalized.length;
  for (const entry of normalized) {
    entry.pathologyProfile = buildPathologyProfile(entry, symptomDf, examDf, n);
  }
  __pathologyProfilesBuilt = true;
}

function buildSectionList(db, normalized) {
  const format = detectFormat(db);
  if (format === "it" && db.sezioni_disponibili?.italiano) {
    // In file italiano: sezioni_disponibili.italiano e gia l'elenco delle sezioni
    return [...db.sezioni_disponibili.italiano];
  }

  // fallback: unione chiavi sezioni da entry
  const set = new Set();
  for (const e of normalized) {
    for (const k of Object.keys(e.sections ?? {})) set.add(k);
  }
  return [...set].sort((a, b) => a.localeCompare(b));
}

function setMeta(db, normalized, format) {
  const total = normalized.length;
  const updates = normalized.filter((x) => x.hasUpdates).length;
  const meta = db?.metadata ?? {};
  const version = meta.versione ?? meta.version ?? "-";
  const date = meta.data_traduzione ?? meta.extraction_date ?? meta.data_estrazione ?? "-";
  const source = meta.fonte ?? meta.source ?? "-";
  const formatLabel = format === "it" ? "italiano" : format === "en" ? "inglese" : format;
  $("metaLeft").textContent = `Caricato: ${total} voci | Aggiornamenti: ${updates} | Formato: ${formatLabel} | Versione: ${version} | Data: ${date} | Fonte: ${source}`;
}

function setResultsSummary(text) {
  const el = $("resultsSummary");
  if (el) el.textContent = text;
}

function ensureResultsDelegation(list) {
  // Un solo listener delegato sul contenitore invece di N listener per riga.
  if (list.__delegated) return;
  list.__delegated = true;
  const activateRow = (row, options = {}) => {
    if (!row || row.dataset.idx == null) return;
    const idx = Number(row.dataset.idx);
    if (Number.isFinite(idx)) selectEntry(idx, options);
  };
  list.addEventListener("click", (e) => {
    const row = e.target.closest(".result");
    activateRow(row, { focusResult: true, revealDetail: true });
  });
  list.addEventListener("keydown", (e) => {
    if (e.key !== "Enter" && e.key !== " ") return;
    const row = e.target.closest(".result[data-idx]");
    if (!row) return;
    e.preventDefault();
    activateRow(row, { focusResult: true, revealDetail: true });
  });
}

function renderResults(results) {
  $("resultsCount").textContent = `${results.length}`;
  const list = $("resultsList");
  ensureResultsDelegation(list);

  if (!results.length) {
    list.innerHTML = `<div class="result result--empty" role="status"><div class="result__title">Nessun risultato</div><div class="result__meta">Prova a cambiare query o modalità</div></div>`;
    $("queryInput")?.removeAttribute("aria-activedescendant");
    $("queryInput")?.setAttribute("aria-expanded", "false");
    return;
  }

  const parts = [];
  results.forEach((r, index) => {
    const entry = r.entry;
    const displayName = displayEntryName(entry.name);
    const snippet = localizeSearchText(r.snippet || entry.fallbackSnippet, r.snippetSection);
    const activeCls = state.activeIndex === entry.idx ? " result--active" : "";
    const stagger = Math.min(index, 18) * 26;

    const metaBits = [];
    if (entry.page !== "") metaBits.push(`<span class="badge">Pagina: ${escapeHtml(entry.page)}</span>`);
    if (entry.kind) metaBits.push(`<span class="badge">${escapeHtml(kindLabel(entry.kind))}</span>`);
    metaBits.push(`<span class="badge">Sezioni: ${Object.keys(entry.sections ?? {}).length}</span>`);
    if (r.hitLabel) metaBits.push(`<span class="badge">${escapeHtml(r.hitLabel)}</span>`);
    if (Number.isFinite(r.probability)) {
      metaBits.push(`<span class="badge badge--confidence">Score relativo triage: ${(r.probability ?? 0).toFixed(1)}%</span>`);
    } else if (Number.isFinite(r.confidence)) {
      metaBits.push(`<span class="badge badge--confidence">Score triage: ${Math.round(r.confidence)}/100</span>`);
    }

    parts.push(
      `<div class="result result--enter${activeCls}" id="result-option-${entry.idx}" role="option" tabindex="0" aria-selected="${state.activeIndex === entry.idx}" data-idx="${entry.idx}" style="--stagger:${stagger}ms">` +
        `<div class="result__title">${highlight(displayName || "N/D", state.query)}</div>` +
        `<div class="result__meta">${metaBits.join(" ")}</div>` +
        `<div class="result__snippet">${highlight(snippet || "", state.query)}</div>` +
      `</div>`
    );
  });
  list.innerHTML = parts.join("");
  const queryInput = $("queryInput");
  if (queryInput) {
    queryInput.setAttribute("aria-expanded", "true");
    if (state.activeIndex != null && results.some((r) => r.entry.idx === state.activeIndex)) {
      queryInput.setAttribute("aria-activedescendant", `result-option-${state.activeIndex}`);
    } else {
      queryInput.removeAttribute("aria-activedescendant");
    }
  }
}

function renderDetail(entry, queryLower) {
  const displayName = displayEntryName(entry?.name);
  $("detailTitle").textContent = displayName || "N/D";
  const subtitleParts = [];
  if (entry?.page !== "") subtitleParts.push(`Pagina: ${entry.page}`);
  if (entry?.kind) subtitleParts.push(`Tipo: ${kindLabel(entry.kind)}`);
  subtitleParts.push(`Sezioni: ${Object.keys(entry?.sections ?? {}).length}`);
  if (state.interactive.active && entry && state.interactive.confidenceByIdx?.has(entry.idx)) {
    subtitleParts.push(`Score triage: ${state.interactive.confidenceByIdx.get(entry.idx)}/100`);
  }
  if (state.interactive.active && entry && state.interactive.probabilityByIdx?.has(entry.idx)) {
    subtitleParts.push(`Score relativo: ${state.interactive.probabilityByIdx.get(entry.idx).toFixed(1)}%`);
  }
  if (entry?.nameOriginal && entry.nameOriginal !== entry.name && entry.nameOriginal.length <= 120)
    subtitleParts.push(`Orig: ${displayEntryName(entry.nameOriginal)}`);
  $("detailSubtitle").textContent = subtitleParts.join(" | ");

  const body = $("detailBody");
  body.innerHTML = "";

  let sectionEntries = Object.entries(entry.sections ?? {});
  if (!sectionEntries.length) {
    body.innerHTML = `<div class="empty"><div class="empty__title">Nessuna sezione</div><div class="empty__text">Questa voce non contiene sezioni strutturate.</div></div>`;
    return;
  }

  // Ordina le sezioni con priorita all'ordine ufficiale se disponibile
  const order = state.db?.sezioni_disponibili?.italiano ?? state.db?.available_sections ?? null;
  if (Array.isArray(order) && order.length) {
    const idxByName = new Map(order.map((n, i) => [n, i]));
    sectionEntries = sectionEntries.sort(([a], [b]) => {
      const ia = idxByName.has(a) ? idxByName.get(a) : 1e9;
      const ib = idxByName.has(b) ? idxByName.get(b) : 1e9;
      if (ia !== ib) return ia - ib;
      return a.localeCompare(b);
    });
  } else {
    sectionEntries = sectionEntries.sort(([a], [b]) => a.localeCompare(b));
  }

  const query = state.query;
  const sectionNameNormalized = (name) => (name ?? "").toString().toUpperCase().replace(/\s+/g, "_");
  const hasTranslatedFullText = sectionEntries.some(([sectionName]) =>
    ["FULL_TEXT", "TESTO_COMPLETO"].includes(sectionNameNormalized(sectionName))
  );
  if (hasTranslatedFullText) {
    sectionEntries = sectionEntries.filter(
      ([sectionName]) => !["FULL_TEXT", "TESTO_COMPLETO"].includes(sectionNameNormalized(sectionName))
    );
  }

  let renderedSectionCount = 0;
  for (const [name, content] of sectionEntries) {
    let sectionHtml = formatSectionHtml((content ?? "").toString(), query, name);
    if (sectionNameNormalized(name) === "FONTI_ESTERNE") {
      sectionHtml = formatExternalSourcesHtml(entry, query) || sectionHtml;
    }
    if (!sectionHtml) continue;
    // Cross-link: trasforma nomi di voci in link navigabili
    sectionHtml = linkifyCrossReferences(sectionHtml, name);

    const wrapper = document.createElement("div");
    wrapper.className = "section";
    const header = document.createElement("button");
    header.className = "section__header";
    header.type = "button";
    header.setAttribute("aria-expanded", "false");
    const displayName = sectionLabel(name);
    header.innerHTML = `<span>${escapeHtml(displayName)}</span><span class="section__caret">></span>`;

    const sectionBody = document.createElement("div");
    sectionBody.className = "section__body";
    sectionBody.hidden = true;
    sectionBody.innerHTML = sectionHtml;

    const reportBar = document.createElement("div");
    reportBar.className = "section__reportBar";
    const reportLabel = document.createElement("span");
    reportLabel.className = "section__reportLabel";
    reportLabel.textContent = "Segnala errore";
    reportBar.appendChild(reportLabel);
    const reportTypes = [
      { value: "errore_medico", label: "Medico" },
      { value: "errore_informazione", label: "Informazione" },
      { value: "bug", label: "Bug" },
      { value: "altro", label: "Altro" },
    ];
    for (const rt of reportTypes) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "btn btn--ghost section__reportBtn";
      btn.textContent = rt.label;
      btn.addEventListener("click", (ev) => {
        ev.preventDefault();
        ev.stopPropagation();
        prefillSectionIssueFeedback(entry, name, content, rt.value);
      });
      reportBar.appendChild(btn);
    }
    sectionBody.appendChild(reportBar);

    const sectionLower = toLowerSafe(content);
    const sectionHasInlineUpdates = (content ?? "").toString().includes(INLINE_UPDATES_MARKER);
    const shouldExpand =
      (state.mode === "updates" && (name === "AGGIORNAMENTI_UE" || sectionHasInlineUpdates)) ||
      (!!queryLower && sectionLower.includes(queryLower)) ||
      (state.mode === "section" && name === state.section);
    if (shouldExpand) {
      header.setAttribute("aria-expanded", "true");
      header.querySelector(".section__caret").textContent = "v";
      sectionBody.hidden = false;
    }

    header.addEventListener("click", () => {
      const expanded = header.getAttribute("aria-expanded") === "true";
      header.setAttribute("aria-expanded", expanded ? "false" : "true");
      header.querySelector(".section__caret").textContent = expanded ? ">" : "v";
      sectionBody.hidden = expanded;
    });

    wrapper.appendChild(header);
    wrapper.appendChild(sectionBody);
    body.appendChild(wrapper);
    renderedSectionCount += 1;
  }

  if (!renderedSectionCount) {
    body.innerHTML = `<div class="empty"><div class="empty__title">Nessuna sezione utile</div><div class="empty__text">Questa voce contiene solo sezioni vuote o placeholder.</div></div>`;
  }

  // Cross-link click handler
  body.addEventListener("click", (e) => {
    const link = e.target.closest(".crosslink");
    if (!link) return;
    e.preventDefault();
    const idx = parseInt(link.dataset.idx, 10);
    if (!isNaN(idx)) selectEntry(idx);
  });
}

function getInteractiveEntries() {
  const byIdx = state.entryByIdx;
  const out = [];
  for (const idx of state.interactive.candidateIdxs ?? []) {
    const entry = byIdx.get(idx);
    if (entry) out.push(entry);
  }
  return out;
}

function setTriageDashVisible(visible) {
  const dash = $("triageDash");
  if (!dash) return;
  dash.hidden = !visible;
  dash.style.display = visible ? "grid" : "none";
}

function renderTriageChips(presentLabels, absentLabels) {
  const presentWrap = $("triagePresentChips");
  const absentWrap = $("triageAbsentChips");
  if (presentWrap) presentWrap.innerHTML = "";
  if (absentWrap) absentWrap.innerHTML = "";

  const makeChip = (label, kind) => {
    const span = document.createElement("span");
    span.className = `chip${kind ? ` chip--${kind}` : ""}`;
    span.textContent = label;
    return span;
  };

  const present = Array.isArray(presentLabels) ? presentLabels.filter(Boolean) : [];
  const absent = Array.isArray(absentLabels) ? absentLabels.filter(Boolean) : [];

  if (presentWrap) {
    if (!present.length) presentWrap.appendChild(makeChip("nessuno", ""));
    for (const s of present) presentWrap.appendChild(makeChip(s, "present"));
  }

  if (absentWrap) {
    if (!absent.length) absentWrap.appendChild(makeChip("nessuno", ""));
    for (const s of absent) absentWrap.appendChild(makeChip(s, "absent"));
  }
}

function renderTriageTopCandidates(results) {
  const wrap = $("triageTopCandidates");
  const list = $("triageTopCandidatesList");
  if (!wrap || !list) return;

  // UI pulita: la lista candidati autorevole e' "Diagnosi differenziali" (pannello
  // Risultati spostato in #triageResultsGrid). Evitiamo la doppia lista nascondendo il top-3.
  list.innerHTML = "";
  wrap.hidden = true;
  return;
}

function renderTriageTopCandidatesLegacy(results) {
  const wrap = $("triageTopCandidates");
  const list = $("triageTopCandidatesList");
  if (!wrap || !list) return;

  list.innerHTML = "";
  if (!Array.isArray(results) || !results.length) {
    wrap.hidden = true;
    return;
  }

  const top = results.slice(0, TRIAGE_TOP_CANDIDATES_LIMIT);
  for (const item of top) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "triage__topBtn";
    const probability = Number(item.probability ?? item.score ?? 0);
    const name = displayEntryName(item.entry?.name);
    btn.innerHTML = `<span class="triage__topBtnName">${escapeHtml(name || "N/D")}</span><span class="triage__topBtnScore">${probability.toFixed(1)}%</span>`;
    btn.addEventListener("click", () => {
      if (item.entry?.idx != null) selectEntry(item.entry.idx);
    });
    list.appendChild(btn);
  }

  wrap.hidden = false;
}

function buildTopCandidatesSummary(results) {
  const top = (results ?? []).slice(0, TRIAGE_TOP_CANDIDATES_LIMIT);
  if (!top.length) return "";
  return top
    .map((item) => `${displayEntryName(item.entry?.name)} ${Number(item.probability ?? 0).toFixed(1)}%`)
    .join(" | ");
}

function pushInteractiveSnapshot() {
  const it = state.interactive;
  if (!it.active) return;
  const snap = {
    candidateIdxs: [...(it.candidateIdxs ?? [])],
    asked: new Set([...(it.asked ?? new Set())]),
    present: [...(it.present ?? [])],
    presentNorms: new Set([...(it.presentNorms ?? new Set())]),
    absent: [...(it.absent ?? [])],
    absentNorms: new Set([...(it.absentNorms ?? new Set())]),
    tokenWeightByNorm: new Map([...(it.tokenWeightByNorm ?? new Map())]),
  };
  if (!Array.isArray(it.history)) it.history = [];
  it.history.push(snap);
  // limitiamo la cronologia per evitare crescita infinita
  if (it.history.length > 40) it.history.shift();
}

function undoInteractiveStep() {
  const it = state.interactive;
  if (!it.active) return;
  const snap = Array.isArray(it.history) ? it.history.pop() : null;
  if (!snap) return;
  it.candidateIdxs = snap.candidateIdxs ?? [];
  it.asked = snap.asked ?? new Set();
  it.present = snap.present ?? [];
  it.presentNorms = snap.presentNorms ?? new Set();
  it.absent = snap.absent ?? [];
  it.absentNorms = snap.absentNorms ?? new Set();
  it.tokenWeightByNorm = snap.tokenWeightByNorm ?? new Map();
  refreshInteractiveFlow();
}

function filterByManualSymptomCandidates(entries, symptomRaw, includeTokens = [], _excludedTokens = []) {
  const norm = normalizeSymptomText(symptomRaw);
  if (!norm) return { candidates: entries, applied: false };

  const tokens = Array.isArray(includeTokens) ? includeTokens : extractQueryTokens(norm);
  if (!tokens.length) return { candidates: entries, applied: false };

  const hasAllTokens = (entry, tokenSet) =>
    tokenSet.every(
      (token) => !!token && hasSymptom(entry, token, { strict: false, allowNameMatch: false })
    );

  const yesMatches = entries.filter((entry) => {
    return hasAllTokens(entry, tokens);
  });
  if (!yesMatches.length || yesMatches.length >= entries.length) return { candidates: entries, applied: false };
  if (yesMatches.length < TRIAGE_MANUAL_SYMPTOM_FILTER_MIN_MATCHES) return { candidates: entries, applied: false, reason: "tooFewMatches", matchCount: yesMatches.length };

  const ratio = yesMatches.length / entries.length;
  if (ratio < TRIAGE_MANUAL_SYMPTOM_FILTER_MIN_RELATIVE) {
    return { candidates: entries, applied: false, reason: "weakCoverage", matchCount: yesMatches.length, ratio };
  }
  if (ratio > TRIAGE_MANUAL_SYMPTOM_FILTER_MAX_RATIO) return { candidates: entries, applied: false, reason: "weakCoverage", matchCount: yesMatches.length, ratio };

  return { candidates: yesMatches, applied: true };
}

function resolveManualSymptomCandidates(entries, manualFilter, answerKind) {
  if (answerKind === "yes" && manualFilter?.applied) return manualFilter.candidates;
  // Un segno assente, incluso quello espresso in una frase mista, modifica il
  // ranking ma non esclude diagnosi sulla sola base di una mancata menzione.
  return entries;
}

function ensureInteractiveSymptomEvidence(interactive) {
  if (!(interactive.presentNorms instanceof Set)) interactive.presentNorms = new Set();
  if (!(interactive.absentNorms instanceof Set)) interactive.absentNorms = new Set();
  if (!(interactive.asked instanceof Set)) interactive.asked = new Set();
  if (!(interactive.tokenWeightByNorm instanceof Map)) interactive.tokenWeightByNorm = new Map();
  if (!Array.isArray(interactive.present)) interactive.present = [];
  if (!Array.isArray(interactive.absent)) interactive.absent = [];
}

function evidenceLabelMatchesToken(value, token) {
  const stripped = (value ?? "")
    .toString()
    .replace(/^\s*(?:non|senza|assenza\s+di)\s+/i, "")
    .trim();
  const normalized = normalizeSymptomText(stripped);
  if (!normalized) return false;
  return normalized === token || normalized.replace(/\s+/g, "_") === token;
}

function setInteractiveSymptomPolarity(interactive, token, polarity, label, weight = 1) {
  const norm = canonicalizeSymptomToken(token);
  if (!norm || !isMatchableSymptomToken(norm)) return false;
  ensureInteractiveSymptomEvidence(interactive);
  const pretty = label || prettyToken(norm);

  if (polarity === "present") {
    interactive.absentNorms.delete(norm);
    interactive.absent = interactive.absent.filter((item) => !evidenceLabelMatchesToken(item, norm));
    interactive.presentNorms.add(norm);
    if (!interactive.present.some((item) => evidenceLabelMatchesToken(item, norm))) {
      interactive.present.push(pretty);
    }
  } else if (polarity === "absent") {
    interactive.presentNorms.delete(norm);
    interactive.present = interactive.present.filter((item) => !evidenceLabelMatchesToken(item, norm));
    if (Array.isArray(interactive.firstSymptomTokens)) {
      interactive.firstSymptomTokens = interactive.firstSymptomTokens.filter((item) => item !== norm);
    }
    interactive.absentNorms.add(norm);
    if (!interactive.absent.some((item) => evidenceLabelMatchesToken(item, norm))) {
      interactive.absent.push(`non ${pretty}`);
    }
  } else {
    return false;
  }

  interactive.asked.add(norm);
  interactive.asked.add(`token:${norm}`);
  interactive.tokenWeightByNorm.set(norm, Math.max(0.4, Math.min(1.8, Number(weight) || 1)));
  return true;
}

function recordManualSymptomEvidence(interactive, parsed, answerKind, weight = 1) {
  if (!interactive || !parsed || !["yes", "no"].includes(answerKind)) return false;
  const positive = (parsed.presentMatchTokens ?? []).filter(isMatchableSymptomToken).slice(0, 12);
  const negative = (parsed.negatedTokens ?? []).filter(isMatchableSymptomToken).slice(0, 8);
  let recorded = false;

  for (const token of positive) {
    recorded = setInteractiveSymptomPolarity(
      interactive,
      token,
      answerKind === "yes" ? "present" : "absent",
      prettyToken(token),
      weight
    ) || recorded;
  }
  if (answerKind === "yes") {
    for (const token of negative) {
      recorded = setInteractiveSymptomPolarity(
        interactive,
        token,
        "absent",
        prettyToken(token),
        Math.max(0.62, weight * 0.9)
      ) || recorded;
    }
  }
  return recorded;
}

function applyManualSymptom(answerKind) {
  const it = state.interactive;
  if (!it.active) {
    $("triageStatus").textContent = "Avvia il triage prima di aggiungere sintomi.";
    return;
  }

  const raw = ($("triageAddSymptom")?.value ?? "").toString().trim();
  const parsed = parseClinicalSymptomInput(raw);
  const norm = parsed.normalizedText;
  if (!norm) {
    $("triageStatus").textContent = "Inserisci un sintomo da aggiungere (es. diarrea, febbre).";
    return;
  }
  if (norm.length < 3) {
    $("triageStatus").textContent = "Il sintomo è troppo corto. Usa almeno 3 caratteri.";
    return;
  }
  const usefulManualTokens = (parsed.presentMatchTokens ?? []).filter(isMatchableSymptomToken).slice(0, 12);
  const usefulNegTokens = (parsed.negatedTokens ?? []).filter((x) => isMatchableSymptomToken(x)).slice(0, 8);
  if (!usefulManualTokens.length && !usefulNegTokens.length) {
    $("triageStatus").textContent =
      "Sintomo troppo generico. Inserisci un sintomo clinico specifico (es. febbre, letargia, diarrea).";
    return;
  }

  const currentEntries = getInteractiveEntries();
  const manualFilter = filterByManualSymptomCandidates(currentEntries, raw, usefulManualTokens, usefulNegTokens);
  const yesMatches = manualFilter.candidates;
  const localWeight = Math.max(0.65, Math.min(1.6, (parsed.severityFactor ?? 1) * (parsed.durationFactor ?? 1)));

  if (answerKind === "yes") {
    if (!yesMatches.length) {
      $("triageStatus").textContent = `Nessun candidato con "${raw}".`;
      return;
    }
    pushInteractiveSnapshot();
    it.candidateIdxs = resolveManualSymptomCandidates(currentEntries, manualFilter, "yes").map((x) => x.idx);
    recordManualSymptomEvidence(it, parsed, "yes", localWeight);
    if (!manualFilter.applied) {
      const reason = manualFilter.reason === "tooFewMatches" ? "poche corrispondenze" : "copertura ridotta";
      $("triageStatus").textContent = `Sintomo non affidabile per filtrare (${reason}), applicato al punteggio.`;
    } else {
      $("triageStatus").textContent = "";
    }
  } else if (answerKind === "no") {
    pushInteractiveSnapshot();
    it.candidateIdxs = resolveManualSymptomCandidates(currentEntries, manualFilter, "no").map((x) => x.idx);
    recordManualSymptomEvidence(it, parsed, "no", localWeight);
    $("triageStatus").textContent = `Assenza di "${raw}" registrata nel punteggio; nessun candidato escluso.`;
  } else {
    return;
  }

  const input = $("triageAddSymptom");
  if (input) input.value = "";
  refreshInteractiveFlow();
}

function setQuestionVisible(visible) {
  const wrap = $("triageQuestion");
  wrap.hidden = !visible;
  wrap.style.display = visible ? "grid" : "none";
  $("triageYesBtn").disabled = !visible;
  $("triageNoBtn").disabled = !visible;
  $("triageSkipBtn").disabled = !visible;
  const badBtn = $("triageBadQuestionBtn");
  if (badBtn) badBtn.disabled = !visible;
  const hint = $("triageSplitHint");
  if (hint && !visible) {
    hint.hidden = true;
    hint.textContent = "-";
  }
}

function symptomMatchDetails(entry, symptomNorm) {
  const q = (symptomNorm ?? "").trim();
  if (!q) return { any: false, inSymptoms: false, inName: false, inToken: false };
  const qText = q.includes("_") ? prettyToken(q) : q;
  const symptomsSearch = entry.symptomsSearch ?? "";
  const inSymptoms = containsNormalizedTerm(symptomsSearch, qText);
  const inName = containsNormalizedTerm(entry.nameSearch, qText);
  const set = entry.symptomTokenSet;
  const inToken = !!set && (set.has(q) || (!qText.includes(" ") && set.has(qText)));
  return { any: inSymptoms || inName || inToken, inSymptoms, inName, inToken };
}

function getInteractiveTokenWeight(symptomNorm) {
  const map = state.interactive.tokenWeightByNorm;
  if (map && map.has(symptomNorm)) return map.get(symptomNorm);
  return 1.0;
}

function symptomBackgroundProbability(symptomNorm) {
  const N = Math.max(1, state.symptomN || state.normalized.length || 1);
  const df = state.symptomDf?.get(symptomNorm) ?? 0;
  const p = (df + 1) / (N + 2);
  return Math.max(BAYES_PROFILE_PRIOR.minBackground, Math.min(BAYES_PROFILE_PRIOR.maxBackground, p));
}

function symptomLikelihoodGivenPathology(entry, symptomNorm) {
  const profile = entry.pathologyProfile ?? {};
  if (CONTROLLED_DIAGNOSTIC_COMPOUND_TOKENS.has(symptomNorm)) {
    const expectedName = normalizeForSearch(prettyToken(symptomNorm));
    const entryName = normalizeForSearch(entry.name ?? "");
    if (expectedName && (entryName === expectedName || entryName.startsWith(`${expectedName} `))) {
      return BAYES_PROFILE_PRIOR.cardinal;
    }
    if (matchesControlledDiagnosticName(entry, symptomNorm)) return BAYES_PROFILE_PRIOR.tokenOnly;
    return BAYES_PROFILE_PRIOR.missing;
  }
  const evidence = profile.symptomLikelihoodByNorm?.[symptomNorm];
  if (evidence && Number.isFinite(evidence.likelihood)) {
    return clampNumber(evidence.likelihood, BAYES_PROFILE_PRIOR.tokenOnly, 0.92);
  }
  const cardinal = new Set(profile.cardinalSymptoms ?? []);
  const secondary = new Set(profile.secondarySymptoms ?? []);
  const differential = new Set(profile.differentialSymptoms ?? []);

  if (SYMPTOM_CANONICAL_COMPOUND_TOKENS.has(symptomNorm)) {
    const expectedName = normalizeForSearch(prettyToken(symptomNorm));
    const exactName = normalizeForSearch(entry.name ?? "");
    if (expectedName && (exactName === expectedName || exactName.startsWith(`${expectedName} `))) {
      return BAYES_PROFILE_PRIOR.cardinal;
    }
  }

  if (cardinal.has(symptomNorm)) return BAYES_PROFILE_PRIOR.cardinal;
  if (secondary.has(symptomNorm)) return BAYES_PROFILE_PRIOR.secondary;
  if (differential.has(symptomNorm)) return BAYES_PROFILE_PRIOR.differential;
  if (entry.symptomTokenSet?.has(symptomNorm)) return BAYES_PROFILE_PRIOR.tokenOnly;
  if (hasSymptom(entry, symptomNorm, { strict: false })) return BAYES_PROFILE_PRIOR.tokenOnly;
  return BAYES_PROFILE_PRIOR.missing;
}

function addSignalmentLogBias(entry, score) {
  let out = score;
  const w = BAYES_PROFILE_PRIOR;

  if (state.interactive.species !== "all") {
    const spec = entry.species ?? { dog: false, cat: false };
    const known = spec.dog || spec.cat;
    const match = state.interactive.species === "dog" ? spec.dog : spec.cat;
    out += match ? w.speciesMatchBoost : known ? w.speciesMismatchPenalty : w.speciesUnknownPenalty;
  }

  if (state.interactive.age !== "all") {
    const age = entry.ageProfile ?? { young: false, adult: false, senior: false };
    const known = age.young || age.adult || age.senior;
    const match = state.interactive.age === "young" ? age.young : state.interactive.age === "adult" ? age.adult : age.senior;
    out += match ? w.ageMatchBoost : known ? w.ageMismatchPenalty : w.ageUnknownPenalty;
  }

  if (state.interactive.sex !== "all") {
    const sex = entry.sexProfile ?? { male: false, female: false };
    const known = sex.male || sex.female;
    const base = sexBaseSex(state.interactive.sex);
    const match = base === "male" ? sex.male : sex.female;
    out += match ? w.sexMatchBoost : known ? w.sexMismatchPenalty : w.sexUnknownPenalty;
  }

  return out;
}

function addDurationLogBias(entry, score) {
  const wanted = state.interactive.durationBucket ?? "unknown";
  if (wanted === "unknown") return score;
  const hint = entry.pathologyProfile?.durationHint ?? "unknown";
  const w = BAYES_PROFILE_PRIOR;

  if (wanted === "acute") {
    if (hint === "acute" || hint === "mixed") return score + w.acuteMatchBoost;
    if (hint === "chronic") return score + w.durationMismatchPenalty;
  }
  if (wanted === "chronic") {
    if (hint === "chronic" || hint === "mixed") return score + w.chronicMatchBoost;
    if (hint === "acute") return score + w.durationMismatchPenalty;
  }
  return score;
}

function computePresentSymptomCoverageBias(entry, presentSet) {
  if (!(presentSet instanceof Set) || !presentSet.size) return 0;
  const profile = entry.pathologyProfile ?? {};
  const evidenceByNorm = profile.symptomLikelihoodByNorm ?? {};
  const cardinal = new Set(profile.cardinalSymptoms ?? []);
  const secondary = new Set(profile.secondarySymptoms ?? []);
  const firstTokens = new Set(state.interactive?.firstSymptomTokens ?? []);
  const w = BAYES_PROFILE_PRIOR;

  let cardinalHits = 0;
  let secondaryHits = 0;
  let evidenceHits = 0;
  let firstCardinalHits = 0;
  let firstSecondaryHits = 0;

  for (const symptomNorm of presentSet) {
    const norm = (symptomNorm ?? "").toString().trim();
    if (!norm) continue;
    const tier = evidenceByNorm[norm]?.tier ?? "";
    const inCardinal = cardinal.has(norm) || tier === "cardinal";
    const inSecondary = secondary.has(norm) || tier === "secondary";

    if (inCardinal) {
      cardinalHits += 1;
      if (firstTokens.has(norm)) firstCardinalHits += 1;
      continue;
    }
    if (inSecondary) {
      secondaryHits += 1;
      if (firstTokens.has(norm)) firstSecondaryHits += 1;
      continue;
    }
    if (evidenceByNorm[norm]) evidenceHits += 1;
  }

  const cardinalBase = cardinal.size ? cardinalHits / Math.min(3, cardinal.size) : 0;
  const secondaryBase = secondary.size ? secondaryHits / Math.min(4, secondary.size) : 0;
  let bias = 0;
  bias += Math.min(3, cardinalHits) * w.presentCardinalHitBoost;
  bias += Math.min(4, secondaryHits) * w.presentSecondaryHitBoost;
  bias += Math.min(2, evidenceHits) * w.presentEvidenceHitBoost;
  bias += Math.min(2, firstCardinalHits) * w.firstSymptomCardinalBoost;
  if (!firstCardinalHits && firstSecondaryHits) bias += w.firstSymptomSecondaryBoost;
  if (!cardinalHits && !secondaryHits && evidenceHits <= 1) bias += w.weakSymptomCoveragePenalty;
  bias += Math.max(0, cardinalBase - 0.34) * 0.16;
  bias += Math.max(0, secondaryBase - 0.25) * 0.08;
  return clampNumber(bias, w.coverageBiasMin, w.coverageBiasMax);
}

function computeInteractiveBayesLogScore(entry) {
  const present = new Set([
    ...(state.interactive.firstSymptomTokens ?? []),
    ...[...(state.interactive.presentNorms ?? new Set())],
  ]);
  const absent = new Set([...(state.interactive.absentNorms ?? new Set())]);

  let logScore = 0;
  for (const symptomNorm of present) {
    const p = symptomLikelihoodGivenPathology(entry, symptomNorm);
    const bg = symptomBackgroundProbability(symptomNorm);
    const weight = Math.max(0.45, Math.min(1.8, getInteractiveTokenWeight(symptomNorm)));
    logScore += weight * Math.log((p + BAYES_DECISION_EPS) / (bg + BAYES_DECISION_EPS));
  }

  for (const symptomNorm of absent) {
    const p = symptomLikelihoodGivenPathology(entry, symptomNorm);
    const bg = symptomBackgroundProbability(symptomNorm);
    const weight = Math.max(0.4, Math.min(1.5, getInteractiveTokenWeight(symptomNorm)));
    logScore += weight * Math.log((1 - p + BAYES_DECISION_EPS) / (1 - bg + BAYES_DECISION_EPS));
  }

  logScore = addSignalmentLogBias(entry, logScore);
  logScore = addDurationLogBias(entry, logScore);
  logScore += computePresentSymptomCoverageBias(entry, present);
  logScore += clampNumber(entry.pathologyProfile?.prevalenceBias ?? 0, BAYES_PROFILE_PRIOR.prevalenceBiasMin, BAYES_PROFILE_PRIOR.prevalenceBiasMax);
  return logScore;
}

// Compatibilita retroattiva con harness/test gia presenti.
function computeInteractiveWeightedScore(entry) {
  return computeInteractiveBayesLogScore(entry);
}

function computeSizeBreedBoost(entry, sizeFilter, breedFilter) {
  if (sizeFilter === "all" && !breedFilter) return 0;
  let boost = 0;
  const sections = entry?.sections ?? entry?.sezioni ?? {};
  const text = [
    sections.SEGNALAZIONE ?? "", sections.FATTORI_RISCHIO ?? "",
    sections.VARIE ?? "", sections.GENETICA ?? "",
    entry?.signsText ?? ""
  ].join(" ").toLowerCase();

  if (sizeFilter !== "all") {
    const sizeKeywords = {
      toy: ["toy", "miniatura", "chihuahua", "yorkshire", "pomerania", "maltese", "papillon"],
      small: ["piccola taglia", "piccol", "bichon", "carlino", "pug", "jack russell", "bassotto", "dachshund", "shih tzu", "cavalier king"],
      medium: ["media taglia", "medi", "cocker", "beagle", "border collie", "bulldog", "bull terrier", "shar pei", "staffordshire"],
      large: ["grande taglia", "grand", "labrador", "pastore tedesco", "golden retriever", "rottweiler", "doberman", "boxer", "husky", "setter", "pointer", "weimaraner", "torace profondo"],
      giant: ["gigante", "giant", "alano", "san bernardo", "terranova", "mastiff", "leonberger", "cane corso", "irish wolfhound", "great dane", "newfoundland"],
    };
    const kws = sizeKeywords[sizeFilter] ?? [];
    if (kws.some((kw) => text.includes(kw))) boost += 0.35;
    if (sizeFilter === "large" || sizeFilter === "giant") {
      if (text.includes("grande") || text.includes("gigante") || text.includes("torace profondo")) boost += 0.15;
    }
    if (sizeFilter === "toy" || sizeFilter === "small") {
      if (text.includes("piccola taglia") || text.includes("toy") || text.includes("miniatura")) boost += 0.15;
    }
  }

  if (breedFilter && breedFilter.length >= 3) {
    const breedTokens = breedFilter.split(/[\s,]+/).filter((t) => t.length >= 3);
    for (const token of breedTokens) {
      if (text.includes(token)) { boost += 0.45; break; }
    }
  }

  return boost;
}

function scoreInteractiveEntries(entries) {
  const sizeF = state.interactive?.sizeFilter ?? "all";
  const breedF = state.interactive?.breedFilter ?? "";
  const scored = entries.map((entry) => ({
    entry,
    raw: computeInteractiveBayesLogScore(entry) + computeSizeBreedBoost(entry, sizeF, breedF),
  }));
  const probabilities = computeProbabilitiesFromScores(
    scored.map((x) => x.raw),
    TRIAGE_PROBABILITY_TEMPERATURE
  );

  const confidenceByIdx = new Map();
  const probabilityByIdx = new Map();
  const rawByIdx = new Map();
  const results = scored
    .map((item, idx) => {
      const probability = probabilities[idx] ?? 0;
      const confidence = computeConfidenceFromProbability(probability);
      confidenceByIdx.set(item.entry.idx, confidence);
      probabilityByIdx.set(item.entry.idx, probability);
      rawByIdx.set(item.entry.idx, item.raw);
      return {
        entry: item.entry,
        raw: item.raw,
        score: probability,
        confidence,
        probability,
        hitLabel: "Score relativo triage (Bayes + prior clinico)",
        snippet: contextSnippet(item.entry.signsText || item.entry.fullText, (state.interactive.firstSymptom || "").toLowerCase(), 240),
      };
    })
    .sort(
      (a, b) =>
        (b.probability ?? 0) - (a.probability ?? 0) ||
        (b.raw ?? 0) - (a.raw ?? 0) ||
        (displayEntryName(a.entry?.name) || "N/D").localeCompare(displayEntryName(b.entry?.name) || "N/D")
    );

  return { results, probabilityByIdx, confidenceByIdx, rawByIdx };
}

function computeProbabilitiesFromScores(scores, temperature = TRIAGE_PROBABILITY_TEMPERATURE) {
  if (!Array.isArray(scores) || !scores.length) return [];
  const maxScore = Math.max(...scores);
  const temp = Math.max(0.05, Number(temperature) || TRIAGE_PROBABILITY_TEMPERATURE);
  const exps = scores.map((s) => Math.exp((s - maxScore) / temp));
  const sumExp = exps.reduce((a, b) => a + b, 0);
  if (!sumExp) return scores.map(() => 0);
  return exps.map((v) => (v / sumExp) * 100);
}

function computeConfidenceFromProbability(probabilityPct) {
  const p = Math.max(0, Math.min(100, Number(probabilityPct) || 0));
  const conf = Math.round(34 + p * 0.65);
  return Math.max(5, Math.min(99, conf));
}

function stopInteractive(message = "Inserisci specie, età, sesso e un sintomo principale, poi premi Avvia.", resetInput = false) {
  const hadActive = !!state.interactive?.active;
  setTriageActiveChrome(false);
  const symptomInput = $("triageSymptom");
  if (symptomInput) delete symptomInput.dataset.redFlag;
  const finalCaseId = hadActive ? ensureTriageFeedbackCaseId(false) : "";
  const finalSnapshot = hadActive ? collectTriageSnapshot() : null;
  const finalTopCandidates = hadActive ? getTopCandidatesSnapshot(5) : [];
  if (state.caseSyncTimer) {
    clearTimeout(state.caseSyncTimer);
    state.caseSyncTimer = null;
  }

  state.interactive = {
    active: false,
    species: "all",
    age: "all",
    sex: "all",
    sizeFilter: "all",
    breedFilter: "",
    firstSymptom: "",
    firstSymptomNorm: "",
    firstSymptomTokens: [],
    durationBucket: "unknown",
    severityLevel: "unknown",
    candidateIdxs: [],
    asked: new Set(),
    history: [],
    present: [],
    presentNorms: new Set(),
    absent: [],
    absentNorms: new Set(),
    tokenWeightByNorm: new Map(),
    currentQuestion: null,
    confidenceByIdx: new Map(),
    probabilityByIdx: new Map(),
    logScoreByIdx: new Map(),
  };

  if (resetInput) {
    $("triageSpecies").value = "all";
    $("triageAge").value = "all";
    $("triageSex").value = "all";
    if ($("triageSize")) $("triageSize").value = "all";
    if ($("triageBreed")) $("triageBreed").value = "";
    $("triageSymptom").value = "";
    const add = $("triageAddSymptom");
    if (add) add.value = "";
  }

  setQuestionVisible(false);
  setTriageDashVisible(false);
  showTriageSavePatientCard(false);
  $("triageExams").hidden = true;
  $("triageExamsList").innerHTML = "";
  $("triageQuestionText").textContent = "Nessuna domanda attiva.";
  $("triageSplitHint").hidden = true;
  $("triageSplitHint").textContent = "-";
  $("triageYesBtn").textContent = "Si";
  $("triageNoBtn").textContent = "No";
  const undoBtn = $("triageUndoBtn");
  if (undoBtn) undoBtn.disabled = true;
  const topWrap = $("triageTopCandidates");
  const topList = $("triageTopCandidatesList");
  if (topWrap) topWrap.hidden = true;
  if (topList) topList.innerHTML = "";
  renderTriageChips([], []);
  const c = $("triageCandidateCount");
  const a = $("triageAskedCount");
  const t = $("triageTopScore");
  if (c) c.textContent = "-";
  if (a) a.textContent = "-";
  if (t) t.textContent = "-";
  $("triageStatus").textContent = message;
  $("triageSummaryMeta").textContent = "Inserisci un sintomo, poi rispondi alle domande";
  renderTriageRedFlags([]);

  if (hadActive && finalCaseId && state.activePatientId) {
    void persistCurrentTriageCase("stopped", {
      caseId: finalCaseId,
      snapshot: finalSnapshot,
      topCandidates: finalTopCandidates,
    });
  }
}

function renderInteractiveResults(entries) {
  const scored = scoreInteractiveEntries(entries);
  const results = scored.results;
  state.interactive.confidenceByIdx = scored.confidenceByIdx;
  state.interactive.probabilityByIdx = scored.probabilityByIdx;
  state.interactive.logScoreByIdx = scored.rawByIdx;

  state.lastResults = results;
  if (results.length && !results.some((r) => r.entry.idx === state.activeIndex)) {
    state.activeIndex = results[0].entry.idx;
  }
  renderResults(results);
  renderTriageRedFlags(results);

  if (!results.length) {
    state.activeIndex = null;
    $("copyMdBtn").disabled = true;
    $("detailTitle").textContent = "Nessun candidato";
    $("detailSubtitle").textContent = "-";
    $("detailBody").innerHTML =
      `<div class="empty"><div class="empty__title">Nessun candidato</div><div class="empty__text">Prova a cambiare sintomo iniziale o specie.</div></div>`;
    $("resultsCount").textContent = "0";
    return;
  }

  const selected = state.entryByIdx.get(state.activeIndex);
  renderDetail(selected, "");
  $("copyMdBtn").disabled = !selected;
}

function renderExamSuggestions(entries, results) {
  const examWrap = $("triageExams");
  const examList = $("triageExamsList");
  const topRows = (results ?? state.lastResults ?? []).slice(0, TRIAGE_TOP_CANDIDATES_LIMIT);
  const topCount = topRows.length;
  const formatExamLabel = (label, norm) => {
    let out = (label ?? "").toString().replace(/\s+/g, " ").trim();
    if (!out) out = prettyToken(norm ?? "");
    out = out
      .replace(/^[\u2022\-:;,\s.]+/, "")
      .replace(/[\u2022\-:;,\s.]+$/, "")
      .replace(/^(esami?|test)\s+(di laboratorio|diagnostici?|laboratory tests?)\s*[:\-]?\s*/i, "")
      .trim();
    if (out.length > 96) out = `${out.slice(0, 93).trimEnd()}...`;
    if (out && out === out.toLowerCase()) out = `${out.charAt(0).toUpperCase()}${out.slice(1)}`;
    return out || "Esame";
  };
  const formatBranchLabel = (rows, fallback = "N/D", fallbackPct = 0) => {
    const safeRows = Array.isArray(rows) ? rows : [];
    if (!safeRows.length) return `${escapeHtml(fallback)} <span class="triage-exams__muted">(peso ramo ${Math.round(fallbackPct)}%)</span>`;
    const top = safeRows
      .slice(0, 2)
      .map((row) => `${escapeHtml(displayEntryName(row.name))} (${(Number(row.probability) || 0).toFixed(1)}%)`)
      .join("<br>");
    const mass = `<span class="triage-exams__muted">peso ramo ${Math.round(fallbackPct)}%</span>`;
    if (safeRows.length <= 2) return `${top}<br>${mass}`;
    return `${top}<br><span class="triage-exams__muted">+ altri ${safeRows.length - 2} | peso ramo ${Math.round(fallbackPct)}%</span>`;
  };
  const formatFindingList = (items, fallback = "", tone = "neutral") => {
    const safeItems = (Array.isArray(items) ? items : [])
      .map((item) => (item ?? "").toString().trim())
      .filter(Boolean)
      .slice(0, 3);
    if (!safeItems.length) {
      return fallback ? `<div class="triage-exams__hint">${escapeHtml(fallback)}</div>` : "";
    }
    const cls = tone && tone !== "neutral" ? ` triage-exams__findingList--${tone}` : "";
    return `<ul class="triage-exams__findingList${cls}">${safeItems
      .map((item) => `<li>${escapeHtml(item)}</li>`)
      .join("")}</ul>`;
  };
  const discriminativeRaw = buildDiscriminativeExamSuggestions(results ?? state.lastResults ?? [], 5);
  const broadRaw = buildExamSuggestions(entries, 6);

  if (!discriminativeRaw.length && !broadRaw.length) {
    examWrap.hidden = true;
    examList.innerHTML = "";
    return;
  }

  const merged = [];
  const used = new Set();
  for (const item of discriminativeRaw) {
    merged.push({
      kind: "discriminative",
      norm: item.norm,
      label: formatExamLabel(item.label, item.norm),
      count: item.count,
      split: item.split,
      yesCount: item.yesCount,
      noCount: item.noCount,
      yesTop: item.yesTop,
      noTop: item.noTop,
      yesTopProb: item.yesTopProb,
      noTopProb: item.noTopProb,
      yesTopRows: item.yesTopRows,
      noTopRows: item.noTopRows,
      yesMassPct: item.yesMassPct,
      noMassPct: item.noMassPct,
      focusFindings: item.focusFindings,
      yesFindings: item.yesFindings,
      noFindings: item.noFindings,
    });
    used.add(item.norm);
  }
  for (const item of broadRaw) {
    if (used.has(item.norm)) continue;
    merged.push({
      kind: "broad",
      norm: item.norm,
      label: formatExamLabel(item.label, item.norm),
      count: item.count,
      split: 0,
    });
    if (merged.length >= 8) break;
  }

  const discriminative = merged.filter((item) => item.kind === "discriminative");
  const broad = merged.filter((item) => item.kind === "broad");
  const rows = [];

  if (discriminative.length) {
    rows.push(`<li class="triage-exams__sectionTitle">Esami citati nei candidati (supporto documentale)</li>`);
    for (const item of discriminative) {
      const encodedNorm = encodeURIComponent(item.norm || "");
      const encodedLabel = encodeURIComponent(item.label || "");
      rows.push(`<li class="triage-exams__item triage-exams__item--discriminative">
        <div class="triage-exams__head"><strong>${escapeHtml(item.label)}</strong> <span class="badge">testo non strutturato</span></div>
        <div class="triage-exams__why">Menzionato in ${item.count}/${Math.max(topCount, 1)} candidati top. La menzione non predice l'esito e non esclude candidati.</div>
        <div class="triage-exams__focus">
          <div class="triage-exams__blockTitle">Reperti estratti da verificare</div>
          ${formatFindingList(item.focusFindings, "Reperto specifico non estratto dal testo dei candidati top.")}
        </div>
        <div class="triage-exams__actions">
          <button class="btn btn--primary triage-exams__action triage-exams__action--yes" type="button" data-exam-norm="${encodedNorm}" data-exam-outcome="yes" data-exam-label="${encodedLabel}">Registra POSITIVO</button>
          <button class="btn btn--ghost triage-exams__action triage-exams__action--no" type="button" data-exam-norm="${encodedNorm}" data-exam-outcome="no" data-exam-label="${encodedLabel}">Registra NEGATIVO</button>
        </div>
      </li>`);
    }
  } else {
    rows.push(
      `<li class="triage-exams__notice">Nessun esame con reperti strutturati nei candidati correnti. Le menzioni sotto sono solo riferimenti documentali.</li>`
    );
  }

  if (broad.length) {
    rows.push(`<li class="triage-exams__sectionTitle">Altri esami menzionati</li>`);
    for (const item of broad) {
      rows.push(`<li class="triage-exams__item triage-exams__item--support">
        <div class="triage-exams__head"><strong>${escapeHtml(item.label)}</strong> <span class="badge">supporto</span></div>
        <div class="triage-exams__muted">Ricorre in ${item.count} candidati; non viene usato per inferire l'esito o scartare diagnosi.</div>
      </li>`);
    }
  }

  examWrap.hidden = false;
  examList.innerHTML = rows.join("");

  examList.onclick = (event) => {
    const btn = event.target?.closest?.("button[data-exam-norm]");
    if (!btn) return;
    const norm = decodeURIComponent(btn.getAttribute("data-exam-norm") || "");
    const outcome = (btn.getAttribute("data-exam-outcome") || "yes").toLowerCase();
    const label = decodeURIComponent(btn.getAttribute("data-exam-label") || "");
    applyInteractiveExamAnswer(norm, label, outcome === "no" ? "no" : "yes");
  };
}

function refreshInteractiveFlow() {
  if (!state.interactive.active) return;
  const entries = getInteractiveEntries();
  const total = entries.length;

  if (!total) {
    state.interactive.currentQuestion = null;
    setQuestionVisible(false);
    setTriageDashVisible(false);
    $("triageQuestionText").textContent = "Nessuna domanda disponibile.";
    $("triageStatus").textContent = "Nessun candidato compatibile con i filtri correnti. Usa Reset e riprova.";
    $("triageSummaryMeta").textContent = "0 candidati";
    $("triageCandidateCount").textContent = "0";
    $("triageAskedCount").textContent = "0";
    $("triageTopScore").textContent = "-";
    renderTriageTopCandidates([]);
    renderInteractiveResults([]);
    scheduleCurrentTriageCaseSync("progress");
    return;
  }

  const firstPresentTxt = [...new Set(
    (state.interactive.firstSymptomTokens ?? []).map((token) => prettyToken(token)).filter(Boolean)
  )];
  const presentTxt = [...firstPresentTxt, ...state.interactive.present].filter(Boolean);
  const absentTxt = [...state.interactive.absent].filter(Boolean);
  const stepCount = Array.isArray(state.interactive.history) ? state.interactive.history.length : 0;

  setTriageDashVisible(true);
  $("triageCandidateCount").textContent = `${total}`;
  $("triageAskedCount").textContent = `${stepCount}`;
  renderTriageChips(presentTxt, absentTxt);
  const undoBtn = $("triageUndoBtn");
  if (undoBtn) undoBtn.disabled = !(Array.isArray(state.interactive.history) && state.interactive.history.length);

  const filterParts = [];
  if (state.interactive.species !== "all") filterParts.push(state.interactive.species === "dog" ? "cane" : "gatto");
  if (state.interactive.age !== "all") filterParts.push(`eta ${ageFilterLabel(state.interactive.age)}`);
  if (state.interactive.sex !== "all") filterParts.push(`sesso ${sexFilterLabel(state.interactive.sex)}`);
  if (state.interactive.durationBucket && state.interactive.durationBucket !== "unknown")
    filterParts.push(`durata ${state.interactive.durationBucket}`);
  if (state.interactive.severityLevel && state.interactive.severityLevel !== "unknown")
    filterParts.push(`intensita ${state.interactive.severityLevel}`);
  const filterTxt = filterParts.length ? `Filtri: ${filterParts.join(", ")}` : "Filtri: nessuno";
  $("triageStatus").textContent = `Triage attivo. ${filterTxt}. Rispondi alla domanda o aggiungi un sintomo manualmente.`;
  $("triageSummaryMeta").textContent = `${total} patologie | ${stepCount} passi`;

  renderInteractiveResults(entries);
  const nextQ = pickNextQuestion(entries, state.interactive.asked, state.interactive.probabilityByIdx);
  state.interactive.currentQuestion = nextQ;
  if (nextQ && total > 2) {
    setQuestionVisible(true);
    const formatted = formatTriageQuestion(nextQ);
    $("triageQuestionText").textContent = formatted.lead
      ? `[${formatted.lead}] ${formatted.text}`
      : formatted.text;
    const mentionedCount = entries.filter((entry) => hasInteractiveQuestion(entry, nextQ)).length;
    $("triageYesBtn").textContent = "Si";
    $("triageNoBtn").textContent = "No";
    const hint = $("triageSplitHint");
    if (hint) {
      hint.hidden = false;
      hint.textContent = `Segno menzionato in ${mentionedCount}/${total} schede. La risposta aggiorna il ranking senza escludere candidati.`;
    }
  } else {
    setQuestionVisible(false);
    $("triageQuestionText").textContent = "Nessuna domanda utile: apri i candidati in Risultati per leggere i dettagli.";
    $("triageYesBtn").textContent = "Si";
    $("triageNoBtn").textContent = "No";
    if (total <= 2) {
      $("triageStatus").textContent = `Quasi finito. Rimangono ${total} candidati: apri i dettagli in Risultati.`;
    } else {
      $("triageStatus").textContent = `Triage attivo. ${filterTxt}. Nessuna domanda utile: usa \"Aggiungi sintomo\" per restringere.`;
    }
  }

  renderExamSuggestions(entries, state.lastResults);
  const topProb = state.lastResults?.[0]?.probability;
  if (Number.isFinite(topProb)) {
    const rounded = Number(topProb).toFixed(1);
    $("triageTopScore").textContent = `${rounded}%`;
    const topSummary = buildTopCandidatesSummary(state.lastResults);
    $("triageSummaryMeta").textContent = `${total} patologie | ${stepCount} passi | top rel ${rounded}%${topSummary ? ` | ${topSummary}` : ""}`;
  } else {
    $("triageTopScore").textContent = "-";
  }
  renderTriageTopCandidates(state.lastResults);
  setResultsSummary(`Triage: ${total} candidati`);
  scheduleCurrentTriageCaseSync("progress");
}

function setTriageActiveChrome(active) {
  // UI pulita: a triage avviato togli il rumore (chip emergenze + dettagli aperti).
  const shortcuts = document.querySelector(".emergency-shortcuts");
  if (shortcuts) shortcuts.hidden = !!active;
  const adv = $("triageAdvanced");
  if (active && adv) adv.open = false;
  const hero = document.querySelector(".triage-hero");
  if (hero) hero.classList.toggle("triage-hero--active", !!active);
}

function startInteractive() {
  ensurePathologyProfiles();
  const wasActive = !!state.interactive.active;
  const species = $("triageSpecies").value || "all";
  const age = $("triageAge").value || "all";
  const sex = $("triageSex").value || "all";
  const sizeFilter = $("triageSize")?.value || "all";
  const breedFilter = ($("triageBreed")?.value ?? "").trim().toLowerCase();
  const symptom = ($("triageSymptom").value ?? "").trim();
  const parsed = parseClinicalSymptomInput(symptom);
  const symptomNorm = parsed.normalizedText;
  const firstTokens = (parsed.presentMatchTokens ?? []).filter((t) => isMatchableSymptomToken(t)).slice(0, 10);
  const firstNegTokens = (parsed.negatedTokens ?? []).filter((t) => isMatchableSymptomToken(t)).slice(0, 8);

  if (!symptomNorm) {
    stopInteractive("Inserisci un sintomo principale prima di avviare il triage.", false);
    return;
  }
  // Paziente opzionale: si può avviare il triage senza; la scheda "Vuoi salvare il paziente?" appare sul lato
  const hasPatient = !!getActivePatient();
  if (!hasPatient) {
    setTriagePatientStatus("Puoi avviare il triage senza paziente. Apri la scheda laterale per salvare il caso su un paziente.", "info");
  }
  if (symptomNorm.length < 3) {
    stopInteractive("Il sintomo iniziale è troppo corto. Usa almeno 3 caratteri.", false);
    return;
  }
  if (!firstTokens.length && !firstNegTokens.length) {
    stopInteractive("Il sintomo iniziale è troppo generico. Usa un sintomo clinico specifico (es. vomito, diarrea, tosse, zoppia).", false);
    return;
  }

  let candidates = state.normalized.filter(
    (entry) => speciesMatch(entry, species) && ageMatch(entry, age) && sexMatch(entry, sex)
  );
  const deduped = [];
  const seen = new Set();
  for (const entry of candidates) {
    if (isSearchBlockedEntry(entry)) continue;
    if (isTriageExcludedEntry(entry)) continue;
    const key = searchResultDedupeKey(entry);
    if (seen.has(key)) continue;
    seen.add(key);
    deduped.push(entry);
  }
  candidates = deduped;
  if (firstTokens.length) {
    candidates = filterInitialTriageCandidates(candidates, firstTokens);
  }
  if (!candidates.length) {
    stopInteractive(`Nessuna voce trovata per "${symptom}" con i filtri selezionati.`, false);
    return;
  }

  const tokenWeightByNorm = new Map();
  const firstWeight = Math.max(0.65, Math.min(1.6, (parsed.severityFactor ?? 1) * (parsed.durationFactor ?? 1)));
  for (const t of firstTokens) tokenWeightByNorm.set(t, firstWeight);
  for (const t of firstNegTokens) tokenWeightByNorm.set(t, Math.max(0.62, firstWeight * 0.9));

  state.interactive = {
    active: true,
    species,
    age,
    sex,
    sizeFilter,
    breedFilter,
    firstSymptom: symptom,
    firstSymptomNorm: symptomNorm,
    firstSymptomTokens: [...firstTokens],
    durationBucket: parsed.duration ?? "unknown",
    severityLevel: parsed.severity ?? "unknown",
    candidateIdxs: candidates.map((x) => x.idx),
    asked: new Set([...firstTokens, ...firstNegTokens]),
    history: [],
    present: [],
    presentNorms: new Set(),
    absent: firstNegTokens.map((t) => `non ${prettyToken(t)}`),
    absentNorms: new Set(firstNegTokens),
    tokenWeightByNorm,
    currentQuestion: null,
    confidenceByIdx: new Map(),
    probabilityByIdx: new Map(),
    logScoreByIdx: new Map(),
  };

  const caseId = !wasActive ? ensureTriageFeedbackCaseId(true) : ensureTriageFeedbackCaseId(false);
  if (caseId) setActiveCaseId(caseId, true);
  const patient = getActivePatient();
  if (patient) {
    setTriagePatientStatus(
      `Triage avviato per ${patient.name || "paziente"} (${caseId || "case id non disponibile"}).`,
      "success"
    );
    void persistCurrentTriageCase(!wasActive ? "started" : "resumed");
  } else {
    setTriagePatientStatus("Triage avviato. Apri la scheda «Vuoi salvare il paziente?» per anagrafica e follow-up.", "success");
  }
  showTriageSavePatientCard(!patient);
  setTriageActiveChrome(true);
  refreshInteractiveFlow();
}

function recordInteractiveSymptomOutcome(interactive, question, answerKind) {
  if (!interactive || !question?.norm) return false;
  const norm = question.norm;
  const label = question.label || prettyToken(norm);
  if (!(interactive.presentNorms instanceof Set)) interactive.presentNorms = new Set();
  if (!(interactive.absentNorms instanceof Set)) interactive.absentNorms = new Set();
  if (!(interactive.asked instanceof Set)) interactive.asked = new Set();
  if (!(interactive.tokenWeightByNorm instanceof Map)) interactive.tokenWeightByNorm = new Map();
  if (!Array.isArray(interactive.present)) interactive.present = [];
  if (!Array.isArray(interactive.absent)) interactive.absent = [];

  if (answerKind === "yes") {
    interactive.absentNorms.delete(norm);
    interactive.presentNorms.add(norm);
    interactive.absent = interactive.absent.filter((item) => normalizeSymptomText(item) !== normalizeSymptomText(label));
    if (!interactive.present.some((item) => normalizeSymptomText(item) === normalizeSymptomText(label))) {
      interactive.present.push(label);
    }
    interactive.tokenWeightByNorm.set(norm, 1.0);
  } else if (answerKind === "no") {
    interactive.presentNorms.delete(norm);
    interactive.absentNorms.add(norm);
    interactive.present = interactive.present.filter((item) => normalizeSymptomText(item) !== normalizeSymptomText(label));
    if (!interactive.absent.some((item) => normalizeSymptomText(item) === normalizeSymptomText(label))) {
      interactive.absent.push(label);
    }
    interactive.tokenWeightByNorm.set(norm, 1.0);
  }

  if (question.kind === "phrase") interactive.asked.add(`phrase:${norm}`);
  else {
    interactive.asked.add(norm);
    interactive.asked.add(`token:${norm}`);
  }
  return true;
}

function applyInteractiveAnswer(answerKind) {
  if (!state.interactive.active) return;
  const q = state.interactive.currentQuestion;
  if (!q) return;
  const candidateCount = (state.interactive.candidateIdxs ?? []).length;
  pushInteractiveSnapshot();
  recordInteractiveSymptomOutcome(state.interactive, q, answerKind);
  refreshInteractiveFlow();
  const outcome = answerKind === "yes" ? "presente" : answerKind === "no" ? "assente" : "saltato";
  $("triageStatus").textContent = `Segno "${q.label}" registrato come ${outcome}; nessun candidato escluso (${candidateCount}).`;
}

function recordInteractiveExamOutcome(interactive, examNorm, examLabel, answerKind) {
  if (!interactive) return false;
  const norm = (examNorm ?? "").toString().trim();
  if (!norm) return false;
  if (!(interactive.asked instanceof Set)) interactive.asked = new Set();
  const askedKey = `exam:${norm}`;
  if (interactive.asked.has(askedKey)) return false;
  if (!Array.isArray(interactive.present)) interactive.present = [];
  if (!Array.isArray(interactive.absent)) interactive.absent = [];
  const label = examLabel || prettyToken(norm);
  interactive.asked.add(askedKey);
  if (answerKind === "no") interactive.absent.push(`Esame: ${label} negativo`);
  else interactive.present.push(`Esame: ${label} positivo`);
  return true;
}

function applyInteractiveExamAnswer(examNorm, examLabel, answerKind) {
  if (!state.interactive.active) {
    $("triageStatus").textContent = "Avvia il triage prima di usare gli esami suggeriti.";
    return;
  }

  const it = state.interactive;
  const norm = (examNorm ?? "").toString().trim();
  if (!norm) return;
  if (it.asked.has(`exam:${norm}`)) {
    $("triageStatus").textContent = "Hai già applicato questo esame nel triage corrente.";
    return;
  }

  const label = examLabel || prettyToken(norm);
  const candidateCount = (it.candidateIdxs ?? []).length;
  pushInteractiveSnapshot();
  recordInteractiveExamOutcome(it, norm, label, answerKind);

  refreshInteractiveFlow();
  const outcomeLabel = answerKind === "no" ? "negativo" : "positivo";
  $("triageStatus").textContent = `Esito ${outcomeLabel} per "${label}" registrato a scopo documentale; nessun candidato escluso (${candidateCount}).`;
}

function toMarkdown(entry) {
  const lines = [];
  lines.push(`# ${displayEntryName(entry?.name || "N/D")}`);
  const meta = [];
  if (entry.page !== "") meta.push(`Pagina: ${entry.page}`);
  if (entry.kind) meta.push(`Tipo: ${kindLabel(entry.kind)}`);
  lines.push(meta.length ? `\n_${meta.join(" | ")}_\n` : "");

  for (const [section, content] of Object.entries(entry.sections ?? {})) {
    const sectionText = normalizeSectionDisplayText(content, section);
    if (!sectionText) continue;
    lines.push(`\n## ${sectionLabel(section)}\n`);
    lines.push(sectionText);
    lines.push("\n");
  }
  return lines.join("\n").trim() + "\n";
}

async function copyToClipboard(text) {
  await navigator.clipboard.writeText(text);
}

function selectEntry(idx, options = {}) {
  ensurePathologyProfiles();
  state.activeIndex = idx;
  const entry = state.normalized.find((e) => e.idx === idx);
  renderResults(state.lastResults ?? []);
  renderDetail(entry, (state.query ?? "").trim().toLowerCase());
  $("copyMdBtn").disabled = !entry;

  if (options.focusResult || options.revealDetail) {
    setTimeout(() => {
      const mobile = window.matchMedia?.("(max-width: 900px)")?.matches === true;
      const reducedMotion = window.matchMedia?.("(prefers-reduced-motion: reduce)")?.matches === true;
      if (options.revealDetail && mobile) {
        const panel = document.querySelector(".panel-detail");
        panel?.scrollIntoView({ behavior: reducedMotion ? "auto" : "smooth", block: "start" });
        $("detailTitle")?.focus({ preventScroll: true });
      } else if (options.focusResult) {
        $("resultsList")?.querySelector(`[data-idx="${idx}"]`)?.focus({ preventScroll: true });
      }
    }, 0);
  }
}

function getSectionKeyForSearch(sectionUiValue) {
  // Se l'utente sceglie dalla lista "italiano" (es. DIAGNOSI), e gia la chiave nel DB italiano/tradotto.
  // In fallback, usiamo esattamente la stringa selezionata.
  return (sectionUiValue ?? "").toString().trim();
}

const DEFAULT_SUGGESTIONS = [
  "insufficienza renale",
  "vomito cronico",
  "diarrea cronica",
  "diabete mellito",
  "leptospirosi",
  "obesita",
  "malattia parodontale",
  "panleucopenia felina",
];

const RECENT_QUERIES_KEY = "vb_recent_queries_v1";
const TRIAGE_FEEDBACK_KEY = "vb_triage_feedback_v1";
const TRIAGE_FEEDBACK_DRAFT_KEY = "vb_triage_feedback_draft_v2";
const TRIAGE_FEEDBACK_MAX = 1500;
const TRIAGE_FEEDBACK_API_PATH = "/api/triage-feedback";
const TRIAGE_FEEDBACK_API = buildApiUrl(TRIAGE_FEEDBACK_API_PATH);
const TRIAGE_FEEDBACK_DRAFT_FIELDS = Object.freeze([
  "triageFbVet",
  "triageFbCaseId",
  "triageFbOutcome",
  "triageFbUrgency",
  "triageFbIssueType",
  "triageFbQuestionReason",
  "triageFbFinalDx",
  "triageFbExpectedDx",
  "triageFbQuestionText",
  "triageFbNotes",
]);
const TRIAGE_FEEDBACK_DEFAULTS = Object.freeze({
  triageFbOutcome: "non_valutato",
  triageFbUrgency: "non_specificata",
  triageFbIssueType: "errore_informazione",
  triageFbQuestionReason: "non_pertinente",
});
const TRIAGE_FEEDBACK_QUESTION_ISSUES = new Set(["domanda_sbagliata", "ordine_domande"]);
const TRIAGE_PATIENTS_API_PATH = "/api/patients";
const TRIAGE_CASES_API_PATH = "/api/patient-cases";
const TRIAGE_DUE_CASES_API_PATH = "/api/patient-cases/due";
const TRIAGE_PATIENTS_API = buildApiUrl(TRIAGE_PATIENTS_API_PATH);
const TRIAGE_CASES_API = buildApiUrl(TRIAGE_CASES_API_PATH);
const TRIAGE_DUE_CASES_API = buildApiUrl(TRIAGE_DUE_CASES_API_PATH);
const TRIAGE_CLOSURES_API_PATH = "/api/case-closures";
const TRIAGE_CLOSURES_API = buildApiUrl(TRIAGE_CLOSURES_API_PATH);
const TRIAGE_CLOSURES_LOCAL_KEY = "vb_triage_closures_v1";
const TRIAGE_ACTIVE_PATIENT_KEY = "vb_triage_active_patient_id_v1";
const TRIAGE_ACTIVE_CASE_KEY = "vb_triage_active_case_id_v1";
const TRIAGE_PATIENTS_LOCAL_KEY = "vb_triage_patients_v1";
const TRIAGE_CASES_LOCAL_KEY = "vb_triage_cases_v1";
const TRIAGE_DEFAULT_REMINDER_DAYS = 7;
const TRIAGE_CASE_SYNC_DEBOUNCE_MS = 1200;
const TRIAGE_DASHBOARD_REFRESH_MS = 90_000;
const TRIAGE_LOCAL_PATIENTS_MAX = 5000;
const TRIAGE_LOCAL_CASES_MAX = 20000;
let triageFeedbackServerOnline = null;

function loadRecentQueries() {
  try {
    const raw = localStorage.getItem(RECENT_QUERIES_KEY);
    const arr = JSON.parse(raw || "[]");
    if (!Array.isArray(arr)) return [];
    return arr.map((x) => (x ?? "").toString()).filter(Boolean).slice(0, 12);
  } catch {
    return [];
  }
}

function saveRecentQueries(list) {
  try {
    localStorage.setItem(RECENT_QUERIES_KEY, JSON.stringify(list.slice(0, 12)));
  } catch {
    // ignore
  }
}

function rememberQuery(q) {
  const s = (q ?? "").toString().trim();
  if (!s) return;
  const cur = loadRecentQueries();
  const next = [s, ...cur.filter((x) => x.toLowerCase() !== s.toLowerCase())];
  saveRecentQueries(next);
}

function nowIsoString() {
  return new Date().toISOString();
}

function generateTriageCaseId() {
  const d = new Date();
  const p2 = (n) => `${n}`.padStart(2, "0");
  return `TRIAGE-${d.getFullYear()}${p2(d.getMonth() + 1)}${p2(d.getDate())}-${p2(d.getHours())}${p2(d.getMinutes())}${p2(
    d.getSeconds()
  )}`;
}

function generatePatientId() {
  return `pat-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;
}

function parseIsoDate(value) {
  const text = (value ?? "").toString().trim();
  if (!text) return null;
  const dt = new Date(text);
  return Number.isNaN(dt.getTime()) ? null : dt;
}

function isoPlusDaysClient(baseIso, days) {
  const base = parseIsoDate(baseIso) || new Date();
  const out = new Date(base.getTime());
  out.setUTCDate(out.getUTCDate() + Math.max(0, Number(days) || 0));
  return out.toISOString();
}

function localStoreEnabled() {
  return true;
}

function loadLocalJsonArray(key) {
  if (!localStoreEnabled()) return [];
  try {
    const raw = localStorage.getItem(key);
    const arr = JSON.parse(raw || "[]");
    return Array.isArray(arr) ? arr : [];
  } catch {
    return [];
  }
}

function saveLocalJsonArray(key, items, maxRecords = 5000) {
  if (!localStoreEnabled()) return false;
  const safe = Array.isArray(items) ? items.slice(-Math.max(1, maxRecords)) : [];
  try {
    localStorage.setItem(key, JSON.stringify(safe));
    return true;
  } catch {
    return false;
  }
}

function sortByRecentIso(items) {
  return [...(items ?? [])].sort((a, b) => {
    const left = (a?.updated_at ?? a?.created_at ?? "").toString();
    const right = (b?.updated_at ?? b?.created_at ?? "").toString();
    return right.localeCompare(left);
  });
}

function loadPatientsLocal() {
  return loadLocalJsonArray(TRIAGE_PATIENTS_LOCAL_KEY);
}

function savePatientsLocal(items) {
  return saveLocalJsonArray(TRIAGE_PATIENTS_LOCAL_KEY, items, TRIAGE_LOCAL_PATIENTS_MAX);
}

function loadCasesLocal() {
  return loadLocalJsonArray(TRIAGE_CASES_LOCAL_KEY);
}

function saveCasesLocal(items) {
  return saveLocalJsonArray(TRIAGE_CASES_LOCAL_KEY, items, TRIAGE_LOCAL_CASES_MAX);
}

function mergePatientRecordLocal(patientPayload) {
  const now = nowIsoString();
  const pid = (patientPayload?.patient_id ?? "").toString().trim() || generatePatientId();
  const items = loadPatientsLocal();
  const idx = items.findIndex((item) => (item?.patient_id ?? "").toString().trim() === pid);
  const prev = idx >= 0 ? items[idx] || {} : {};
  const next = {
    ...prev,
    ...patientPayload,
    patient_id: pid,
    created_at: prev.created_at || now,
    updated_at: now,
  };
  if (idx >= 0) items[idx] = next;
  else items.push(next);
  if (!savePatientsLocal(sortByRecentIso(items))) {
    throw new Error("Spazio locale non disponibile: il paziente non è stato salvato sul dispositivo.");
  }
  return next;
}

function replacePatientsLocal(items) {
  if (!Array.isArray(items) || !items.length) return;
  const merged = loadPatientsLocal();
  const byId = new Map(merged.map((item) => [((item?.patient_id ?? "").toString().trim() || generatePatientId()), item]));
  for (const item of items) {
    const pid = (item?.patient_id ?? "").toString().trim();
    if (!pid) continue;
    byId.set(pid, item);
  }
  savePatientsLocal(sortByRecentIso([...byId.values()]));
}

function listPatientsLocal(limit = 5000) {
  const items = sortByRecentIso(loadPatientsLocal());
  return limit > 0 ? items.slice(0, limit) : items;
}

function mergeCaseRecordLocal(casePayload, nowIso = nowIsoString()) {
  const caseId = (casePayload?.case_id ?? "").toString().trim();
  if (!caseId) throw new Error("Campo 'case_id' obbligatorio.");
  const intervalDays = sanitizeReminderDays(casePayload?.feedback_interval_days, TRIAGE_DEFAULT_REMINDER_DAYS);
  const items = loadCasesLocal();
  const idx = items.findIndex((item) => (item?.case_id ?? "").toString().trim() === caseId);
  const prev = idx >= 0 ? items[idx] || {} : {};
  const next = {
    case_id: caseId,
    patient_id: (casePayload?.patient_id ?? prev.patient_id ?? "").toString().trim(),
    patient_name: (casePayload?.patient_name ?? prev.patient_name ?? "").toString(),
    veterinarian: (casePayload?.veterinarian ?? prev.veterinarian ?? "").toString(),
    triage_status: (casePayload?.triage_status ?? prev.triage_status ?? "active").toString(),
    feedback_interval_days: intervalDays,
    created_at: prev.created_at || nowIso,
    updated_at: nowIso,
    last_triage_at: nowIso,
    last_feedback_at: (casePayload?.last_feedback_at ?? prev.last_feedback_at ?? "").toString(),
    next_feedback_due_at: isoPlusDaysClient(casePayload?.last_feedback_at || nowIso, intervalDays),
    feedback_count: Number.isFinite(Number(prev.feedback_count)) ? Number(prev.feedback_count) : 0,
    last_top_diagnosis: (casePayload?.last_top_diagnosis ?? prev.last_top_diagnosis ?? "").toString(),
    top_candidates: Array.isArray(casePayload?.top_candidates)
      ? casePayload.top_candidates
      : Array.isArray(prev.top_candidates)
        ? prev.top_candidates
        : [],
    triage_snapshot:
      casePayload?.triage_snapshot && typeof casePayload.triage_snapshot === "object"
        ? casePayload.triage_snapshot
        : prev.triage_snapshot && typeof prev.triage_snapshot === "object"
          ? prev.triage_snapshot
          : {},
    notes: (casePayload?.notes ?? prev.notes ?? "").toString(),
  };
  // flag offline: persiste solo se richiesto dal payload (i merge da server, senza flag, lo azzerano)
  if (casePayload?.pending_sync === true) {
    next.pending_sync = true;
    next.sync_error = (casePayload?.sync_error ?? "").toString();
  }

  if (idx >= 0) items[idx] = next;
  else items.push(next);
  if (!saveCasesLocal(sortByRecentIso(items))) {
    throw new Error("Spazio locale non disponibile: il caso non è stato salvato sul dispositivo.");
  }
  return next;
}

function replaceCasesLocal(items) {
  if (!Array.isArray(items) || !items.length) return;
  const merged = loadCasesLocal();
  const byId = new Map(merged.map((item) => [((item?.case_id ?? "").toString().trim() || generateTriageCaseId()), item]));
  for (const item of items) {
    const caseId = (item?.case_id ?? "").toString().trim();
    if (!caseId) continue;
    byId.set(caseId, item);
  }
  saveCasesLocal(sortByRecentIso([...byId.values()]));
}

function listCasesLocal(patientId = "", limit = 500) {
  const pid = (patientId ?? "").toString().trim();
  let items = sortByRecentIso(loadCasesLocal());
  if (pid) items = items.filter((item) => (item?.patient_id ?? "").toString().trim() === pid);
  return limit > 0 ? items.slice(0, limit) : items;
}

function listDueCasesLocal(patientId = "", limit = 200) {
  const now = new Date();
  const items = listCasesLocal(patientId, 0).filter((item) => {
    const dueAt = parseIsoDate(item?.next_feedback_due_at);
    return dueAt && dueAt <= now;
  });
  return limit > 0 ? items.slice(0, limit) : items;
}

function markCaseFeedbackLocal(caseId, feedbackTime = nowIsoString()) {
  const cid = (caseId ?? "").toString().trim();
  if (!cid) return null;
  const items = loadCasesLocal();
  const idx = items.findIndex((item) => (item?.case_id ?? "").toString().trim() === cid);
  if (idx < 0) return null;
  const prev = items[idx] || {};
  const intervalDays = sanitizeReminderDays(prev.feedback_interval_days, TRIAGE_DEFAULT_REMINDER_DAYS);
  const next = {
    ...prev,
    last_feedback_at: feedbackTime,
    updated_at: feedbackTime,
    feedback_count: (Number.isFinite(Number(prev.feedback_count)) ? Number(prev.feedback_count) : 0) + 1,
    next_feedback_due_at: isoPlusDaysClient(feedbackTime, intervalDays),
  };
  items[idx] = next;
  if (!saveCasesLocal(sortByRecentIso(items))) return null;
  return next;
}

function loadTriageFeedbackItemsLocal() {
  try {
    const raw = localStorage.getItem(TRIAGE_FEEDBACK_KEY);
    const arr = JSON.parse(raw || "[]");
    return Array.isArray(arr) ? arr : [];
  } catch {
    return [];
  }
}

function saveTriageFeedbackItemsLocal(items) {
  const safe = Array.isArray(items) ? items.slice(-TRIAGE_FEEDBACK_MAX) : [];
  try {
    localStorage.setItem(TRIAGE_FEEDBACK_KEY, JSON.stringify(safe));
    return true;
  } catch {
    return false;
  }
}

function isQuestionRelatedIssueType(issueType) {
  return TRIAGE_FEEDBACK_QUESTION_ISSUES.has((issueType ?? "").toString().trim());
}

function loadTriageFeedbackDraft() {
  try {
    const raw = localStorage.getItem(TRIAGE_FEEDBACK_DRAFT_KEY);
    const draft = JSON.parse(raw || "{}");
    return draft && typeof draft === "object" ? draft : {};
  } catch {
    return {};
  }
}

function saveTriageFeedbackDraft() {
  try {
    const draft = {};
    for (const id of TRIAGE_FEEDBACK_DRAFT_FIELDS) {
      const el = $(id);
      if (!el) continue;
      draft[id] = (el.value ?? "").toString();
    }
    draft.updated_at = nowIsoString();
    localStorage.setItem(TRIAGE_FEEDBACK_DRAFT_KEY, JSON.stringify(draft));
  } catch {
    // ignore storage errors
  }
}

function clearTriageFeedbackDraft() {
  try {
    localStorage.removeItem(TRIAGE_FEEDBACK_DRAFT_KEY);
  } catch {
    // ignore storage errors
  }
}

function restoreTriageFeedbackDraft() {
  const draft = loadTriageFeedbackDraft();
  for (const id of TRIAGE_FEEDBACK_DRAFT_FIELDS) {
    const el = $(id);
    if (!el || !(id in draft)) continue;
    const draftValue = (draft[id] ?? "").toString();
    if (!draftValue.trim()) continue;

    if (id === "triageFbCaseId") {
      el.value = draftValue;
      continue;
    }

    const current = (el.value ?? "").toString();
    const defaultValue = TRIAGE_FEEDBACK_DEFAULTS[id] ?? "";
    const shouldApply = !current.trim() || current === defaultValue;
    if (!shouldApply) continue;

    el.value = draftValue;
  }
}

function readLocalValue(key) {
  try {
    return (localStorage.getItem(key) ?? "").toString();
  } catch {
    return "";
  }
}

function writeLocalValue(key, value) {
  try {
    if (value == null || value === "") localStorage.removeItem(key);
    else localStorage.setItem(key, String(value));
  } catch {
    // ignore
  }
}

function applyRuntimePresentation() {
  const datasetDisplay = $("datasetDisplay");
  if (datasetDisplay && DEFAULT_DATASET_LABEL) datasetDisplay.textContent = DEFAULT_DATASET_LABEL;

  if (APP_RUNTIME.mobileMode && runtimeGlobal.document?.body) {
    runtimeGlobal.document.body.dataset.mobileShell = "true";
  }

  if (APP_RUNTIME.hideExternalLinks) {
    const metaRight = runtimeGlobal.document?.querySelector?.(".meta-bar__right");
    if (metaRight) metaRight.hidden = true;
  }
}

async function registerAppServiceWorker() {
  if (!APP_RUNTIME.enableServiceWorker) return;
  const nav = runtimeGlobal.navigator;
  if (!nav || !("serviceWorker" in nav)) return;
  try {
    await nav.serviceWorker.register("./sw.js");
  } catch {
    // ignore service worker registration failures
  }
}

function safeNumber(value, fallback = 0) {
  const n = Number(value);
  return Number.isFinite(n) ? n : Number(fallback) || 0;
}

function clampNumber(value, minimum, maximum) {
  return Math.max(Number(minimum), Math.min(Number(maximum), Number(value)));
}

function sanitizeReminderDays(value, fallback = TRIAGE_DEFAULT_REMINDER_DAYS) {
  return Math.round(clampNumber(safeNumber(value, fallback), 1, 180));
}

function patientSpeciesLabel(species) {
  const s = (species ?? "").toString().toLowerCase();
  if (s === "dog") return "Cane";
  if (s === "cat") return "Gatto";
  return "Altro";
}

function formatIsoDateTime(isoText) {
  const raw = (isoText ?? "").toString().trim();
  if (!raw) return "-";
  const dt = new Date(raw);
  if (!Number.isFinite(dt.getTime())) return "-";
  return dt.toLocaleString("it-IT", {
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  });
}

function isCaseDue(caseItem) {
  const dueRaw = (caseItem?.next_feedback_due_at ?? "").toString().trim();
  if (!dueRaw) return false;
  const due = new Date(dueRaw);
  if (!Number.isFinite(due.getTime())) return false;
  return due.getTime() <= Date.now();
}

function setTriagePatientStatus(message, tone = "info") {
  const el = $("triagePatientStatus");
  if (!el) return;
  el.textContent = (message ?? "").toString().trim() || "-";
  el.dataset.tone = tone;
}

function openTriagePatientPanel(scroll = false) {
  const panel = $("triagePatientShell");
  if (!panel) return;
  panel.open = true;
  if (scroll) panel.scrollIntoView({ behavior: "smooth", block: "start" });
}

function showTriageSavePatientCard(visible) {
  const card = $("triageSavePatientCard");
  if (!card) return;
  card.hidden = !visible;
}

function openTriageFeedbackPanel(scroll = false) {
  const shell = $("triageFeedbackShell");
  if (shell) shell.open = true;
  const card = $("triageFeedbackCard");
  if (scroll && card) card.scrollIntoView({ behavior: "smooth", block: "start" });
}

function getPatientById(patientId) {
  const pid = (patientId ?? "").toString().trim();
  if (!pid) return null;
  return (state.patients ?? []).find((p) => (p?.patient_id ?? "").toString().trim() === pid) || null;
}

function getActivePatient() {
  return getPatientById(state.activePatientId);
}

function setActivePatientId(patientId, persist = true) {
  state.activePatientId = (patientId ?? "").toString().trim();
  if (persist) writeLocalValue(TRIAGE_ACTIVE_PATIENT_KEY, state.activePatientId);
}

function setActiveCaseId(caseId, persist = true) {
  state.activeCaseId = (caseId ?? "").toString().trim();
  if (persist) writeLocalValue(TRIAGE_ACTIVE_CASE_KEY, state.activeCaseId);
  const caseInput = $("triageFbCaseId");
  if (caseInput && state.activeCaseId) caseInput.value = state.activeCaseId;
}

function renderActivePatientInfo() {
  const hint = $("triageActivePatientHint");
  const summary = $("triagePatientActiveSummary");
  const patient = getActivePatient();
  const base = patient
    ? `${patient.name} (${patientSpeciesLabel(patient.species)}${patient.breed ? `, ${patient.breed}` : ""})`
    : "Nessun paziente selezionato";
  if (hint) {
    hint.textContent = patient
      ? `Paziente attivo: ${base}. Specie, età, sesso, razza e peso sono riportati nel triage.`
      : "Nessun paziente selezionato: il triage non verrà associato a una scheda.";
  }
  if (summary) summary.textContent = patient ? base : "Nessun paziente selezionato";
}

function renderPatientSelect() {
  const select = $("triagePatientSelect");
  if (!select) return;

  const patients = Array.isArray(state.patients) ? state.patients : [];
  select.innerHTML = "";
  const noneOpt = document.createElement("option");
  noneOpt.value = "";
  noneOpt.textContent = "Nessun paziente selezionato";
  select.appendChild(noneOpt);

  for (const p of patients) {
    const opt = document.createElement("option");
    opt.value = (p?.patient_id ?? "").toString();
    const parts = [p?.name || "Senza nome", patientSpeciesLabel(p?.species)];
    if (p?.breed) parts.push(p.breed);
    opt.textContent = parts.filter(Boolean).join(" | ");
    select.appendChild(opt);
  }
  select.value = state.activePatientId || "";
  renderActivePatientInfo();
}

function sexValueForPatientForm(sexFromServer) {
  const s = (sexFromServer ?? "").toString().trim().toLowerCase();
  if (!s) return "";
  const known = ["male_intact", "male_neutered", "female_intact", "female_spayed", "male", "female"];
  if (known.includes(s)) return s;
  const labelToValue = {
    "maschio intero": "male_intact",
    "maschio castrato": "male_neutered",
    "femmina intera": "female_intact",
    "femmina sterilizzata": "female_spayed",
    "maschio": "male",
    "femmina": "female",
  };
  return labelToValue[s] || "";
}

function ageValueForPatientForm(ageFromServer) {
  const a = (ageFromServer ?? "").toString().trim().toLowerCase();
  if (!a) return "";
  const known = ["young", "adult", "senior"];
  if (known.includes(a)) return a;
  const labelToValue = {
    "giovane": "young",
    "adulto": "adult",
    "senior": "senior",
    "tutte": "",
  };
  return labelToValue[a] || "";
}

function triageSizeFromWeight(weightKg) {
  const kg = Number(String(weightKg ?? "").replace(",", "."));
  if (!Number.isFinite(kg) || kg <= 0) return "all";
  if (kg < 5) return "toy";
  if (kg < 10) return "small";
  if (kg < 25) return "medium";
  if (kg < 45) return "large";
  return "giant";
}

function syncPatientToTriageSignalment(patient) {
  if (!patient) return;
  const species = (patient.species ?? "").toString().toLowerCase();
  const age = ageValueForPatientForm(patient.age);
  const sex = sexValueForPatientForm(patient.sex);
  if ($("triageSpecies")) $("triageSpecies").value = ["dog", "cat"].includes(species) ? species : "all";
  if ($("triageAge")) $("triageAge").value = age || "all";
  if ($("triageSex")) $("triageSex").value = sex || "all";
  if ($("triageBreed")) $("triageBreed").value = (patient.breed ?? "").toString();
  if ($("triageWeight")) $("triageWeight").value = (patient.weight_kg ?? "").toString();
  if ($("triageSize")) $("triageSize").value = triageSizeFromWeight(patient.weight_kg);
}

function populatePatientForm(patient) {
  const p = patient || {};
  if ($("triagePatientName")) $("triagePatientName").value = (p.name ?? "").toString();
  if ($("triagePatientOwner")) $("triagePatientOwner").value = (p.owner_name ?? "").toString();
  if ($("triagePatientSpecies")) $("triagePatientSpecies").value = (p.species ?? "dog").toString() || "dog";
  if ($("triagePatientBreed")) $("triagePatientBreed").value = (p.breed ?? "").toString();
  if ($("triagePatientSex")) $("triagePatientSex").value = sexValueForPatientForm(p.sex);
  if ($("triagePatientAge")) $("triagePatientAge").value = ageValueForPatientForm(p.age);
  if ($("triagePatientWeight")) $("triagePatientWeight").value = (p.weight_kg ?? "").toString();
  if ($("triagePatientReminderDays"))
    $("triagePatientReminderDays").value = String(
      sanitizeReminderDays(p.default_feedback_interval_days, TRIAGE_DEFAULT_REMINDER_DAYS)
    );
  if ($("triagePatientNotes")) $("triagePatientNotes").value = (p.notes ?? "").toString();
}

function clearPatientForm() {
  if ($("triagePatientName")) $("triagePatientName").value = "";
  if ($("triagePatientOwner")) $("triagePatientOwner").value = "";
  if ($("triagePatientSpecies")) $("triagePatientSpecies").value = "dog";
  if ($("triagePatientBreed")) $("triagePatientBreed").value = "";
  if ($("triagePatientSex")) $("triagePatientSex").value = "";
  if ($("triagePatientAge")) $("triagePatientAge").value = "";
  if ($("triagePatientWeight")) $("triagePatientWeight").value = "";
  if ($("triagePatientReminderDays")) $("triagePatientReminderDays").value = String(TRIAGE_DEFAULT_REMINDER_DAYS);
  if ($("triagePatientNotes")) $("triagePatientNotes").value = "";
}

function syncSegnalamentoToPatientForm() {
  const species = $("triageSpecies")?.value;
  const age = $("triageAge")?.value;
  const sex = $("triageSex")?.value;
  if (species && species !== "all" && $("triagePatientSpecies")) $("triagePatientSpecies").value = species;
  if (age && age !== "all") {
    if ($("triagePatientAge")) $("triagePatientAge").value = age;
  }
  if (sex && sex !== "all") {
    if ($("triagePatientSex")) $("triagePatientSex").value = sex;
  }
}

function collectPatientForm(selectedPatientId = "") {
  return {
    patient_id: (selectedPatientId ?? "").toString().trim(),
    name: ($("triagePatientName")?.value ?? "").trim(),
    owner_name: ($("triagePatientOwner")?.value ?? "").trim(),
    species: ($("triagePatientSpecies")?.value ?? "other").trim().toLowerCase(),
    breed: ($("triagePatientBreed")?.value ?? "").trim(),
    sex: ($("triagePatientSex")?.value ?? "").trim(),
    age: ($("triagePatientAge")?.value ?? "").trim(),
    weight_kg: ($("triagePatientWeight")?.value ?? "").trim(),
    notes: ($("triagePatientNotes")?.value ?? "").trim(),
    default_feedback_interval_days: sanitizeReminderDays($("triagePatientReminderDays")?.value, TRIAGE_DEFAULT_REMINDER_DAYS),
  };
}

async function fetchPatientsFromServer(opts = {}) {
  const limit = Number(opts.limit ?? 5000);
  if (!APP_RUNTIME.useServerApi) {
    return listPatientsLocal(limit);
  }
  const qs = new URLSearchParams();
  if (limit > 0) qs.set("limit", String(Math.floor(limit)));
  const url = `${TRIAGE_PATIENTS_API}${qs.toString() ? `?${qs.toString()}` : ""}`;
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const payload = await res.json();
    const items = Array.isArray(payload?.items) ? payload.items : [];
    replacePatientsLocal(items);
    return items;
  } catch (err) {
    const fallback = listPatientsLocal(limit);
    if (fallback.length) return fallback;
    throw err;
  }
}

async function upsertPatientOnServer(patientPayload) {
  if (!APP_RUNTIME.useServerApi) {
    return mergePatientRecordLocal(patientPayload);
  }
  try {
    const res = await fetch(TRIAGE_PATIENTS_API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(patientPayload),
    });
    if (!res.ok) {
      let msg = `HTTP ${res.status}`;
      try {
        const data = await res.json();
        if (data?.error) msg = data.error;
      } catch {
        // ignore
      }
      const e = new Error(msg);
      e.serverError = true;
      throw e;
    }
    const payload = await res.json();
    const item = payload?.item || null;
    if (item) {
      try {
        mergePatientRecordLocal(item);
      } catch (storageErr) {
        console.warn("Paziente salvato sul server, ma non nella cache locale:", storageErr?.message || storageErr);
      }
    }
    return item;
  } catch (err) {
    // NON mascherare il fallimento: distingui errore server (app) da rete (offline)
    // e marca il record locale come non sincronizzato.
    if (err && err.serverError) {
      console.error("Salvataggio paziente NON riuscito sul server:", err.message);
    } else {
      console.warn("Server non raggiungibile: paziente salvato solo in locale (offline).", err && err.message);
    }
    const local = mergePatientRecordLocal({ ...patientPayload, pending_sync: true, sync_error: (err && err.message) || "errore sconosciuto" });
    return local;
  }
}

async function fetchPatientCasesFromServer(patientId, opts = {}) {
  const pid = (patientId ?? "").toString().trim();
  if (!pid) return [];
  const limit = Number(opts.limit ?? 500);
  if (!APP_RUNTIME.useServerApi) {
    return listCasesLocal(pid, limit);
  }
  const qs = new URLSearchParams();
  qs.set("patient_id", pid);
  if (limit > 0) qs.set("limit", String(Math.floor(limit)));
  const url = `${TRIAGE_CASES_API}?${qs.toString()}`;
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const payload = await res.json();
    const items = Array.isArray(payload?.items) ? payload.items : [];
    replaceCasesLocal(items);
    return items;
  } catch (err) {
    const fallback = listCasesLocal(pid, limit);
    if (fallback.length) return fallback;
    throw err;
  }
}

async function fetchDueCasesFromServer(patientId, opts = {}) {
  const pid = (patientId ?? "").toString().trim();
  if (!pid) return [];
  const limit = Number(opts.limit ?? 200);
  if (!APP_RUNTIME.useServerApi) {
    return listDueCasesLocal(pid, limit);
  }
  const qs = new URLSearchParams();
  qs.set("patient_id", pid);
  if (limit > 0) qs.set("limit", String(Math.floor(limit)));
  const url = `${TRIAGE_DUE_CASES_API}?${qs.toString()}`;
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const payload = await res.json();
    const items = Array.isArray(payload?.items) ? payload.items : [];
    replaceCasesLocal(items);
    return items;
  } catch (err) {
    const fallback = listDueCasesLocal(pid, limit);
    if (fallback.length) return fallback;
    throw err;
  }
}

async function upsertPatientCaseOnServer(casePayload) {
  if (!APP_RUNTIME.useServerApi) {
    return mergeCaseRecordLocal(casePayload);
  }
  try {
    const res = await fetch(TRIAGE_CASES_API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(casePayload),
    });
    if (!res.ok) {
      let msg = `HTTP ${res.status}`;
      try {
        const data = await res.json();
        if (data?.error) msg = data.error;
      } catch {
        // ignore
      }
      const e = new Error(msg);
      e.serverError = true;
      throw e;
    }
    const payload = await res.json();
    const item = payload?.item || null;
    if (item) {
      try {
        mergeCaseRecordLocal(item, item.updated_at || nowIsoString());
      } catch (storageErr) {
        console.warn("Caso salvato sul server, ma non nella cache locale:", storageErr?.message || storageErr);
      }
    }
    return item;
  } catch (err) {
    // NON mascherare il fallimento: distingui errore server (app) da rete (offline)
    // e marca il caso locale come non sincronizzato.
    if (err && err.serverError) {
      console.error("Salvataggio caso NON riuscito sul server:", err.message);
    } else {
      console.warn("Server non raggiungibile: caso salvato solo in locale (offline).", err && err.message);
    }
    return mergeCaseRecordLocal({ ...casePayload, pending_sync: true, sync_error: (err && err.message) || "errore sconosciuto" });
  }
}

function renderPatientDashboard() {
  const list = $("triageDashboardList");
  const dueBadge = $("triageDashboardDueCount");
  if (!list) return;

  const patient = getActivePatient();
  const cases = Array.isArray(state.patientCases) ? state.patientCases : [];
  const dueSet = new Set((state.duePatientCases ?? []).map((c) => (c?.case_id ?? "").toString()));
  const dueCount = dueSet.size;
  if (dueBadge) dueBadge.textContent = `${dueCount} in scadenza`;

  if (!patient) {
    list.innerHTML =
      `<div class="empty"><div class="empty__title">Seleziona un paziente</div><div class="empty__text">Senza paziente attivo non posso mostrare la dashboard personale.</div></div>`;
    return;
  }
  if (!cases.length) {
    list.innerHTML =
      `<div class="empty"><div class="empty__title">Nessun caso</div><div class="empty__text">Avvia un triage per creare il primo caso di ${escapeHtml(patient.name || "questo paziente")}.</div></div>`;
    return;
  }

  const rows = [];
  for (const item of cases) {
    const caseId = (item?.case_id ?? "").toString();
    const due = dueSet.has(caseId) || isCaseDue(item);
    const active = caseId && caseId === state.activeCaseId;
    const topDx = (item?.last_top_diagnosis ?? "").toString().trim();
    const updated = formatIsoDateTime(item?.updated_at);
    const dueAt = formatIsoDateTime(item?.next_feedback_due_at);
    const dueBadgeText = due ? "Feedback dovuto" : `Prossimo feedback: ${dueAt}`;
    rows.push(
      `<article class="triage-dashboard-item${due ? " triage-dashboard-item--due" : ""}">
        <div class="triage-dashboard-item__head">
          <div class="triage-dashboard-item__case">${escapeHtml(caseId || "Senza ID")}${active ? " (attivo)" : ""}</div>
          <span class="badge">${escapeHtml(dueBadgeText)}</span>
        </div>
        <div class="triage-dashboard-item__meta">Ultimo aggiornamento: ${escapeHtml(updated)}${topDx ? `<br>Diagnosi proposta: <strong>${escapeHtml(topDx)}</strong>` : ""}</div>
        <div class="triage-dashboard-item__actions">
          <button class="btn" type="button" data-dashboard-action="activate" data-case-id="${escapeHtml(caseId)}">Seleziona caso</button>
          <button class="btn btn--primary" type="button" data-dashboard-action="feedback" data-case-id="${escapeHtml(caseId)}">Richiedi feedback</button>
        </div>
      </article>`
    );
  }
  list.innerHTML = rows.join("");
}

function findCaseById(caseId) {
  const cid = (caseId ?? "").toString().trim();
  if (!cid) return null;
  return (state.patientCases ?? []).find((c) => (c?.case_id ?? "").toString().trim() === cid) || null;
}

function prefillFeedbackFromCase(caseItem, scrollIntoView = true) {
  if (!caseItem) return;
  const caseId = (caseItem.case_id ?? "").toString().trim();
  if (caseId) setActiveCaseId(caseId, true);
  ensureTriageFeedbackCaseId(false);
  if ($("triageFbIssueType")) $("triageFbIssueType").value = "altro";

  const topDx = (caseItem.last_top_diagnosis ?? "").toString().trim();
  if (topDx && $("triageFbExpectedDx") && !$("triageFbExpectedDx").value.trim()) {
    $("triageFbExpectedDx").value = topDx;
  }
  const firstCandidate = Array.isArray(caseItem.top_candidates) ? caseItem.top_candidates[0] : null;
  const entryName = firstCandidate?.name || topDx || "";
  if (entryName) setFeedbackContext(entryName, "Follow-up caso");
  const notes = $("triageFbNotes");
  if (notes && !notes.value.trim()) {
    notes.value = `Follow-up caso ${caseId}. Verifica se la diagnosi proposta (${topDx || "N/D"}) era corretta e indica outcome reale.`;
  }
  updateTriageFeedbackFlow({ persistDraft: true });
  if (scrollIntoView) {
    switchToTriageTabIfHidden();
    openTriageFeedbackPanel(true);
  }
  setTriageFeedbackStatus(`Follow-up pronto per il caso ${caseId}.`, "warn");
}

function handleDashboardAction(action, caseId) {
  const item = findCaseById(caseId);
  if (!item) return;
  if (action === "activate") {
    setActiveCaseId(caseId, true);
    ensureTriageFeedbackCaseId(false);
    renderPatientDashboard();
    setTriageFeedbackStatus(`Caso ${caseId} selezionato.`, "info");
    return;
  }
  if (action === "feedback") {
    prefillFeedbackFromCase(item, true);
  }
}

async function refreshPatientCases(opts = {}) {
  const silent = opts.silent === true;
  const patient = getActivePatient();
  if (!patient) {
    state.patientCases = [];
    state.duePatientCases = [];
    renderPatientDashboard();
    renderActivePatientInfo();
    return;
  }

  try {
    const [cases, due] = await Promise.all([
      fetchPatientCasesFromServer(patient.patient_id, { limit: 500 }),
      fetchDueCasesFromServer(patient.patient_id, { limit: 200 }),
    ]);
    state.patientCases = Array.isArray(cases) ? cases : [];
    state.duePatientCases = Array.isArray(due) ? due : [];

    const rememberedCase = state.activeCaseId || readLocalValue(TRIAGE_ACTIVE_CASE_KEY);
    if (rememberedCase && !findCaseById(rememberedCase)) {
      setActiveCaseId("", true);
    }
    if (!state.activeCaseId && state.patientCases.length) {
      const firstCaseId = (state.patientCases[0]?.case_id ?? "").toString().trim();
      if (firstCaseId) setActiveCaseId(firstCaseId, true);
    }
    ensureTriageFeedbackCaseId(false);
    renderPatientDashboard();
    renderActivePatientInfo();

    if (!silent && state.duePatientCases.length > 0) {
      setTriagePatientStatus(`Sono presenti ${state.duePatientCases.length} follow-up in scadenza.`, "warn");
    }
  } catch (err) {
    renderPatientDashboard();
    if (!silent) {
      setTriagePatientStatus(`Errore caricamento dashboard: ${err?.message || err}`, "warn");
    }
  }
}

async function refreshPatientsAndDashboard(opts = {}) {
  const silent = opts.silent === true;
  const syncForm = opts.syncForm === true;
  try {
    const patients = await fetchPatientsFromServer({ limit: 5000 });
    state.patients = Array.isArray(patients) ? patients : [];

    let desired = (state.activePatientId || readLocalValue(TRIAGE_ACTIVE_PATIENT_KEY) || "").trim();
    if (desired && !getPatientById(desired)) desired = "";
    setActivePatientId(desired, true);

    renderPatientSelect();
    if (syncForm) {
      const patient = getActivePatient();
      if (patient) {
        populatePatientForm(patient);
        syncPatientToTriageSignalment(patient);
      } else {
        clearPatientForm();
      }
    }
    await refreshPatientCases({ silent: true });
    if (!silent) setTriagePatientStatus("Pazienti e dashboard aggiornati.", "success");
  } catch (err) {
    if (!silent) setTriagePatientStatus(`Errore caricamento pazienti: ${err?.message || err}`, "warn");
  }
}

function ensurePatientSelectedForTriage() {
  const patient = getActivePatient();
  if (patient) return true;
  openTriagePatientPanel(true);
  setTriagePatientStatus("Seleziona o crea un paziente prima di avviare il triage.", "warn");
  return false;
}

function currentPatientReminderDays() {
  const fromField = sanitizeReminderDays($("triagePatientReminderDays")?.value, TRIAGE_DEFAULT_REMINDER_DAYS);
  const patient = getActivePatient();
  return sanitizeReminderDays(patient?.default_feedback_interval_days, fromField);
}

function buildCurrentCasePayload(reason = "update", override = {}) {
  const patient = getActivePatient();
  if (!patient) return null;
  const caseId = (override.caseId ?? state.activeCaseId ?? ensureTriageFeedbackCaseId(false)).toString().trim();
  if (!caseId) return null;
  const topCandidates = override.topCandidates || getTopCandidatesSnapshot(5);
  return {
    case_id: caseId,
    patient_id: patient.patient_id,
    patient_name: patient.name || "",
    veterinarian: ($("triageFbVet")?.value ?? "").trim(),
    triage_status: reason,
    feedback_interval_days: currentPatientReminderDays(),
    last_top_diagnosis: topCandidates?.[0]?.name || "",
    top_candidates: Array.isArray(topCandidates) ? topCandidates : [],
    triage_snapshot: override.snapshot || collectTriageSnapshot(),
    notes: `Auto-sync triage (${reason})`,
  };
}

async function persistCurrentTriageCase(reason = "update", override = {}) {
  const payload = buildCurrentCasePayload(reason, override);
  if (!payload) return null;
  try {
    const item = await upsertPatientCaseOnServer(payload);
    if (item?.case_id && state.activePatientId === payload.patient_id) {
      setActiveCaseId(item.case_id, true);
      if (item.pending_sync) {
        const current = Array.isArray(state.patientCases) ? state.patientCases : [];
        const idx = current.findIndex((entry) => entry?.case_id === item.case_id);
        if (idx >= 0) current[idx] = item;
        else current.unshift(item);
        state.patientCases = current;
        renderPatientDashboard();
        setTriagePatientStatus("Caso salvato solo sul dispositivo: sincronizzazione in attesa.", "warn");
      } else {
        await refreshPatientCases({ silent: true });
      }
    }
    return item;
  } catch (err) {
    setTriagePatientStatus(`Sync caso fallita: ${err?.message || err}`, "warn");
    return null;
  }
}

function scheduleCurrentTriageCaseSync(reason = "update") {
  if (!state.interactive?.active) return;
  if (state.caseSyncTimer) {
    clearTimeout(state.caseSyncTimer);
    state.caseSyncTimer = null;
  }
  state.caseSyncTimer = setTimeout(() => {
    state.caseSyncTimer = null;
    void persistCurrentTriageCase(reason);
  }, TRIAGE_CASE_SYNC_DEBOUNCE_MS);
}

function stopDashboardAutoRefresh() {
  if (state.dashboardRefreshTimer) {
    clearInterval(state.dashboardRefreshTimer);
    state.dashboardRefreshTimer = null;
  }
}

function startDashboardAutoRefresh() {
  stopDashboardAutoRefresh();
  state.dashboardRefreshTimer = setInterval(() => {
    void (async () => {
      // flush dei record offline PRIMA del download: evita che il fetch dal server
      // sovrascriva i record locali ancora in attesa di sincronizzazione
      await flushPendingSyncRecords();
      await refreshPatientCases({ silent: true });
    })();
  }, TRIAGE_DASHBOARD_REFRESH_MS);
}

// ─── Coda offline → server: ritento dei record marcati pending_sync ─────────

function clearPatientPendingSyncLocal(patientId) {
  const pid = (patientId ?? "").toString().trim();
  if (!pid) return;
  const items = loadPatientsLocal();
  const idx = items.findIndex((item) => (item?.patient_id ?? "").toString().trim() === pid);
  if (idx < 0) return;
  const next = { ...items[idx] };
  delete next.pending_sync;
  delete next.sync_error;
  items[idx] = next;
  savePatientsLocal(items);
}

function clearCasePendingSyncLocal(caseId) {
  const cid = (caseId ?? "").toString().trim();
  if (!cid) return;
  const items = loadCasesLocal();
  const idx = items.findIndex((item) => (item?.case_id ?? "").toString().trim() === cid);
  if (idx < 0) return;
  const next = { ...items[idx] };
  delete next.pending_sync;
  delete next.sync_error;
  items[idx] = next;
  saveCasesLocal(items);
}

async function flushPendingClosuresLocal() {
  let items;
  try {
    items = JSON.parse(localStorage.getItem(TRIAGE_CLOSURES_LOCAL_KEY) || "[]");
  } catch {
    return;
  }
  if (!Array.isArray(items)) return;
  let changed = false;
  for (let i = 0; i < items.length; i++) {
    const rec = items[i];
    if (!rec || rec.pending_sync !== true) continue;
    const { pending_sync, sync_error, _local_saved_at, ...payload } = rec;
    try {
      const res = await fetch(TRIAGE_CLOSURES_API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) continue; // errore applicativo: si ritenta al prossimo trigger
      items[i] = { ...payload, _local_saved_at, synced_at: nowIsoString() };
      changed = true;
    } catch {
      // rete assente: si ritenta al prossimo trigger
    }
  }
  if (changed) {
    try {
      localStorage.setItem(TRIAGE_CLOSURES_LOCAL_KEY, JSON.stringify(items.slice(-2000)));
    } catch {
      // ignore storage errors
    }
  }
}

let pendingSyncFlushInFlight = false;

async function flushPendingSyncRecords() {
  if (!APP_RUNTIME.useServerApi) return;
  if (typeof navigator !== "undefined" && navigator.onLine === false) return;
  if (pendingSyncFlushInFlight) return;
  pendingSyncFlushInFlight = true;
  try {
    for (const record of loadPatientsLocal().filter((item) => item?.pending_sync === true)) {
      const { pending_sync, sync_error, ...payload } = record;
      const saved = await upsertPatientOnServer(payload);
      // in caso di fallimento l'upsert ri-marca pending_sync: niente retry-loop, basta il prossimo trigger
      if (saved && saved.pending_sync !== true) clearPatientPendingSyncLocal(record.patient_id);
    }
    for (const record of loadCasesLocal().filter((item) => item?.pending_sync === true)) {
      const { pending_sync, sync_error, ...payload } = record;
      const saved = await upsertPatientCaseOnServer(payload);
      if (saved && saved.pending_sync !== true) clearCasePendingSyncLocal(record.case_id);
    }
    await flushPendingClosuresLocal();
  } catch {
    // mai bloccare l'app per la sync: si ritenta al prossimo trigger
  } finally {
    pendingSyncFlushInFlight = false;
  }
}

async function fetchTriageFeedbackFromServer(opts = {}) {
  const limit = Number(opts.limit ?? 0);
  const includePretty = opts.pretty === true;
  if (!APP_RUNTIME.useServerApi) {
    const items = loadTriageFeedbackItemsLocal();
    const sliced = limit > 0 ? items.slice(-limit) : items;
    return { items: sliced, total: items.length };
  }
  const qs = new URLSearchParams();
  if (limit > 0) qs.set("limit", String(Math.floor(limit)));
  if (includePretty) qs.set("pretty", "1");
  const url = `${TRIAGE_FEEDBACK_API}${qs.toString() ? `?${qs.toString()}` : ""}`;

  const res = await fetch(url, { cache: "no-store" });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const payload = await res.json();
  const items = Array.isArray(payload) ? payload : Array.isArray(payload?.items) ? payload.items : [];
  const total = Number.isFinite(Number(payload?.total)) ? Number(payload.total) : items.length;
  return { items, total };
}

async function postTriageFeedbackToServer(record) {
  if (!APP_RUNTIME.useServerApi) {
    return { ok: false, offline: true };
  }
  const res = await fetch(TRIAGE_FEEDBACK_API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(record),
  });
  if (!res.ok) {
    let msg = `HTTP ${res.status}`;
    try {
      const data = await res.json();
      if (data?.error) msg = data.error;
    } catch {
      // ignore
    }
    throw new Error(msg);
  }
  return res.json();
}

function setTriageFeedbackStatus(message, tone = "info") {
  const el = $("triageFeedbackStatus");
  if (!el) return;
  el.textContent = (message ?? "").toString().trim() || "-";
  el.dataset.tone = tone;
}

async function refreshTriageFeedbackCounter() {
  const el = $("triageFeedbackCount");
  if (!el) return;
  const localTotal = loadTriageFeedbackItemsLocal().length;
  if (!APP_RUNTIME.useServerApi) {
    triageFeedbackServerOnline = false;
    el.textContent = `${localTotal} salvati`;
    return;
  }
  let total = localTotal;
  try {
    const remote = await fetchTriageFeedbackFromServer({ limit: 1 });
    total = Number.isFinite(remote?.total) ? remote.total : localTotal;
    triageFeedbackServerOnline = true;
  } catch {
    triageFeedbackServerOnline = false;
  }
  el.textContent = `${total} salvati`;
}

function ensureTriageFeedbackCaseId(forceNew = false) {
  const input = $("triageFbCaseId");
  if (!input) return "";
  const current = input.value.trim();
  const active = (state.activeCaseId ?? "").toString().trim();
  if (forceNew) {
    const next = generateTriageCaseId();
    input.value = next;
    setActiveCaseId(next, true);
    return next;
  }
  if (current) {
    setActiveCaseId(current, true);
    return current;
  }
  if (active) {
    input.value = active;
    return active;
  }
  const generated = generateTriageCaseId();
  input.value = generated;
  setActiveCaseId(generated, true);
  return generated;
}

function resetTriageFeedbackForm(opts = {}) {
  const keepVet = opts.keepVet !== false;
  const keepCaseId = opts.keepCaseId !== false;
  const keepContext = opts.keepContext === true;
  const refreshFlow = opts.refreshFlow !== false;
  const vetInput = $("triageFbVet");
  const caseInput = $("triageFbCaseId");
  const keepVetValue = keepVet ? (vetInput?.value ?? "") : "";
  const keepCaseValue = keepCaseId ? (caseInput?.value ?? "") : "";
  const entryInput = $("triageFbEntryName");
  const sectionInput = $("triageFbSectionName");
  const keepEntryValue = keepContext ? (entryInput?.value ?? "") : "";
  const keepSectionValue = keepContext ? (sectionInput?.value ?? "") : "";

  if (vetInput) vetInput.value = keepVetValue;
  if (caseInput) caseInput.value = keepCaseValue;
  if (entryInput) entryInput.value = keepEntryValue;
  if (sectionInput) sectionInput.value = keepSectionValue;
  if ($("triageFbOutcome")) $("triageFbOutcome").value = "non_valutato";
  if ($("triageFbUrgency")) $("triageFbUrgency").value = "non_specificata";
  if ($("triageFbIssueType")) $("triageFbIssueType").value = "errore_informazione";
  if ($("triageFbQuestionReason")) $("triageFbQuestionReason").value = "non_pertinente";
  if ($("triageFbFinalDx")) $("triageFbFinalDx").value = "";
  if ($("triageFbExpectedDx")) $("triageFbExpectedDx").value = "";
  if ($("triageFbQuestionText")) $("triageFbQuestionText").value = "";
  if ($("triageFbNotes")) $("triageFbNotes").value = "";
  if (!keepCaseId) ensureTriageFeedbackCaseId(true);
  if (refreshFlow) updateTriageFeedbackFlow({ persistDraft: true });
}

function switchToTriageTabIfHidden() {
  const panel = $("panelTriage");
  const btn = $("tabBtnTriage");
  if (!panel || !btn) return;
  if (panel.hidden) btn.click();
}

function setFeedbackContext(entryName = "", sectionName = "") {
  ensureTriageFeedbackCaseId(false);
  const entryInput = $("triageFbEntryName");
  const sectionInput = $("triageFbSectionName");
  if (entryInput) entryInput.value = (entryName ?? "").toString().trim();
  if (sectionInput) sectionInput.value = (sectionName ?? "").toString().trim();
}

function getTopCandidatesSnapshot(limit = 5) {
  return (state.lastResults ?? []).slice(0, limit).map((item) => ({
    idx: item?.entry?.idx ?? null,
    db_id: item?.entry?.raw?.id ?? null,
    name: displayEntryName(item?.entry?.name || "N/D"),
    probability: Number(item?.probability ?? 0),
    confidence: Number(item?.confidence ?? 0),
  }));
}

function getCurrentQuestionSnapshot() {
  const q = state.interactive?.currentQuestion;
  if (!q) return null;
  return {
    label: q.label ?? "",
    norm: q.norm ?? "",
    kind: q.kind ?? "token",
    info_gain: Number(q.infoGain ?? 0),
  };
}

// ─── Chiudi caso / Conferma diagnosi (raccolta statistica de-identificata) ───

function setClosureStatus(message, tone = "info") {
  const el = $("triageCloseStatus");
  if (!el) return;
  el.textContent = message || "";
  el.className = "triage-feedback__status";
  el.dataset.tone = tone === "ok" ? "success" : tone;
}

function weightBucketFromKg(value) {
  const kg = parseFloat(String(value ?? "").replace(",", "."));
  if (!Number.isFinite(kg) || kg <= 0) return "";
  if (kg < 10) return "small";
  if (kg < 25) return "medium";
  return "large";
}

function ageMonthsFromPatient(patient) {
  const raw = String(patient?.age ?? "");
  const m = raw.match(/(\d+)\s*(anni|anno|year|years|y)/i);
  if (m) return Math.min(600, parseInt(m[1], 10) * 12);
  const mm = raw.match(/(\d+)\s*(mesi|mese|month|months|m)/i);
  if (mm) return Math.min(600, parseInt(mm[1], 10));
  return 0;
}

function populateClosureDxOptions() {
  const sel = $("triageCloseDxSelect");
  if (!sel) return;
  const top = getTopCandidatesSnapshot(10);
  const prev = sel.value;
  sel.innerHTML = "";
  const ph = document.createElement("option");
  ph.value = "";
  ph.textContent = top.length ? "— seleziona la diagnosi confermata —" : "— nessun candidato: usa campo libero —";
  sel.appendChild(ph);
  top.forEach((c) => {
    const o = document.createElement("option");
    o.value = String(c.idx);
    o.dataset.dbId = c.db_id || "";
    o.dataset.name = c.name || "";
    o.textContent = c.name || "N/D";
    sel.appendChild(o);
  });
  const other = document.createElement("option");
  other.value = "other";
  other.textContent = "Altra diagnosi (non in lista)";
  sel.appendChild(other);
  if (prev) sel.value = prev;
}

function collectConfirmationMethod() {
  const map = [
    ["triageCloseMClinica", "clinica"],
    ["triageCloseMLab", "laboratorio"],
    ["triageCloseMImaging", "imaging"],
    ["triageCloseMChirurgia", "chirurgia"],
    ["triageCloseMIstologia", "istologia"],
    ["triageCloseMFollow", "follow-up"],
  ];
  return map.filter(([id]) => $(id)?.checked).map(([, label]) => label).join(" + ");
}

// Replica di derive_quality di web/server.py (il server resta autoritativo sui POST e ricalcola).
function deriveConfirmationQuality(method) {
  const m = (method ?? "").toString().toLowerCase();
  if (["istolog", "chirurg", "biops", "necrops", "lab specifico", "pcr", "coltura"].some((k) => m.includes(k))) return "gold";
  if (["imaging", "ecograf", "radiograf", "tc", "rm", "citolog", "laborator", "lab"].some((k) => m.includes(k))) return "silver";
  return "bronze";
}

// Replica di _hit di web/server.py: match per db_id, poi per nome case-insensitive, sui primi n candidati.
function computeTriageHit(topCandidates, n, finalDbId, finalName) {
  const subset = (Array.isArray(topCandidates) ? topCandidates : []).slice(0, n);
  if (finalDbId) {
    for (const c of subset) {
      if (c?.db_id && c.db_id === finalDbId) return true;
    }
  }
  if (finalName) {
    const fl = finalName.toLowerCase();
    for (const c of subset) {
      if (c?.name && c.name.toLowerCase() === fl) return true;
    }
  }
  return false;
}

function buildCaseClosureRecord() {
  const snap = collectTriageSnapshot();
  const patient = getActivePatient() || {};
  const top = getTopCandidatesSnapshot(10);

  const sel = $("triageCloseDxSelect");
  let finalName = "";
  let finalDbId = "";
  if (sel && sel.value && sel.value !== "other") {
    const opt = sel.options[sel.selectedIndex];
    finalName = opt?.dataset?.name || "";
    finalDbId = opt?.dataset?.dbId || "";
  }
  const other = ($("triageCloseDxOther")?.value ?? "").trim();
  if ((!finalName || sel?.value === "other") && other) finalName = other;
  const method = collectConfirmationMethod();

  return {
    case_id: snap.case_id || ensureTriageFeedbackCaseId(false),
    created_at: new Date().toISOString(),
    consent: $("triageCloseConsent")?.checked === true,
    // segnalamento de-identificato (mai nome proprietario/paziente)
    species: snap.species_filter,
    age_bucket: snap.age_filter,
    age_months: ageMonthsFromPatient(patient),
    sex: snap.sex_filter,
    breed: (patient.breed ?? $("triageBreed")?.value ?? "").toString(),
    weight_bucket: weightBucketFromKg(patient.weight_kg || $("triageWeight")?.value),
    // quadro clinico normalizzato
    first_symptom: snap.first_symptom,
    present_symptoms: snap.present,
    absent_symptoms: snap.absent,
    duration: snap.duration_bucket,
    urgency_real: ($("triageCloseUrgency")?.value ?? "non_specificata"),
    // ranking + diagnosi confermata
    top_candidates: top,
    final_diagnosis: finalName,
    final_diagnosis_db_id: finalDbId,
    confirmation_method: method,
    // metriche calcolate anche lato client per le statistiche offline; il server le ricalcola sui POST
    confirmation_quality: deriveConfirmationQuality(method),
    triage_hit_top1: computeTriageHit(top, 1, finalDbId, finalName),
    triage_hit_top5: computeTriageHit(top, 5, finalDbId, finalName),
    triage_hit_top10: computeTriageHit(top, 10, finalDbId, finalName),
    triage_outcome: ($("triageCloseOutcome")?.value ?? "non_valutato"),
    note: ($("triageCloseNote")?.value ?? "").trim(),
  };
}

function saveClosureLocal(record) {
  try {
    const arr = JSON.parse(localStorage.getItem(TRIAGE_CLOSURES_LOCAL_KEY) || "[]");
    arr.push({ ...record, _local_saved_at: new Date().toISOString() });
    localStorage.setItem(TRIAGE_CLOSURES_LOCAL_KEY, JSON.stringify(arr.slice(-2000)));
    return true;
  } catch {
    return false;
  }
}

let closureSubmissionPending = false;

async function submitCaseClosure() {
  const record = buildCaseClosureRecord();
  if (!record.final_diagnosis && !record.final_diagnosis_db_id) {
    setClosureStatus("Indica la diagnosi finale (seleziona un candidato o scrivi una diagnosi).", "warn");
    return;
  }
  if (!record.confirmation_method) {
    setClosureStatus("Seleziona almeno un metodo di conferma.", "warn");
    return;
  }
  if (!record.consent) {
    setClosureStatus("Serve il consenso all'invio dei dati clinici anonimi per chiudere il caso.", "warn");
    return;
  }

  if (closureSubmissionPending) return;
  closureSubmissionPending = true;
  const submitBtn = $("triageCloseCaseBtn");
  if (submitBtn) {
    submitBtn.disabled = true;
    submitBtn.setAttribute("aria-busy", "true");
  }

  try {
    // offline / mobile: nessun server -> coda locale
    if (!APP_RUNTIME.useServerApi) {
      if (!saveClosureLocal(record)) {
        setClosureStatus("Spazio locale non disponibile: il caso non è stato chiuso.", "warn");
        return;
      }
      setClosureStatus("Caso chiuso e salvato in locale (modalità offline).", "ok");
      resetClosureForm();
      void renderTriageStats();
      return;
    }

    const res = await fetch(TRIAGE_CLOSURES_API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(record),
    });
    if (!res.ok) {
      let msg = `HTTP ${res.status}`;
      try {
        const data = await res.json();
        if (data?.error) msg = data.error;
      } catch {
        // ignore
      }
      throw new Error(msg);
    }
    setClosureStatus("Caso chiuso e registrato. Grazie: contribuisce alle statistiche cliniche.", "ok");
    resetClosureForm();
    void renderTriageStats();
  } catch (err) {
    // non perdere il dato: salvataggio locale di emergenza, marcato per il flush al ritorno online
    const savedLocally = saveClosureLocal({ ...record, pending_sync: true });
    if (savedLocally) {
      setClosureStatus(`Server non raggiungibile: caso salvato in locale (${err && err.message}).`, "warn");
    } else {
      setClosureStatus(`Salvataggio non riuscito: server e spazio locale non disponibili (${err && err.message}).`, "warn");
    }
  } finally {
    closureSubmissionPending = false;
    if (submitBtn) {
      submitBtn.disabled = false;
      submitBtn.removeAttribute("aria-busy");
    }
  }
}

function resetClosureForm() {
  ["triageCloseDxOther", "triageCloseNote"].forEach((id) => {
    const el = $(id);
    if (el) el.value = "";
  });
  ["triageCloseMClinica", "triageCloseMLab", "triageCloseMImaging", "triageCloseMChirurgia", "triageCloseMIstologia", "triageCloseMFollow", "triageCloseConsent"].forEach((id) => {
    const el = $(id);
    if (el) el.checked = false;
  });
  const sel = $("triageCloseDxSelect");
  if (sel) sel.value = "";
}

// ─── Ranking clinico: red flag (urgenza) sull'output triage ─────────────────

const TRIAGE_RED_FLAGS = [
  { re: /\b(?:dispnea|distress respiratorio|difficolta respiratoria|cianosi)\b/i, label: "distress respiratorio" },
  { re: /\b(?:collasso|sincope|svenimento)\b/i, label: "collasso/sincope" },
  { re: /\b(?:coma|incoscienza|stupor)\b/i, label: "alterazione grave dello stato di coscienza" },
  { re: /\b(?:convulsioni|stato epilettico|crisi epilettica)\b/i, label: "convulsioni" },
  { re: /\b(?:emorragia|sanguinamento|epistassi|ematochezia|melena|ematemesi)\b/i, label: "emorragia" },
  { re: /\bshock\b/i, label: "shock" },
  { re: /\b(?:dilatazione gastrica|volvolo|gdv|distensione addominale)\b/i, label: "addome acuto/GDV" },
  { re: /\b(?:anuria|ostruzione uretrale|blocco urinario|globo vescicale)\b/i, label: "ostruzione urinaria" },
  { re: /\b(?:distocia|parto)\b/i, label: "emergenza ostetrica" },
  { re: /\b(?:trauma|politrauma|investimento)\b/i, label: "trauma" },
  { re: /\b(?:tossicosi|avvelenamento|intossicazione)\b/i, label: "intossicazione" },
  { re: /\bittero\b/i, label: "ittero" },
  { re: /\b(?:colpo di calore|ipertermia|ipotermia)\b/i, label: "alterazione termica" },
  { re: /\b(?:paralisi|paresi acuta|paraplegia)\b/i, label: "paralisi acuta" },
];

function detectTriageRedFlags(_results) {
  const it = state.interactive || {};
  const parsedInitial = parseClinicalSymptomInput(it.firstSymptom || "");
  const presentParts = [parsedInitial.presentSurfaceText || ""];
  for (const item of Array.isArray(it.present) ? it.present : []) {
    if (/^Esame:/i.test((item ?? "").toString())) continue;
    const parsed = parseClinicalSymptomInput(item);
    if (parsed.presentSurfaceText) presentParts.push(parsed.presentSurfaceText);
  }
  const hay = presentParts.join(" ").toLowerCase();
  const explicit = ($("triageSymptom")?.dataset?.redFlag ?? "").trim();
  const labels = explicit ? [explicit] : [];
  for (const f of TRIAGE_RED_FLAGS) {
    if (f.re.test(hay)) labels.push(f.label);
  }
  const uniqueLabels = [...new Set(labels)];
  return { labels: uniqueLabels, emergency: uniqueLabels.length > 0 };
}

function renderTriageRedFlags(results) {
  const el = $("triageRedFlags");
  if (!el) return;
  const { labels } = detectTriageRedFlags(results);
  const items = [...labels];
  if (!items.length) {
    el.hidden = true;
    el.innerHTML = "";
    return;
  }
  el.hidden = false;
  el.innerHTML =
    "<strong>⚠ Red flag</strong>: " +
    items.map(escapeHtml).join(", ") +
    ". Valuta stabilizzazione e priorità d'urgenza prima del percorso diagnostico.";
}

// ─── Dashboard statistiche casi (accuratezza top1/5/10) ─────────────────────

async function fetchClosuresForStats() {
  if (!APP_RUNTIME.useServerApi) {
    try {
      return JSON.parse(localStorage.getItem(TRIAGE_CLOSURES_LOCAL_KEY) || "[]");
    } catch {
      return [];
    }
  }
  try {
    const r = await fetch(`${TRIAGE_CLOSURES_API}?limit=5000`, { cache: "no-store" });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    const j = await r.json();
    return Array.isArray(j.items) ? j.items : [];
  } catch {
    return [];
  }
}

async function fetchAllCasesForStats() {
  if (!APP_RUNTIME.useServerApi) return [];
  try {
    const r = await fetch(`${TRIAGE_CASES_API}?limit=20000`, { cache: "no-store" });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    const j = await r.json();
    return Array.isArray(j.items) ? j.items : [];
  } catch {
    return [];
  }
}

function pctSafe(n, d) {
  return d > 0 ? Math.round((100 * n) / d) : 0;
}

function summarizeTriageClosureStats(closuresInput, casesInput) {
  const closures = Array.isArray(closuresInput) ? closuresInput : [];
  const cases = Array.isArray(casesInput) ? casesInput : [];
  const linkedClosures = closures.filter((closure) =>
    typeof closure?.case_id === "string" && closure.case_id.trim()
  );
  const closedIds = new Set(linkedClosures.map((closure) => closure.case_id.trim()));
  return {
    closedIds,
    nClosed: closedIds.size,
    nMetricClosures: closures.length,
    nLegacyUnlinked: closures.length - linkedClosures.length,
    nPending: cases.filter((item) => !closedIds.has(item?.case_id)).length,
  };
}

async function renderTriageStats() {
  const body = $("triageStatsBody");
  if (!body) return;
  body.innerHTML = '<div class="empty"><div class="empty__text">Calcolo…</div></div>';
  const [closures, cases] = await Promise.all([fetchClosuresForStats(), fetchAllCasesForStats()]);
  const { nClosed, nMetricClosures, nLegacyUnlinked, nPending } =
    summarizeTriageClosureStats(closures, cases);
  const t1 = closures.filter((c) => c.triage_hit_top1).length;
  const t5 = closures.filter((c) => c.triage_hit_top5).length;
  const t10 = closures.filter((c) => c.triage_hit_top10).length;
  const byQ = {};
  closures.forEach((c) => {
    // fallback per record locali storici senza confirmation_quality: derivala dal metodo di conferma
    const q = c.confirmation_quality || (c.confirmation_method ? deriveConfirmationQuality(c.confirmation_method) : "n/d");
    byQ[q] = (byQ[q] || 0) + 1;
  });
  const qline = Object.entries(byQ).map(([k, v]) => `${escapeHtml(k)}: ${v}`).join(" · ") || "—";

  if (!nMetricClosures) {
    body.innerHTML = `<div class="empty"><div class="empty__text">Nessun caso chiuso.${cases.length ? ` ${cases.length} casi salvati in attesa di chiusura.` : ""}</div></div>`;
    return;
  }
  body.innerHTML =
    `<div class="triage-stats">` +
    `<div>Casi chiusi collegati: <strong>${nClosed}</strong> · In attesa: <strong>${nPending}</strong></div>` +
    (nLegacyUnlinked ? `<div class="note">Chiusure legacy non collegate a un caso: ${nLegacyUnlinked}. Restano nelle sole metriche storiche.</div>` : "") +
    `<div style="margin-top:6px">Accuratezza triage (su ${nMetricClosures} chiusure registrate):</div>` +
    `<ul style="margin:4px 0 0 1rem">` +
    `<li>top-1: <strong>${pctSafe(t1, nMetricClosures)}%</strong> (${t1}/${nMetricClosures})</li>` +
    `<li>top-5: <strong>${pctSafe(t5, nMetricClosures)}%</strong> (${t5}/${nMetricClosures})</li>` +
    `<li>top-10: <strong>${pctSafe(t10, nMetricClosures)}%</strong> (${t10}/${nMetricClosures})</li>` +
    `</ul>` +
    `<div class="note" style="margin-top:6px">Qualità conferma: ${qline}</div>` +
    (nMetricClosures < 20 ? `<div class="note">Campione ridotto (&lt;20): metriche solo indicative.</div>` : "") +
    `</div>`;
}

function collectTriageSnapshot() {
  const it = state.interactive ?? {};
  const activePatient = getActivePatient();
  const caseId = (state.activeCaseId || $("triageFbCaseId")?.value || "").toString().trim();
  return {
    active: !!it.active,
    dataset_url: state.datasetUrl ?? "",
    case_id: caseId,
    patient_id: (activePatient?.patient_id ?? "").toString(),
    patient_name: (activePatient?.name ?? "").toString(),
    species_filter: it.species ?? "all",
    age_filter: it.age ?? "all",
    sex_filter: it.sex ?? "all",
    first_symptom: it.firstSymptom ?? "",
    duration_bucket: it.durationBucket ?? "unknown",
    severity_level: it.severityLevel ?? "unknown",
    candidate_count: Array.isArray(it.candidateIdxs) ? it.candidateIdxs.length : 0,
    asked_count: it.asked?.size ?? 0,
    step_count: Array.isArray(it.history) ? it.history.length : 0,
    present: Array.isArray(it.present) ? [...it.present] : [],
    absent: Array.isArray(it.absent) ? [...it.absent] : [],
    current_question: getCurrentQuestionSnapshot(),
    top_candidates: getTopCandidatesSnapshot(5),
  };
}

function currentQuestionLabel() {
  const q = state.interactive?.currentQuestion;
  if (!q) return "";
  return `${q.label ?? ""}`.trim();
}

function prefillWrongQuestionFeedback() {
  if (!state.interactive?.active) {
    setTriageFeedbackStatus("Avvia il triage prima di segnalare una domanda sbagliata.", "warn");
    return;
  }
  const label = currentQuestionLabel();
  if (!label) {
    setTriageFeedbackStatus("Nessuna domanda attiva da segnalare in questo momento.", "warn");
    return;
  }

  ensureTriageFeedbackCaseId(false);
  const activeEntry = state.entryByIdx?.get(state.activeIndex);
  setFeedbackContext(displayEntryName(activeEntry?.name || ""), "Domanda triage");
  const issue = $("triageFbIssueType");
  if (issue) issue.value = "domanda_sbagliata";
  const reason = $("triageFbQuestionReason");
  if (reason && !reason.value) reason.value = "non_pertinente";
  const question = $("triageFbQuestionText");
  if (question) question.value = label;
  updateTriageFeedbackFlow({ persistDraft: true });

  switchToTriageTabIfHidden();
  openTriageFeedbackPanel(true);
  $("triageFbNotes")?.focus();
  setTriageFeedbackStatus("Domanda precompilata nel feedback. Completa i campi e salva.", "warn");
}

function prefillSectionIssueFeedback(entry, sectionName, sectionContent, issueType = "errore_informazione") {
  ensureTriageFeedbackCaseId(false);
  setFeedbackContext(displayEntryName(entry?.name || ""), sectionLabel(sectionName || ""));

  const issue = $("triageFbIssueType");
  if (issue) issue.value = issueType;
  const question = $("triageFbQuestionText");
  if (question && !question.value.trim()) {
    question.value = `Sezione: ${sectionLabel(sectionName || "")}`;
  }
  const notes = $("triageFbNotes");
  if (notes && !notes.value.trim()) {
    const preview = clampSnippet((sectionContent ?? "").toString().replace(/\s+/g, " "), 200);
    notes.value = `Segnalazione sezione "${sectionLabel(sectionName || "")}". Dettaglio: ${preview}`;
  }
  updateTriageFeedbackFlow({ persistDraft: true });

  switchToTriageTabIfHidden();
  openTriageFeedbackPanel(true);
  $("triageFbNotes")?.focus();
  setTriageFeedbackStatus(`Segnalazione pronta per la sezione "${sectionLabel(sectionName || "")}". Completa e salva.`, "warn");
}

function useCurrentQuestionInFeedback() {
  const label = currentQuestionLabel();
  if (!label) {
    setTriageFeedbackStatus("Nessuna domanda triage attiva da precompilare.", "warn");
    return;
  }
  const issue = $("triageFbIssueType");
  if (issue && !isQuestionRelatedIssueType(issue.value)) issue.value = "domanda_sbagliata";
  const question = $("triageFbQuestionText");
  if (question) question.value = label;
  updateTriageFeedbackFlow({ persistDraft: true });
  question?.focus();
  setTriageFeedbackStatus("Domanda corrente copiata nel feedback.", "info");
}

function startNewTriageFeedbackCase() {
  clearTriageFeedbackDraft();
  resetTriageFeedbackForm({ keepVet: true, keepCaseId: false, keepContext: false, refreshFlow: false });
  const caseId = ensureTriageFeedbackCaseId(false);
  if (caseId) setActiveCaseId(caseId, true);
  renderPatientDashboard();
  updateTriageFeedbackFlow({ persistDraft: true });
  setTriageFeedbackStatus("Nuovo caso creato: Case ID rigenerato e modulo pronto.", "info");
}

function downloadJsonFile(filename, data) {
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json;charset=utf-8" });
  const href = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = href;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(href);
}

function collectTriageFeedbackForm() {
  return {
    veterinarian: ($("triageFbVet")?.value ?? "").trim(),
    case_id: (($("triageFbCaseId")?.value ?? "").trim() || ensureTriageFeedbackCaseId(false)),
    entry_name: ($("triageFbEntryName")?.value ?? "").trim(),
    section_name: ($("triageFbSectionName")?.value ?? "").trim(),
    outcome: ($("triageFbOutcome")?.value ?? "non_valutato").trim(),
    urgency_real: ($("triageFbUrgency")?.value ?? "non_specificata").trim(),
    issue_type: ($("triageFbIssueType")?.value ?? "errore_informazione").trim(),
    question_reason: ($("triageFbQuestionReason")?.value ?? "non_pertinente").trim(),
    final_diagnosis: ($("triageFbFinalDx")?.value ?? "").trim(),
    expected_diagnosis: ($("triageFbExpectedDx")?.value ?? "").trim(),
    triage_question_text: ($("triageFbQuestionText")?.value ?? "").trim(),
    notes: ($("triageFbNotes")?.value ?? "").trim(),
  };
}

function getTriageFeedbackMissingMessages(form) {
  const missing = [];
  if (!form.case_id) missing.push("Compila il Case ID.");
  if (!form.issue_type) missing.push("Seleziona il tipo feedback.");
  if (isQuestionRelatedIssueType(form.issue_type) && !form.triage_question_text) {
    missing.push("Inserisci la domanda contestata.");
  }
  if (!form.notes && !form.final_diagnosis && !form.expected_diagnosis) {
    missing.push("Aggiungi note cliniche o almeno una diagnosi (finale o attesa).");
  }
  return missing;
}

function renderTriageFeedbackChecklist(form, missingMessages) {
  const list = $("triageFeedbackChecklist");
  if (!list) return;

  const items = [];
  if (!missingMessages.length) {
    items.push({ tone: "ok", text: "Pronto: il feedback e completo e puo essere salvato." });
  } else {
    for (const msg of missingMessages) items.push({ tone: "warn", text: msg });
  }
  if (!form.veterinarian) {
    items.push({ tone: "info", text: "Consigliato: indica veterinario/sigla per audit dei casi." });
  }
  if (!form.entry_name && !form.section_name) {
    items.push({ tone: "info", text: "Consigliato: collega il feedback a una voce o sezione specifica." });
  }

  list.innerHTML = "";
  for (const item of items) {
    const li = document.createElement("li");
    li.className = "triage-feedback__checkItem";
    if (item.tone === "ok") li.classList.add("triage-feedback__checkItem--ok");
    if (item.tone === "warn") li.classList.add("triage-feedback__checkItem--warn");
    li.textContent = item.text;
    list.appendChild(li);
  }
}

function syncTriageFeedbackConditionalFields(form) {
  const questionRelated = isQuestionRelatedIssueType(form.issue_type);
  const questionReasonField = $("triageFbQuestionReasonField");
  const questionRow = $("triageFbQuestionRow");
  if (questionReasonField) questionReasonField.classList.toggle("triage-feedback__field--hidden", !questionRelated);
  if (questionRow) questionRow.classList.toggle("triage-feedback__field--hidden", !questionRelated);

  const reason = $("triageFbQuestionReason");
  if (reason && !questionRelated) reason.value = "non_pertinente";

  const useCurrentBtn = $("triageFbUseCurrentQBtn");
  if (useCurrentBtn) useCurrentBtn.disabled = !currentQuestionLabel();

  const notes = $("triageFbNotes");
  if (notes) {
    if (form.issue_type === "bug") {
      notes.placeholder = "Descrivi il bug, passi per riprodurlo, risultato atteso e risultato ottenuto...";
    } else if (questionRelated) {
      notes.placeholder = "Spiega perche la domanda non e utile (contesto clinico e proposta migliore)...";
    } else {
      notes.placeholder = "Contesto clinico, cosa non ha funzionato, domanda/esame suggerito migliore...";
    }
  }
}

function updateTriageFeedbackFlow(opts = {}) {
  const form = collectTriageFeedbackForm();
  syncTriageFeedbackConditionalFields(form);
  const missingMessages = getTriageFeedbackMissingMessages(form);

  const saveBtn = $("triageFbSaveBtn");
  if (saveBtn) saveBtn.disabled = missingMessages.length > 0;

  renderTriageFeedbackChecklist(form, missingMessages);
  if (opts.persistDraft !== false) saveTriageFeedbackDraft();

  return { form, missingMessages };
}

function validateTriageFeedback(form) {
  const missing = getTriageFeedbackMissingMessages(form);
  if (missing.length) return missing[0];
  return "";
}

let triageFeedbackSubmissionPending = false;

async function saveTriageFeedback(source = "manual") {
  if (triageFeedbackSubmissionPending) return;
  const form = collectTriageFeedbackForm();
  if (isQuestionRelatedIssueType(form.issue_type) && !form.triage_question_text) {
    form.triage_question_text = currentQuestionLabel();
    const q = $("triageFbQuestionText");
    if (q && form.triage_question_text) q.value = form.triage_question_text;
  }
  const validation = validateTriageFeedback(form);
  if (validation) {
    setTriageFeedbackStatus(validation, "warn");
    updateTriageFeedbackFlow({ persistDraft: true });
    return;
  }

  triageFeedbackSubmissionPending = true;
  const saveBtn = $("triageFbSaveBtn");
  if (saveBtn) {
    saveBtn.disabled = true;
    saveBtn.setAttribute("aria-busy", "true");
  }

  try {
    const items = loadTriageFeedbackItemsLocal();
    const record = {
      feedback_id: `fb-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`,
      created_at: nowIsoString(),
      source,
      ...form,
      triage_snapshot: collectTriageSnapshot(),
    };
    items.push(record);
    const savedLocally = saveTriageFeedbackItemsLocal(items);

    let savedOnServer = false;
    try {
      const serverResult = await postTriageFeedbackToServer(record);
      savedOnServer = serverResult?.ok === true && serverResult?.offline !== true;
      triageFeedbackServerOnline = savedOnServer;
    } catch (err) {
      triageFeedbackServerOnline = false;
    }

    if (!savedOnServer && !savedLocally) {
      setTriageFeedbackStatus("Feedback non salvato: server e spazio locale non disponibili.", "warn");
      updateTriageFeedbackFlow({ persistDraft: true });
      return;
    }

    markCaseFeedbackLocal(form.case_id, record.created_at);

    await refreshTriageFeedbackCounter();
    await refreshPatientCases({ silent: true });
    if (savedOnServer && savedLocally) {
      setTriageFeedbackStatus("Feedback salvato su server e nella cache locale.", "success");
    } else if (savedOnServer) {
      setTriageFeedbackStatus("Feedback salvato sul server; cache locale non disponibile.", "success");
    } else {
      setTriageFeedbackStatus("Server feedback non raggiungibile: salvato solo in locale.", "warn");
    }
    resetTriageFeedbackForm({ keepVet: true, keepCaseId: true, keepContext: true });
    clearTriageFeedbackDraft();
    updateTriageFeedbackFlow({ persistDraft: true });
  } finally {
    triageFeedbackSubmissionPending = false;
    if (saveBtn) {
      saveBtn.removeAttribute("aria-busy");
      updateTriageFeedbackFlow({ persistDraft: false });
    }
  }
}

async function exportTriageFeedback() {
  let items = [];
  try {
    const remote = await fetchTriageFeedbackFromServer();
    items = Array.isArray(remote?.items) ? remote.items : [];
    triageFeedbackServerOnline = true;
  } catch {
    items = loadTriageFeedbackItemsLocal();
    triageFeedbackServerOnline = false;
  }

  if (!items.length) {
    setTriageFeedbackStatus("Nessun feedback da esportare.", "warn");
    return;
  }
  const d = new Date();
  const p2 = (n) => `${n}`.padStart(2, "0");
  const filename = `triage_feedback_${d.getFullYear()}${p2(d.getMonth() + 1)}${p2(d.getDate())}_${p2(d.getHours())}${p2(
    d.getMinutes()
  )}${p2(d.getSeconds())}.json`;
  downloadJsonFile(filename, items);
  const sourceLabel = triageFeedbackServerOnline ? "server" : "cache locale";
  setTriageFeedbackStatus(`Export completato (${items.length} record, sorgente: ${sourceLabel}).`, "success");
}

function openTriageFeedbackServer() {
  if (!APP_RUNTIME.useServerApi) {
    setTriageFeedbackStatus("Server API non configurata in questa modalita: usa l'export JSON locale.", "warn");
    return;
  }
  window.open(`${TRIAGE_FEEDBACK_API}?pretty=1`, "_blank", "noopener");
}

function renderSuggestions() {
  const box = $("suggestions");
  const q = (state.query ?? "").trim();
  if (q) {
    box.hidden = true;
    box.innerHTML = "";
    return;
  }

  const recent = loadRecentQueries();
  const suggestions = [...recent];
  for (const s of DEFAULT_SUGGESTIONS) {
    if (!suggestions.some((x) => x.toLowerCase() === s.toLowerCase())) suggestions.push(s);
  }
  const shown = suggestions.slice(0, 10);
  if (!shown.length) {
    box.hidden = true;
    box.innerHTML = "";
    return;
  }

  box.hidden = false;
  box.innerHTML = "";
  for (const s of shown) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "chip";
    btn.textContent = s;
    btn.addEventListener("click", () => {
      $("queryInput").value = s;
      syncUiToState();
      runSearch();
      $("queryInput").focus();
    });
    box.appendChild(btn);
  }
}

function scoreMatch(hayNorm, needleNorm) {
  const hay = (hayNorm ?? "").toString();
  const needle = (needleNorm ?? "").toString();
  if (!hay || !needle) return 0;
  if (hay === needle) return 140;
  const paddedHay = ` ${hay} `;
  const exactNeedle = ` ${needle} `;
  const idx = paddedHay.indexOf(exactNeedle);
  if (idx >= 0) return idx === 0 ? 120 : Math.max(20, 105 - Math.min(80, Math.floor(idx / 2)));

  // Autocompletamento solo dall'inizio di una parola: "coma" puo' trovare
  // "comatoso", ma non "carcinoma" o "raccomandato".
  if (needle.length < 4) return 0;
  const escapedNeedle = needle.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const prefixMatch = new RegExp(`(?:^|\\s)${escapedNeedle}`).exec(hay);
  if (!prefixMatch) return 0;
  const prefixIndex = prefixMatch.index + (prefixMatch[0].startsWith(" ") ? 1 : 0);
  if (prefixIndex < 0) return 0;
  return Math.max(10, 95 - Math.min(85, Math.floor(prefixIndex / 2)));
}

// Bonus per nome corto e specifico: premia voci dove il nome è centrato sulla query
function nameSpecificityBonus(nameNorm, queryNorm) {
  if (!nameNorm || !queryNorm) return 0;
  if (!scoreMatch(nameNorm, queryNorm)) return 0;
  // Rapporto lunghezza query / lunghezza nome: 1.0 = match esatto, 0.1 = query piccola nel nome lungo
  const ratio = queryNorm.length / Math.max(nameNorm.length, 1);
  // Bonus fino a 60 punti per nomi molto specifici
  return Math.round(ratio * 60);
}

function normalizeSearchResultTitle(title) {
  const base = normalizeForSearch(title);
  if (!base) return "";

  let text = base;
  text = text.replace(/\([^)]*\)/g, " ");
  text = text.replace(/\b(?:cio[eè]|ovvero)\b.*$/i, "");
  text = text.replace(/\b(?:index|indice|basics|basic|basi)\b.*$/i, "");
  text = text.replace(/\b(?:unisci|merge)\b/g, "");

  return text.replace(/\s{2,}/g, " ").trim();
}

function isEntityCentricSearchQuery(normQuery) {
  const q = (normQuery ?? "").toString().trim();
  if (!q) return false;
  const parts = q.split(/\s+/).filter(Boolean);
  if (parts.length !== 1) return false;

  const token = parts[0];
  if (token.length < 5) return false;
  if (token.length > 30) return false;
  if (isGenericTriageToken(token)) return false;
  if (TRIAGE_STRONG_SINGLE_TOKENS.has(token)) return false;
  if (SYMPTOM_CANONICAL_SINGLE_TOKENS.has(token)) return false;
  if (SYMPTOM_BIGRAM_ANCHORS.has(token)) return false;
  return true;
}

function hasEntityTopicSectionMatch(entry, normQuery) {
  const q = (normQuery ?? "").toString().trim();
  if (!q) return false;
  const sections = entry?.sections ?? {};
  if (!sections || typeof sections !== "object") return false;

  for (const [sectionName, sectionText] of Object.entries(sections)) {
    const sectionKey = normalizeForSearch(sectionName);
    if (!SEARCH_TOPIC_SECTION_HINTS.has(sectionKey)) continue;

    const sectionNorm = normalizeForSearch(sectionText);
    if (!sectionNorm) continue;
    if (sectionNorm.includes(q)) return true;
  }

  return false;
}

function searchResultDedupeKey(entry) {
  const names = new Set();
  const add = (value) => {
    const n = normalizeForSearch(value);
    if (n) names.add(n);
  };
  const addDedupe = (value) => {
    const n = normalizeSearchResultTitle(value);
    if (n) names.add(n);
  };
  add(entry?.name);
  addDedupe(entry?.name);
  add(entry?.nameOriginal);
  addDedupe(entry?.nameOriginal);
  add(entry?.raw?.nome);
  addDedupe(entry?.raw?.nome);
  add(entry?.raw?.name);
  addDedupe(entry?.raw?.name);
  add(entry?.raw?.nome_originale);
  addDedupe(entry?.raw?.nome_originale);
  add(entry?.raw?.nome_originale_inglese);
  addDedupe(entry?.raw?.nome_originale_inglese);
  const canonicalName = [...names].sort().join("|");
  const page = firstNonBlankValue([
    entry?.page,
    entry?.raw?.numero_pagina,
    entry?.raw?.page_number,
    entry?.raw?.pageNumber,
    entry?.raw?.page,
  ]).toString().toLowerCase();
  if (canonicalName) return `${canonicalName}|${page || "nopage"}`;
  return `idx:${entry?.idx ?? "unknown"}`;
}

function dedupeSearchResults(results) {
  if (!Array.isArray(results)) return [];
  const seen = new Set();
  const out = [];
  for (const item of results) {
    const key = searchResultDedupeKey(item?.entry);
    if (seen.has(key)) continue;
    seen.add(key);
    out.push(item);
  }
  return out;
}

function runSearch(opts = {}) {
  if (state.interactive.active && !opts.fromInteractive) {
    stopInteractive("Modalita interattiva disattivata: tornato alla ricerca libera.", false);
  }

  const selectFirst = !!opts.selectFirst;
  const q = (state.query ?? "").trim();
  const qLower = q.toLowerCase();
  const qNorm = normalizeForSearch(q);
  const mode = (state.mode ?? "all").toString();
  const limit = state.limit;
  const typeFilter = (state.type ?? "all").toString();
  const entityQuery = isEntityCentricSearchQuery(qNorm);

  if (!qNorm && mode !== "updates") {
    state.lastResults = [];
    state.activeIndex = null;
    state.lastQueryNorm = "";
    renderResults([]);
    $("resultsCount").textContent = "0";
    $("resultsList").innerHTML = `<div class="result result--empty" role="status"><div class="result__title">Inizia a scrivere</div><div class="result__meta">Suggerimenti qui sopra, oppure premi Invio.</div></div>`;
    $("detailTitle").textContent = "Seleziona un risultato";
    $("detailSubtitle").textContent = "-";
    $("detailBody").innerHTML = `<div class="empty"><div class="empty__title">Pronto</div><div class="empty__text">Scrivi nella barra di ricerca per iniziare.</div></div>`;
    $("copyMdBtn").disabled = true;
    renderSuggestions();
    setResultsSummary(`Nessuna query | Voci disponibili: ${state.normalized.length}`);
    return;
  }

  $("suggestions").hidden = true;

  let results = [];
  const sectionKey = getSectionKeyForSearch(state.section);
  let fallbackNote = "";
  const kindSortRank = (entry) => {
    const k = (entry?.kind ?? "").toString().toLowerCase();
    if (k === "disease") return 0;
    if (k === "procedure") return 1;
    if (k === "lab_test") return 2;
    if (k === "farmaco") return 4;
    return 3;
  };

  if (!qNorm && mode === "updates") {
    for (const e of state.normalized) {
      if (isSearchBlockedEntry(e)) continue;
      if (typeFilter !== "all" && toLowerSafe(e.kind) !== typeFilter) continue;
      if (!e.hasUpdates) continue;
      results.push({
        entry: e,
        snippet: localizeSearchText(clampSnippet(e.updatesText || e.fullText, 240), "AGGIORNAMENTI"),
        hitLabel: "Aggiornamenti",
        snippetSection: "AGGIORNAMENTI",
        score: 1,
      });
    }
  } else {
    for (const e of state.normalized) {
      if (isSearchBlockedEntry(e)) continue;
      if (typeFilter !== "all" && toLowerSafe(e.kind) !== typeFilter) continue;

      const nameScore = scoreMatch(e.nameSearch, qNorm);
      const fullScore = scoreMatch(e.fullSearch, qNorm);
      const updatesScore = scoreMatch(e.updatesSearch ?? "", qNorm);
      const sectionScore = scoreMatch(e.sectionsSearch?.[sectionKey] ?? "", qNorm);
      const nameMatch = nameScore > 0;
      const topicSectionMatch = entityQuery ? hasEntityTopicSectionMatch(e, qNorm) : false;

      let ok = false;
      let score = 0;
      let snippet = "";
      let hitLabel = "";
      let snippetSection = "";

      if (mode === "name") {
        ok = nameScore > 0;
        score = nameScore;
        if (ok) {
          snippet = contextSnippet(localizeSearchText(displayEntryName(e.name), "name"), qLower, 220);
          hitLabel = "Titolo";
          snippetSection = "name";
        }
      } else if (mode === "full") {
        ok = fullScore > 0;
        score = fullScore;
        if (ok) {
          snippet = contextSnippet(localizeSearchText(e.clinicalFullText || e.fullText), qLower, 240);
          hitLabel = "Testo";
          snippetSection = "FULL_TEXT";
        }
      } else if (mode === "updates") {
        ok = updatesScore > 0;
        score = updatesScore;
        if (ok) {
          snippet = contextSnippet(localizeSearchText(e.updatesText ?? ""), qLower, 240);
          hitLabel = "Aggiornamenti";
          snippetSection = "AGGIORNAMENTI";
        }
      } else if (mode === "section") {
        ok = sectionScore > 0;
        score = sectionScore;
        if (ok) {
          snippet = contextSnippet(localizeSearchText(e.sections?.[sectionKey] ?? "", sectionKey), qLower, 240);
          hitLabel = `Sezione: ${sectionLabel(sectionKey)}`;
          snippetSection = sectionKey;
        }
      } else {
        ok =
          nameScore > 0 ||
          updatesScore > 0 ||
          fullScore > 0 ||
          scoreMatch(e.sectionsConcatSearch ?? "", qNorm) > 0;
        if (ok) {
          const nameBonus = nameSpecificityBonus(e.nameSearch, qNorm);
          score = nameScore * 3 + nameBonus + updatesScore * 2 + fullScore;
          if (nameScore >= updatesScore && nameScore >= fullScore) {
            snippet = contextSnippet(localizeSearchText(displayEntryName(e.name), "name"), qLower, 220);
            hitLabel = "Titolo";
            snippetSection = "name";
          } else if (updatesScore >= fullScore && updatesScore > 0) {
            snippet = contextSnippet(localizeSearchText(e.updatesText ?? ""), qLower, 240);
            hitLabel = "Aggiornamenti";
            snippetSection = "AGGIORNAMENTI";
          } else {
            snippet = contextSnippet(localizeSearchText(e.clinicalFullText || e.fullText), qLower, 240);
            hitLabel = "Testo";
            snippetSection = "FULL_TEXT";
          }
        }
      }

      if (ok) {
        results.push({
          entry: e,
          snippet,
          hitLabel,
          snippetSection,
          score,
          nameMatch,
          topicSectionMatch,
        });
      }
    }

    // Fallback: se in "Solo titolo" non trovi nulla, prova nel testo completo
    if (!results.length && mode === "name") {
      fallbackNote = "Nessun risultato nel titolo: cerco nel testo completo";
      for (const e of state.normalized) {
        if (isSearchBlockedEntry(e)) continue;
        if (typeFilter !== "all" && toLowerSafe(e.kind) !== typeFilter) continue;
        const fullScore = scoreMatch(e.fullSearch, qNorm);
        if (!fullScore) continue;
        results.push({
          entry: e,
          snippet: contextSnippet(localizeSearchText(e.fullText), qLower, 240),
          hitLabel: "Testo",
          snippetSection: "FULL_TEXT",
          score: fullScore,
          nameMatch: fullScore > 0,
        });
      }
    }
  }

  if (mode === "all" && entityQuery) {
    const hasNameMatch = results.some((item) => item.nameMatch);
    if (hasNameMatch) {
      const filtered = results.filter((item) => item.nameMatch || item.topicSectionMatch);
      if (filtered.length) results = filtered;
    }
  }

  results.sort((a, b) => {
    const score = (b.score ?? 0) - (a.score ?? 0);
    if (score) return score;
    const kind = kindSortRank(a.entry) - kindSortRank(b.entry);
    if (kind) return kind;
    return (displayEntryName(a.entry?.name) || "N/D").localeCompare(displayEntryName(b.entry?.name) || "N/D");
  });
  const deduped = dedupeSearchResults(results);
  const limited = limit > 0 ? deduped.slice(0, limit) : deduped;

  const stillPresent = limited.some((r) => r.entry.idx === state.activeIndex);
  if (selectFirst && limited.length) state.activeIndex = limited[0].entry.idx;
  else if (!stillPresent) state.activeIndex = null;

  state.lastResults = limited;
  renderResults(limited);

  if (state.activeIndex != null) {
    const entry = state.normalized.find((e) => e.idx === state.activeIndex);
    renderDetail(entry, qLower);
    $("copyMdBtn").disabled = !entry;
  } else {
    $("detailTitle").textContent = "Seleziona un risultato";
    $("detailSubtitle").textContent = "-";
    $("detailBody").innerHTML = `<div class="empty"><div class="empty__title">Seleziona un risultato</div><div class="empty__text">Clicca una voce a sinistra per vedere i dettagli.</div></div>`;
    $("copyMdBtn").disabled = true;
  }

  if (!limited.length) {
    $("resultsList").innerHTML = `<div class="result result--empty" role="status"><div class="result__title">Nessun risultato</div><div class="result__meta">Prova a cambiare filtro (Opzioni) o usa una parola più corta</div></div>`;
    $("queryInput")?.removeAttribute("aria-activedescendant");
  } else if (fallbackNote) {
    const list = $("resultsList");
    const note = document.createElement("div");
    note.className = "result";
    note.setAttribute("role", "status");
    note.innerHTML = `<div class="result__meta">${escapeHtml(fallbackNote)}</div>`;
    list.prepend(note);
  }

  if (!qNorm && mode === "updates") {
    setResultsSummary(`Voci con aggiornamenti: ${limited.length} di ${deduped.length}`);
  } else {
    setResultsSummary(`Mostrati ${limited.length} di ${deduped.length} risultati`);
  }

  if (selectFirst) rememberQuery(q);
  state.lastQueryNorm = qNorm;
}

async function loadDatabase(url) {
  // Gli indici derivati appartengono al dataset corrente: un reload deve ricostruirli.
  __pathologyProfilesBuilt = false;
  state._crossLinkIndex = null;
  showLoading("Caricamento database...", "Parsing JSON e preparazione ricerca.");
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const db = await res.json();
    const { format, rawEntries, normalized } = normalizeEntries(db);
    state.db = db;
    state.entries = rawEntries;
    state.normalized = normalized;
    state.entryByIdx = new Map(normalized.map((entry) => [entry.idx, entry]));
    state.symptomN = normalized.length;
    state.symptomDf = computeSymptomDocumentFrequency(normalized);
    state.symptomPhraseDf = computeSymptomPhraseDocumentFrequency(normalized);

    const sections = buildSectionList(db, normalized);
    const select = $("sectionSelect");
    select.innerHTML = "";
    for (const s of sections) {
      const opt = document.createElement("option");
      opt.value = s;
      opt.textContent = sectionLabel(s);
      opt.title = s;
      select.appendChild(opt);
    }
    state.section = select.value || "";

    setMeta(db, normalized, format);
    const updatesCount = normalized.filter((x) => x.hasUpdates).length;
    setResultsSummary(`Voci: ${normalized.length} | Con aggiornamenti: ${updatesCount}`);
    $("resultsCount").textContent = "0";
    $("resultsList").innerHTML = `<div class="result result--empty" role="status"><div class="result__title">Inizia a scrivere</div><div class="result__meta">Digita nella barra di ricerca: i risultati si aggiornano automaticamente.</div></div>`;
    $("queryInput")?.removeAttribute("aria-activedescendant");
    $("queryInput")?.setAttribute("aria-expanded", "false");
    $("detailTitle").textContent = "Seleziona un risultato";
    $("detailSubtitle").textContent = "-";
    $("detailBody").innerHTML = `<div class="empty"><div class="empty__title">Pronto</div><div class="empty__text">Scrivi per cercare, oppure apri \"Opzioni\" per cambiare filtri.</div></div>`;
    $("copyMdBtn").disabled = true;
    state.activeIndex = null;
    state.lastResults = [];
    stopInteractive();
    renderSuggestions();
  } finally {
    hideLoading();
  }
}

let searchDebounceHandle = null;

function scheduleSearch(delayMs = 260) {
  if (searchDebounceHandle) clearTimeout(searchDebounceHandle);
  searchDebounceHandle = setTimeout(() => runSearch(), delayMs);
}

function updateFiltersSummary() {
  const modeText = $("modeSelect")?.selectedOptions?.[0]?.textContent ?? "";
  const typeText = $("typeSelect")?.selectedOptions?.[0]?.textContent ?? "";
  const limitText = $("limitSelect")?.selectedOptions?.[0]?.textContent ?? $("limitSelect")?.value ?? "";

  const parts = [];
  if (DEFAULT_DATASET_LABEL) parts.push(`DB: ${DEFAULT_DATASET_LABEL}`);
  if (modeText) parts.push(`Ricerca: ${modeText}`);
  if (typeText && typeText !== "Tutti") parts.push(`Tipo: ${typeText}`);
  if (limitText) parts.push(`Limite: ${limitText}`);
  $("filtersSummaryMeta").textContent = parts.join(" | ") || "-";
}

function syncTypeChips(type = state.type || "all") {
  document.querySelectorAll("#typeChips .type-chip").forEach((chip) => {
    const active = chip.dataset.type === type;
    chip.classList.toggle("type-chip--active", active);
    chip.setAttribute("aria-pressed", String(active));
  });
}

function syncUiToState() {
  state.datasetUrl = DEFAULT_DATASET_URL;
  if ($("datasetDisplay") && DEFAULT_DATASET_LABEL) $("datasetDisplay").textContent = DEFAULT_DATASET_LABEL;
  state.mode = $("modeSelect").value;
  state.type = $("typeSelect").value;
  state.autoSearch = $("autoSearchToggle").checked;
  state.query = $("queryInput").value;
  state.limit = parseInt($("limitSelect").value, 10) || 50;
  state.section = $("sectionSelect").value;
  $("sectionField").hidden = state.mode !== "section";
  syncTypeChips(state.type);
  updateFiltersSummary();
}

function resetFiltersToDefault() {
  $("modeSelect").value = DEFAULT_MODE;
  $("typeSelect").value = DEFAULT_TYPE;
  $("limitSelect").value = DEFAULT_LIMIT;
  $("autoSearchToggle").checked = true;
  $("queryInput").value = "";
  if ($("sectionSelect").options.length) $("sectionSelect").selectedIndex = 0;
  syncTypeChips(DEFAULT_TYPE);
}

function installHandlers() {
  $("modeSelect").addEventListener("change", () => {
    syncUiToState();
    runSearch();
  });

  $("sectionSelect").addEventListener("change", () => {
    syncUiToState();
    runSearch();
  });

  $("typeSelect").addEventListener("change", () => {
    syncUiToState();
    runSearch();
  });

  $("limitSelect").addEventListener("change", () => {
    syncUiToState();
    if (state.query.trim()) runSearch();
  });

  $("autoSearchToggle").addEventListener("change", () => {
    syncUiToState();
    if (state.autoSearch && state.query.trim()) runSearch();
  });

  $("queryInput").addEventListener("input", () => {
    syncUiToState();
    if (state.autoSearch) scheduleSearch();
    else renderSuggestions();
  });

  $("queryInput").addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown") {
      e.preventDefault();
      moveActive(+1);
      return;
    }
    if (e.key === "ArrowUp") {
      e.preventDefault();
      moveActive(-1);
      return;
    }
    if (e.key === "Enter") {
      e.preventDefault();
      syncUiToState();
      const qNormNow = normalizeForSearch(state.query);
      const hasFreshResults =
        !!state.autoSearch &&
        state.lastQueryNorm === qNormNow &&
        Array.isArray(state.lastResults) &&
        state.lastResults.length > 0;
      if (hasFreshResults) {
        rememberQuery(state.query);
        if (state.activeIndex == null) selectEntry(state.lastResults[0].entry.idx);
        return;
      }
      runSearch({ selectFirst: true });
    }
  });

  $("searchBtn").addEventListener("click", () => {
    syncUiToState();
    runSearch({ selectFirst: true });
  });

  $("reloadBtn").addEventListener("click", async () => {
    syncUiToState();
    await loadDatabase(state.datasetUrl);
    if (state.query.trim()) runSearch({ selectFirst: true });
  });

  $("resetFiltersBtn").addEventListener("click", async () => {
    resetFiltersToDefault();
    syncUiToState();
    await loadDatabase(state.datasetUrl);
    runSearch();
    $("queryInput").focus();
  });

  $("clearBtn").addEventListener("click", () => {
    $("queryInput").value = "";
    syncUiToState();
    runSearch();
    $("queryInput").focus();
  });

  const patientSelect = $("triagePatientSelect");
  if (patientSelect) {
    patientSelect.addEventListener("change", () => {
      const pid = (patientSelect.value ?? "").toString().trim();
      const previousPatientId = state.activePatientId;
      if (state.interactive?.active && pid !== previousPatientId) {
        stopInteractive("Paziente cambiato: verifica il segnalamento e riavvia il triage.", false);
      }
      setActivePatientId(pid, true);
      const patient = getActivePatient();
      if (patient) {
        populatePatientForm(patient);
        syncPatientToTriageSignalment(patient);
        setTriagePatientStatus(`Paziente attivo: ${patient.name}.`, "success");
      } else {
        setActiveCaseId("", true);
        clearPatientForm();
        setTriagePatientStatus("Nessun paziente attivo.", "warn");
      }
      renderPatientSelect();
      void refreshPatientCases({ silent: true });
    });
  }

  const patientRefreshBtn = $("triagePatientRefreshBtn");
  if (patientRefreshBtn) {
    patientRefreshBtn.addEventListener("click", () => {
      void refreshPatientsAndDashboard({ silent: false, syncForm: false });
    });
  }

  const patientSaveBtn = $("triagePatientSaveBtn");
  if (patientSaveBtn) {
    patientSaveBtn.addEventListener("click", async () => {
      if (patientSaveBtn.disabled) return;
      const selectedId = (($("triagePatientSelect")?.value ?? state.activePatientId) || "").toString().trim();
      const payload = collectPatientForm(selectedId);
      if (!payload.name) {
        setTriagePatientStatus("Inserisci almeno il nome del paziente.", "warn");
        $("triagePatientName")?.focus();
        return;
      }
      patientSaveBtn.disabled = true;
      patientSaveBtn.setAttribute("aria-busy", "true");
      setTriagePatientStatus("Salvataggio paziente in corso…", "info");
      try {
        const saved = await upsertPatientOnServer(payload);
        if (saved?.patient_id) {
          setActivePatientId(saved.patient_id, true);
          populatePatientForm(saved);
          syncPatientToTriageSignalment(saved);
          const list = state.patients ?? [];
          const idx = list.findIndex((p) => (p?.patient_id ?? "").toString() === (saved.patient_id ?? "").toString());
          if (idx >= 0) list[idx] = saved;
          else list.unshift(saved);
          state.patients = list;
          renderPatientSelect();
          if (saved.pending_sync) {
            state.patientCases = [];
            state.duePatientCases = [];
            renderPatientDashboard();
            setTriagePatientStatus(`Paziente salvato solo sul dispositivo: sincronizzazione in attesa.`, "warn");
          } else {
            await refreshPatientCases({ silent: true });
            setTriagePatientStatus(`Paziente salvato: ${saved.name ?? "OK"}.`, "success");
            void refreshPatientsAndDashboard({ silent: true, syncForm: false });
          }
          showTriageSavePatientCard(false);
          if (state.interactive?.active) void persistCurrentTriageCase("patient-linked");
        } else {
          setTriagePatientStatus("Paziente salvato, ma risposta server non valida.", "warn");
        }
      } catch (err) {
        setTriagePatientStatus(`Errore salvataggio paziente: ${err?.message || err}`, "warn");
      } finally {
        patientSaveBtn.disabled = false;
        patientSaveBtn.removeAttribute("aria-busy");
      }
    });
  }

  const patientNewBtn = $("triagePatientNewBtn");
  if (patientNewBtn) {
    patientNewBtn.addEventListener("click", () => {
      if (state.interactive?.active) {
        stopInteractive("Nuovo paziente: compila la scheda, verifica il segnalamento e riavvia il triage.", false);
      }
      setActivePatientId("", true);
      setActiveCaseId("", true);
      clearPatientForm();
      renderPatientSelect();
      state.patientCases = [];
      state.duePatientCases = [];
      renderPatientDashboard();
      setTriagePatientStatus("Modulo paziente pulito. Compila i campi e salva.", "info");
    });
  }

  const dashboardRefreshBtn = $("triageDashboardRefreshBtn");
  if (dashboardRefreshBtn) {
    dashboardRefreshBtn.addEventListener("click", () => {
      void refreshPatientCases({ silent: false });
      void renderTriageStats();
    });
  }

  const dashboardList = $("triageDashboardList");
  if (dashboardList) {
    dashboardList.addEventListener("click", (event) => {
      const btn = event.target?.closest?.("button[data-dashboard-action]");
      if (!btn) return;
      const action = (btn.getAttribute("data-dashboard-action") || "").trim();
      const caseId = (btn.getAttribute("data-case-id") || "").trim();
      if (!action || !caseId) return;
      handleDashboardAction(action, caseId);
    });
  }

  $("triageStartBtn").addEventListener("click", () => {
    startInteractive();
  });

  $("triageResetBtn").addEventListener("click", () => {
    stopInteractive("Inserisci specie, età, sesso e un sintomo principale, poi premi Avvia.", true);
  });

  const openPatientSheetBtn = $("triageOpenPatientSheetBtn");
  if (openPatientSheetBtn) {
    openPatientSheetBtn.addEventListener("click", () => {
      syncSegnalamentoToPatientForm();
      openTriagePatientPanel(true);
    });
  }

  $("triageSymptom").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      startInteractive();
    }
  });

  const triageFilterChange = () => {
    if (state.interactive.active) startInteractive();
  };
  $("triageSpecies").addEventListener("change", triageFilterChange);
  $("triageAge").addEventListener("change", triageFilterChange);
  $("triageSex").addEventListener("change", triageFilterChange);
  if ($("triageSize")) $("triageSize").addEventListener("change", triageFilterChange);
  if ($("triageBreed")) $("triageBreed").addEventListener("change", triageFilterChange);

  $("triageYesBtn").addEventListener("click", () => {
    applyInteractiveAnswer("yes");
  });

  $("triageNoBtn").addEventListener("click", () => {
    applyInteractiveAnswer("no");
  });

  $("triageSkipBtn").addEventListener("click", () => {
    applyInteractiveAnswer("skip");
  });

  const badQuestionBtn = $("triageBadQuestionBtn");
  if (badQuestionBtn) {
    badQuestionBtn.addEventListener("click", () => {
      prefillWrongQuestionFeedback();
    });
  }

  const addInput = $("triageAddSymptom");
  if (addInput) {
    addInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        applyManualSymptom("yes");
      }
    });
  }

  const addYesBtn = $("triageAddYesBtn");
  if (addYesBtn) addYesBtn.addEventListener("click", () => applyManualSymptom("yes"));
  const addNoBtn = $("triageAddNoBtn");
  if (addNoBtn) addNoBtn.addEventListener("click", () => applyManualSymptom("no"));

  const undoBtn = $("triageUndoBtn");
  if (undoBtn) undoBtn.addEventListener("click", () => undoInteractiveStep());

  const fbSaveBtn = $("triageFbSaveBtn");
  if (fbSaveBtn) {
    fbSaveBtn.addEventListener("click", () => {
      void saveTriageFeedback("manual");
    });
  }

  const closeCaseBtn = $("triageCloseCaseBtn");
  if (closeCaseBtn) {
    closeCaseBtn.addEventListener("click", () => {
      void submitCaseClosure();
    });
  }
  const closeDxSel = $("triageCloseDxSelect");
  if (closeDxSel) closeDxSel.addEventListener("focus", () => populateClosureDxOptions());
  const fbShell = $("triageFeedbackShell");
  if (fbShell) {
    fbShell.addEventListener("toggle", () => {
      if (fbShell.open) populateClosureDxOptions();
    });
  }

  const statsRefreshBtn = $("triageStatsRefreshBtn");
  if (statsRefreshBtn) {
    statsRefreshBtn.addEventListener("click", () => {
      void renderTriageStats();
    });
  }

  const fbNewCaseBtn = $("triageFbNewCaseBtn");
  if (fbNewCaseBtn) {
    fbNewCaseBtn.addEventListener("click", () => {
      startNewTriageFeedbackCase();
    });
  }

  const fbExportBtn = $("triageFbExportBtn");
  if (fbExportBtn) {
    fbExportBtn.addEventListener("click", () => {
      void exportTriageFeedback();
    });
  }

  const fbOpenBtn = $("triageFbOpenBtn");
  if (fbOpenBtn) {
    fbOpenBtn.addEventListener("click", () => {
      openTriageFeedbackServer();
    });
  }

  const fbUseCurrentQBtn = $("triageFbUseCurrentQBtn");
  if (fbUseCurrentQBtn) {
    fbUseCurrentQBtn.addEventListener("click", () => {
      useCurrentQuestionInFeedback();
    });
  }

  const fbClearBtn = $("triageFbClearBtn");
  if (fbClearBtn) {
    fbClearBtn.addEventListener("click", () => {
      resetTriageFeedbackForm({ keepVet: true, keepCaseId: true });
      clearTriageFeedbackDraft();
      updateTriageFeedbackFlow({ persistDraft: true });
      setTriageFeedbackStatus("Modulo feedback resettato.", "info");
    });
  }

  const fbIssueType = $("triageFbIssueType");
  if (fbIssueType) {
    fbIssueType.addEventListener("change", () => {
      if (!isQuestionRelatedIssueType(fbIssueType.value)) return;
      const q = $("triageFbQuestionText");
      if (!q || q.value.trim()) return;
      const label = currentQuestionLabel();
      if (label) q.value = label;
    });
  }

  const onFeedbackFormChange = () => {
    updateTriageFeedbackFlow({ persistDraft: true });
  };
  const flowFieldIds = [...TRIAGE_FEEDBACK_DRAFT_FIELDS, "triageFbEntryName", "triageFbSectionName"];
  for (const fieldId of flowFieldIds) {
    const el = $(fieldId);
    if (!el) continue;
    el.addEventListener("input", onFeedbackFormChange);
    el.addEventListener("change", onFeedbackFormChange);
  }

  const fbNotes = $("triageFbNotes");
  if (fbNotes) {
    fbNotes.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "enter") {
        e.preventDefault();
        void saveTriageFeedback("manual");
      }
    });
  }

  $("copyMdBtn").addEventListener("click", async () => {
    const entry = state.normalized.find((e) => e.idx === state.activeIndex);
    if (!entry) return;
    await copyToClipboard(toMarkdown(entry));
    const btn = $("copyMdBtn");
    const prev = btn.textContent;
    btn.textContent = "Copiato!";
    setTimeout(() => (btn.textContent = prev), 900);
  });

  const aboutModal = $("aboutModal");
  const aboutDialog = aboutModal?.querySelector("[role='dialog']");
  let aboutReturnFocus = null;

  const closeAboutModal = () => {
    if (!aboutModal || aboutModal.hidden) return;
    aboutModal.hidden = true;
    const target = aboutReturnFocus;
    aboutReturnFocus = null;
    if (target?.isConnected) target.focus();
  };

  $("aboutBtn").addEventListener("click", () => {
    aboutReturnFocus = document.activeElement;
    aboutModal.hidden = false;
    setTimeout(() => {
      const closeBtn = aboutModal.querySelector("button[data-close]");
      (closeBtn || aboutDialog)?.focus();
    }, 0);
  });
  aboutModal.addEventListener("click", (e) => {
    const target = e.target;
    if (target?.dataset?.close) closeAboutModal();
  });
  document.addEventListener("keydown", (e) => {
    if (!aboutModal.hidden) {
      if (e.key === "Escape") {
        e.preventDefault();
        closeAboutModal();
        return;
      }
      if (e.key === "Tab") {
        const focusable = [...aboutModal.querySelectorAll(
          'button:not([disabled]), a[href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
        )].filter((el) => !el.hidden && el.getClientRects().length > 0);
        if (!focusable.length) {
          e.preventDefault();
          aboutDialog?.focus();
          return;
        }
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
      return;
    }

    const tag = (e.target?.tagName || "").toLowerCase();
    const typingContext = tag === "input" || tag === "textarea" || e.target?.isContentEditable;
    const slashShortcut = e.key === "/" && !typingContext;
    const commandShortcut = (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k";

    if (slashShortcut || commandShortcut) {
      e.preventDefault();
      if ($("panelSearch")?.hidden) $("tabBtnSearch")?.click();
      $("queryInput").focus();
      $("queryInput").select();
      return;
    }
  });
}

function moveActive(delta) {
  const results = state.lastResults ?? [];
  if (!results.length) return;
  const currentPos = results.findIndex((r) => r.entry.idx === state.activeIndex);
  const nextPos =
    currentPos === -1
      ? delta > 0
        ? 0
        : results.length - 1
      : (currentPos + delta + results.length) % results.length;
  const next = results[nextPos]?.entry?.idx;
  if (next == null) return;
  selectEntry(next);
  setTimeout(() => {
    const el = $("resultsList").querySelector(`[data-idx="${next}"]`);
    el?.scrollIntoView({ block: "nearest" });
  }, 0);
}

async function main() {
  installHandlers();
  applyRuntimePresentation();
  // syncUiToState() imposta state.datasetUrl: DEVE precedere loadDatabase().
  syncUiToState();
  // Avvia SUBITO il caricamento del dataset (contenuto principale): non farlo bloccare
  // dietro refresh pazienti/feedback/service worker.
  const dbReady = loadDatabase(state.datasetUrl);

  setActivePatientId(readLocalValue(TRIAGE_ACTIVE_PATIENT_KEY), false);
  setActiveCaseId(readLocalValue(TRIAGE_ACTIVE_CASE_KEY), false);
  resetTriageFeedbackForm({ keepVet: true, keepCaseId: true, refreshFlow: false });
  ensureTriageFeedbackCaseId(false);
  restoreTriageFeedbackDraft();
  updateTriageFeedbackFlow({ persistDraft: false });
  if (APP_RUNTIME.useServerApi) {
    setTriageFeedbackStatus("Compila il modulo e salva: i feedback vengono inviati al server (fallback locale se offline).", "info");
  } else {
    setTriageFeedbackStatus("Modalita mobile/offline: feedback, pazienti e casi vengono salvati in locale sul dispositivo.", "info");
  }

  await dbReady; // dataset pronto -> render principale e focus
  $("queryInput").focus();

  // Inizializzazioni secondarie (non bloccano il primo render)
  // Flush della coda offline PRIMA del primo download, per non perdere i record pending_sync.
  await flushPendingSyncRecords();
  await refreshPatientsAndDashboard({ silent: true, syncForm: true });
  startDashboardAutoRefresh();
  window.addEventListener("online", () => {
    void flushPendingSyncRecords();
  });
  await refreshTriageFeedbackCounter();
  await registerAppServiceWorker();
}

main().catch((e) => {
  $("metaLeft").textContent = `Errore: ${e?.message || e}`;
  hideLoading();
});

// ── Tab panel switching: move results/detail between search and triage grids ──
(function setupTabPanelRelay() {
  const searchGrid = document.querySelector("#panelSearch .grid");
  const triageGrid = document.getElementById("triageResultsGrid");
  const resultsPanel = document.querySelector(".panel-results");
  const detailPanel = document.querySelector(".panel-detail");

  if (!searchGrid || !triageGrid || !resultsPanel || !detailPanel) return;

  function moveToSearch() {
    if (!searchGrid.contains(resultsPanel)) {
      searchGrid.appendChild(resultsPanel);
      searchGrid.appendChild(detailPanel);
    }
  }

  function moveToTriage() {
    if (!triageGrid.contains(resultsPanel)) {
      triageGrid.appendChild(resultsPanel);
      triageGrid.appendChild(detailPanel);
    }
  }

  const tabSearch = document.getElementById("tabBtnSearch");
  const tabTriage = document.getElementById("tabBtnTriage");
  if (tabSearch) tabSearch.addEventListener("click", moveToSearch);
  if (tabTriage) tabTriage.addEventListener("click", moveToTriage);
  document.addEventListener("vetapp:tabchange", (event) => {
    if (event?.detail?.tab === "triage") moveToTriage();
    else if (event?.detail?.tab === "search") moveToSearch();
  });
})();
