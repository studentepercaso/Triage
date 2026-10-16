#!/usr/bin/env node
/**
 * Regressioni di sicurezza del motore triage.
 *
 * Verifica esclusivamente invarianti logici riproducibili (parser, matching e
 * mutazioni di stato). Non e' una validazione clinica o diagnostica.
 */
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = __dirname;

function loadHarness() {
  let source = fs.readFileSync(path.join(ROOT, "web", "app.js"), "utf8");
  source = source.replace(/main\(\)\.catch\([\s\S]*$/, "");
  source += `
globalThis.__clinicalRegression = {
  state,
  normalizeEntries,
  normalizeSymptomText,
  parseClinicalSymptomInput,
  canonicalizeSymptomToken,
  buildSymptomMatchTokens,
  hasSymptom,
  matchesInitialSymptom,
  filterInitialTriageCandidates,
  filterByManualSymptomCandidates,
  resolveManualSymptomCandidates,
  scoreMatch,
  computeInteractiveWeightedScore,
  scoreInteractiveEntries,
  ensurePathologyProfiles,
  recordInteractiveSymptomOutcome,
  recordManualSymptomEvidence,
  recordInteractiveExamOutcome,
  detectTriageRedFlags,
  isTriageExcludedEntry,
  summarizeTriageClosureStats,
};\n`;
  const sandbox = {
    console,
    module: {},
    require,
    process,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    document: { getElementById: () => null },
  };
  sandbox.globalThis = sandbox;
  sandbox.self = sandbox;
  vm.createContext(sandbox);
  vm.runInContext(source, sandbox, { filename: "web/app.js" });
  return sandbox.__clinicalRegression;
}

let failures = 0;
function check(name, condition, detail = "") {
  const ok = !!condition;
  console.log(`${ok ? "[ OK ]" : "[FAIL]"} ${name}${detail ? ` -> ${detail}` : ""}`);
  if (!ok) failures += 1;
}

function includesAll(values, expected) {
  const set = new Set(values || []);
  return expected.every((value) => set.has(value));
}

function disjoint(a, b) {
  const right = new Set(b || []);
  return !(a || []).some((value) => right.has(value));
}

const h = loadHarness();

// A0) Canonicalizzazione stabile: sinonimi equivalenti convergono a un solo
// concetto e una seconda normalizzazione non distrugge gli underscore.
for (const surface of ["perdita di peso", "calo ponderale", "dimagrimento"]) {
  const once = h.normalizeSymptomText(surface);
  const twice = h.normalizeSymptomText(once);
  const surfaceParsed = h.parseClinicalSymptomInput(surface);
  check(`peso canonico: ${surface}`, once === "perdita_peso", once);
  check(`normalizzazione idempotente: ${surface}`, twice === once, `${once} -> ${twice}`);
  check(
    `peso produce una sola evidenza: ${surface}`,
    surfaceParsed.presentMatchTokens.length === 1 && surfaceParsed.presentMatchTokens[0] === "perdita_peso",
    JSON.stringify(surfaceParsed.presentMatchTokens)
  );
}

let parsed = h.parseClinicalSymptomInput("CKD");
check(
  "CKD preserva il concetto composto a 3 parti",
  parsed.presentMatchTokens.length === 1 && parsed.presentMatchTokens[0] === "malattia_renale_cronica",
  JSON.stringify(parsed.presentMatchTokens)
);
parsed = h.parseClinicalSymptomInput("AKI");
check(
  "AKI preserva il concetto composto a 3 parti",
  parsed.presentMatchTokens.length === 1 && parsed.presentMatchTokens[0] === "danno_renale_acuto",
  JSON.stringify(parsed.presentMatchTokens)
);

for (const term of ["starnuti", "rinite", "disuria", "stranguria", "ematuria", "pustole", "croste", "congiuntiva"]) {
  const tokens = h.parseClinicalSymptomInput(term).presentMatchTokens;
  check(`alias non distruttivo: ${term}`, tokens.length === 1 && tokens[0] === term, JSON.stringify(tokens));
}
check("scolo nasale resta distinto dalla rinite", h.normalizeSymptomText("scolo nasale") === "scolo_nasale");

// Fuzzy conservativo: una sola correzione clinica inequivoca, mai una lista
// di alternative trasformata accidentalmente in una query AND.
h.state.symptomDf = new Map([
  ["febbre", 44],
  ["fibre", 20],
  ["tendine", 18],
  ["tensione", 17],
]);
check(
  "fuzzy univoco febre -> febbre",
  JSON.stringify(h.buildSymptomMatchTokens("febre")) === JSON.stringify(["febbre"]),
  JSON.stringify(h.buildSymptomMatchTokens("febre"))
);
check(
  "fuzzy ambiguo tensine resta fail-safe",
  JSON.stringify(h.buildSymptomMatchTokens("tensine")) === JSON.stringify(["tensine"]),
  JSON.stringify(h.buildSymptomMatchTokens("tensine"))
);

// A) Parser polarizzato: i token presenti e assenti devono essere disgiunti.
parsed = h.parseClinicalSymptomInput("vomito senza diarrea");
check("negazione segmentata: vomito presente", parsed.presentMatchTokens.includes("vomito"));
check("negazione segmentata: diarrea assente", parsed.negatedTokens.includes("diarrea"));
check("negazione segmentata: set disgiunti", disjoint(parsed.presentMatchTokens, parsed.negatedTokens));
check("cue di negazione non diventa sintomo", !parsed.presentMatchTokens.includes("senza"));

parsed = h.parseClinicalSymptomInput("nessuna tosse ma dispnea");
check("avversativa chiude la negazione", parsed.negatedTokens.includes("tosse") && parsed.presentMatchTokens.includes("dispnea"));

parsed = h.parseClinicalSymptomInput("dispnea assente");
check("negazione postposta", parsed.negatedTokens.includes("dispnea") && !parsed.presentMatchTokens.includes("dispnea"));

for (const phrase of [
  "assenza di vomito con diarrea",
  "nessun vomito mentre diarrea presente",
  "vomito non rilevato con diarrea",
  "vomito non osservato con diarrea",
  "vomito non evidenziato con diarrea",
  "vomito non riferito con diarrea",
]) {
  const scoped = h.parseClinicalSymptomInput(phrase);
  check(
    `scope negazione: ${phrase}`,
    scoped.negatedTokens.includes("vomito") && scoped.presentMatchTokens.includes("diarrea") && !scoped.presentMatchTokens.includes("vomito"),
    `presenti=${JSON.stringify(scoped.presentMatchTokens)} assenti=${JSON.stringify(scoped.negatedTokens)}`
  );
}

parsed = h.parseClinicalSymptomInput("dolore");
check("dolore non contiene falsamente la durata ore", parsed.duration === "unknown", parsed.duration);

parsed = h.parseClinicalSymptomInput("dolore cronico da mesi");
check("durata cronica raggruppata", parsed.duration === "chronic", parsed.duration);
check("metadati temporali esclusi dai sintomi", !includesAll(parsed.presentMatchTokens, ["mesi"]));

parsed = h.parseClinicalSymptomInput("vomito da 3 mesi");
check("durata quantitativa 3 mesi", parsed.duration === "chronic", parsed.duration);
check("numero e mesi non diventano sintomi", !parsed.presentMatchTokens.some((token) => /3|mesi/.test(token)), JSON.stringify(parsed.presentMatchTokens));

parsed = h.parseClinicalSymptomInput("vomito da 2 settimane");
check("durata quantitativa 2 settimane riconosciuta", parsed.duration !== "unknown", parsed.duration);
check("numero e settimane non diventano sintomi", !parsed.presentMatchTokens.some((token) => /2|settimane/.test(token)), JSON.stringify(parsed.presentMatchTokens));

parsed = h.parseClinicalSymptomInput("vomito <48h");
check("durata <48h riconosciuta come acuta", parsed.duration === "acute", parsed.duration);
check("48h non diventa sintomo", !parsed.presentMatchTokens.some((token) => /48|ore/.test(token)));

parsed = h.parseClinicalSymptomInput("PU/PD");
check("PU/PD espanso in due concetti", includesAll(parsed.presentMatchTokens, ["poliuria", "polidipsia"]));

parsed = h.parseClinicalSymptomInput("V- D+");
check("V- D+ conserva polarita", parsed.negatedTokens.includes("vomito") && parsed.presentMatchTokens.includes("diarrea"));
check("V- D+ resta disgiunto", disjoint(parsed.presentMatchTokens, parsed.negatedTokens));

parsed = h.parseClinicalSymptomInput("no v/d");
check("no v/d nega entrambi i segni", includesAll(parsed.negatedTokens, ["vomito", "diarrea"]));
check("v/d senza polarita resta fail-safe", h.parseClinicalSymptomInput("v/d").presentMatchTokens.length === 0);

for (const term of ["tachipnea", "ascite", "ulcere", "ipertermia"]) {
  check(`alias specifico conservato: ${term}`, h.canonicalizeSymptomToken(term) === term);
}

// B) Corpus clinico separato dalle fonti e matching AND/boundary-aware.
const syntheticDb = {
  voci: [
    {
      nome: "Caso con vomito e diarrea",
      nome_originale: "Caso con vomito e diarrea",
      tipo_contenuto: "disease",
      sezioni: {
        SEGNI_CLINICI: "Vomito e diarrea.",
        FONTI_ESTERNE: "ACVIM Guidelines sul coma.",
      },
      testo_completo: "[SEGNI_CLINICI]\nVomito e diarrea.\n[FONTI_ESTERNE]\nACVIM Guidelines sul coma.",
    },
    {
      nome: "Caso con solo vomito",
      nome_originale: "Caso con solo vomito",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Vomito episodico." },
      testo_completo: "[SEGNI_CLINICI]\nVomito episodico.",
    },
    {
      nome: "Caso con solo diarrea",
      nome_originale: "Caso con solo diarrea",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Diarrea episodica." },
      testo_completo: "[SEGNI_CLINICI]\nDiarrea episodica.",
    },
    {
      nome: "Malattia renale cronica",
      nome_originale: "Chronic kidney disease",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Poliuria, polidipsia e perdita di peso." },
      testo_completo: "[SEGNI_CLINICI]\nPoliuria, polidipsia e perdita di peso.",
    },
    {
      nome: "Danno renale acuto",
      nome_originale: "Acute kidney injury",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Vomito e anoressia." },
      testo_completo: "[SEGNI_CLINICI]\nVomito e anoressia.",
    },
    {
      nome: "Parole renali sparse",
      nome_originale: "Scattered renal words",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Danno tissutale. Patologia renale. Decorso acuto." },
      testo_completo: "[SEGNI_CLINICI]\nDanno tissutale. Patologia renale. Decorso acuto.",
    },
    {
      nome: "Carcinoma cutaneo",
      nome_originale: "Carcinoma cutaneo",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Nodulo cutaneo." },
      testo_completo: "[SEGNI_CLINICI]\nNodulo cutaneo.",
    },
    {
      nome: "Coma metabolico",
      nome_originale: "Coma metabolico",
      tipo_contenuto: "disease",
      sezioni: { SEGNI_CLINICI: "Coma." },
      testo_completo: "[SEGNI_CLINICI]\nComa.",
    },
  ],
};
const { normalized } = h.normalizeEntries(syntheticDb);
console.log(`       (voci sintetiche: ${normalized.map((entry) => entry.name).join(" | ")})`);
const both = normalized.find((entry) => entry.name === "Caso con vomito e diarrea");
const onlyVomiting = normalized.find((entry) => entry.name === "Caso con solo vomito");
const onlyDiarrhea = normalized.find((entry) => entry.name === "Caso con solo diarrea");
const chronicKidney = normalized.find((entry) => entry.name === "Malattia renale cronica");
const acuteKidney = normalized.find((entry) => entry.name === "Danno renale acuto");
const scatteredKidneyWords = normalized.find((entry) => entry.name === "Parole renali sparse");
const carcinoma = normalized.find((entry) => entry.name === "Carcinoma cutaneo");
const coma = normalized.find((entry) => entry.name === "Coma metabolico");

check("multi-sintomo AND: scheda completa inclusa", h.matchesInitialSymptom(both, "vomito diarrea", ["vomito", "diarrea"]));
check("multi-sintomo AND: scheda parziale esclusa", !h.matchesInitialSymptom(onlyVomiting, "vomito diarrea", ["vomito", "diarrea"]));
check("CKD trova il nome canonico composto", h.matchesInitialSymptom(chronicKidney, "CKD", ["malattia_renale_cronica"]));
check("AKI trova il nome canonico composto", h.matchesInitialSymptom(acuteKidney, "AKI", ["danno_renale_acuto"]));
check("composto non accetta parole sparse", !h.matchesInitialSymptom(scatteredKidneyWords, "AKI", ["danno_renale_acuto"]));

const negatedInitial = h.parseClinicalSymptomInput("senza vomito con diarrea");
const negationSafeCandidates = h.filterInitialTriageCandidates(normalized, negatedInitial.presentMatchTokens);
check(
  "negazione iniziale non elimina hard candidati con il segno negato",
  negationSafeCandidates.includes(both) && negationSafeCandidates.includes(onlyDiarrhea),
  negationSafeCandidates.map((entry) => entry.name).join(" | ")
);
check("coma non corrisponde a carcinoma", !h.hasSymptom(carcinoma, "coma", { strict: false }));
check("coma corrisponde al token intero", h.hasSymptom(coma, "coma", { strict: false }));
check("score testuale boundary-aware", h.scoreMatch("carcinoma cutaneo", "coma") === 0);
check("score testuale consente prefisso di parola", h.scoreMatch("stato comatoso", "coma") > 0);
check("[FONTI_ESTERNE] escluso da fullSearch", !both.fullSearch.includes("guidelines") && !both.fullSearch.includes("acvim"));
check("[FONTI_ESTERNE] escluso dal corpus sezioni", !both.sectionsConcatSearch.includes("guidelines"));
check("bibliografia non genera sintomo", !h.hasSymptom(both, "guidelines", { strict: false }));

// C) Risposte interattive ed esami: aggiornano evidenza senza hard pruning.
const interactive = {
  candidateIdxs: [1, 2, 3],
  asked: new Set(),
  present: [],
  presentNorms: new Set(),
  absent: [],
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(),
};
const originalCandidates = JSON.stringify(interactive.candidateIdxs);
h.recordInteractiveSymptomOutcome(interactive, { kind: "token", norm: "diarrea", label: "diarrea" }, "yes");
check("risposta sintomo non elimina candidati", JSON.stringify(interactive.candidateIdxs) === originalCandidates);
check("risposta si registra presenza", interactive.presentNorms.has("diarrea") && !interactive.absentNorms.has("diarrea"));
h.recordInteractiveSymptomOutcome(interactive, { kind: "token", norm: "diarrea", label: "diarrea" }, "no");
check("cambio risposta mantiene set disgiunti", interactive.absentNorms.has("diarrea") && !interactive.presentNorms.has("diarrea"));
check("cambio risposta non elimina candidati", JSON.stringify(interactive.candidateIdxs) === originalCandidates);
h.recordInteractiveExamOutcome(interactive, "ecografia addominale", "Ecografia addominale", "no");
check("esito esame non elimina candidati", JSON.stringify(interactive.candidateIdxs) === originalCandidates);
check("esito esame marcato come documentale", interactive.asked.has("exam:ecografia addominale"));

const likelyDiarrhea = {
  idx: 9101,
  name: "Profilo diarrea probabile",
  nameSearch: "profilo diarrea probabile",
  signsText: "diarrea",
  symptomTokenSet: new Set(["diarrea"]),
  pathologyProfile: {
    symptomLikelihoodByNorm: { diarrea: { likelihood: 0.84, tier: "cardinal" } },
    cardinalSymptoms: ["diarrea"],
    secondarySymptoms: [],
    differentialSymptoms: [],
    discriminatingExams: [],
    prevalenceBias: 0,
    durationHint: "unknown",
  },
};
const unlikelyDiarrhea = {
  idx: 9102,
  name: "Profilo diarrea improbabile",
  nameSearch: "profilo diarrea improbabile",
  signsText: "",
  symptomTokenSet: new Set(),
  pathologyProfile: {
    symptomLikelihoodByNorm: {},
    cardinalSymptoms: [],
    secondarySymptoms: [],
    differentialSymptoms: [],
    discriminatingExams: [],
    prevalenceBias: 0,
    durationHint: "unknown",
  },
};
h.state.symptomDf = new Map([["diarrea", 50]]);
h.state.symptomN = 100;
h.state.interactive = {
  active: true,
  species: "all",
  age: "all",
  sex: "all",
  durationBucket: "unknown",
  firstSymptom: "",
  firstSymptomTokens: [],
  candidateIdxs: [likelyDiarrhea.idx, unlikelyDiarrhea.idx],
  asked: new Set(),
  present: [],
  presentNorms: new Set(),
  absent: [],
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(),
};
const rankCandidatesBefore = JSON.stringify(h.state.interactive.candidateIdxs);
h.recordInteractiveSymptomOutcome(h.state.interactive, { kind: "token", norm: "diarrea", label: "diarrea" }, "yes");
const positiveRank = h.scoreInteractiveEntries([likelyDiarrhea, unlikelyDiarrhea]).results;
check("evidenza positiva aggiorna il ranking", positiveRank[0]?.entry?.idx === likelyDiarrhea.idx, positiveRank.map((item) => `${item.entry.name}:${item.probability.toFixed(2)}`).join(" | "));
check("ranking positivo senza pruning", JSON.stringify(h.state.interactive.candidateIdxs) === rankCandidatesBefore);
h.recordInteractiveSymptomOutcome(h.state.interactive, { kind: "token", norm: "diarrea", label: "diarrea" }, "no");
const negativeRank = h.scoreInteractiveEntries([likelyDiarrhea, unlikelyDiarrhea]).results;
check("evidenza negativa inverte il ranking", negativeRank[0]?.entry?.idx === unlikelyDiarrhea.idx, negativeRank.map((item) => `${item.entry.name}:${item.probability.toFixed(2)}`).join(" | "));
check("ranking negativo senza pruning", JSON.stringify(h.state.interactive.candidateIdxs) === rankCandidatesBefore);

const manualEvidence = {
  candidateIdxs: [1, 2],
  firstSymptomTokens: ["vomito"],
  asked: new Set(),
  present: ["vomito"],
  presentNorms: new Set(["vomito"]),
  absent: [],
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(),
};
const manualVomiting = h.parseClinicalSymptomInput("vomito");
h.recordManualSymptomEvidence(manualEvidence, manualVomiting, "no", 1);
check(
  "manuale no rimuove la presenza opposta",
  manualEvidence.absentNorms.has("vomito") && !manualEvidence.presentNorms.has("vomito") && !manualEvidence.firstSymptomTokens.includes("vomito")
);
h.recordManualSymptomEvidence(manualEvidence, manualVomiting, "yes", 1);
check(
  "manuale yes rimuove l'assenza opposta",
  manualEvidence.presentNorms.has("vomito") && !manualEvidence.absentNorms.has("vomito")
);
check("evidenze manuali sempre disgiunte", disjoint([...manualEvidence.presentNorms], [...manualEvidence.absentNorms]));

const manualCompound = {
  firstSymptomTokens: [],
  asked: new Set(),
  present: [],
  presentNorms: new Set(),
  absent: [],
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(),
};
const manualCkd = h.parseClinicalSymptomInput("CKD");
h.recordManualSymptomEvidence(manualCompound, manualCkd, "yes", 1);
h.recordManualSymptomEvidence(manualCompound, manualCkd, "no", 1);
check(
  "manuale composto yes->no rimuove il chip presente",
  manualCompound.present.length === 0 && manualCompound.absent.length === 1 && manualCompound.absent[0] === "non malattia renale cronica",
  `present=${JSON.stringify(manualCompound.present)} absent=${JSON.stringify(manualCompound.absent)}`
);
h.recordManualSymptomEvidence(manualCompound, manualCkd, "yes", 1);
check(
  "manuale composto no->yes rimuove il chip assente",
  manualCompound.absent.length === 0 && manualCompound.present.length === 1 && manualCompound.present[0] === "malattia renale cronica",
  `present=${JSON.stringify(manualCompound.present)} absent=${JSON.stringify(manualCompound.absent)}`
);

const manualCandidateCorpus = [both, both, both, ...Array(9).fill(carcinoma)];
const positiveManualFilter = h.filterByManualSymptomCandidates(
  manualCandidateCorpus,
  "diarrea senza vomito",
  ["diarrea"],
  ["vomito"]
);
check(
  "parte negata manuale non entra nel filtro hard",
  positiveManualFilter.applied && positiveManualFilter.candidates.length === 3,
  `${positiveManualFilter.applied}:${positiveManualFilter.candidates.length}`
);
const manualNoCandidates = h.resolveManualSymptomCandidates(manualCandidateCorpus, positiveManualFilter, "no");
check(
  "manuale Assente non elimina candidati",
  manualNoCandidates.length === manualCandidateCorpus.length && manualNoCandidates.every((entry, idx) => entry === manualCandidateCorpus[idx]),
  `${manualCandidateCorpus.length}->${manualNoCandidates.length}`
);
const manualYesCandidates = h.resolveManualSymptomCandidates(manualCandidateCorpus, positiveManualFilter, "yes");
check("manuale Presente conserva il filtro prudenziale", manualYesCandidates.length === 3, `${manualCandidateCorpus.length}->${manualYesCandidates.length}`);

const pureNegativeParsed = h.parseClinicalSymptomInput("assenza di vomito");
const pureNegativeFilter = h.filterByManualSymptomCandidates(
  manualCandidateCorpus,
  "assenza di vomito",
  pureNegativeParsed.presentMatchTokens,
  pureNegativeParsed.negatedTokens
);
const pureNegativeCandidates = h.resolveManualSymptomCandidates(manualCandidateCorpus, pureNegativeFilter, "yes");
const pureNegativeEvidence = {
  firstSymptomTokens: [], asked: new Set(), present: [], presentNorms: new Set(),
  absent: [], absentNorms: new Set(), tokenWeightByNorm: new Map(),
};
h.recordManualSymptomEvidence(pureNegativeEvidence, pureNegativeParsed, "yes", 1);
check(
  "manuale solo negato non attiva filtro hard",
  !pureNegativeFilter.applied && pureNegativeCandidates.length === manualCandidateCorpus.length,
  `${pureNegativeFilter.applied}:${manualCandidateCorpus.length}->${pureNegativeCandidates.length}`
);
check(
  "manuale solo negato registra esclusivamente assenza",
  pureNegativeEvidence.presentNorms.size === 0 && pureNegativeEvidence.absentNorms.has("vomito"),
  `present=${JSON.stringify([...pureNegativeEvidence.presentNorms])} absent=${JSON.stringify([...pureNegativeEvidence.absentNorms])}`
);

// Il numero di esami testuali disponibili non e' una prevalenza e non deve
// spostare il ranking a parita di tutte le altre evidenze.
h.state.interactive = {
  species: "all",
  age: "all",
  sex: "all",
  durationBucket: "unknown",
  firstSymptom: "",
  firstSymptomTokens: [],
  presentNorms: new Set(),
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(),
};
const profileBase = {
  symptomLikelihoodByNorm: {},
  cardinalSymptoms: [],
  secondarySymptoms: [],
  differentialSymptoms: [],
  prevalenceBias: 0,
  durationHint: "unknown",
};
const scoreWithoutExams = h.computeInteractiveWeightedScore({ pathologyProfile: { ...profileBase, discriminatingExams: [] } });
const scoreWithManyExams = h.computeInteractiveWeightedScore({ pathologyProfile: { ...profileBase, discriminatingExams: Array(20).fill({ norm: "esame" }) } });
check("numero di esami non genera bonus di ranking", Math.abs(scoreWithoutExams - scoreWithManyExams) < 1e-12, `${scoreWithoutExams} vs ${scoreWithManyExams}`);

// D) Red flag: solo segni presenti, con coma incluso.
h.state.interactive = { firstSymptom: "dispnea assente", present: [] };
check("red flag negation-aware", h.detectTriageRedFlags([]).emergency === false);
h.state.interactive = { firstSymptom: "coma", present: [] };
const comaFlag = h.detectTriageRedFlags([]);
check("coma attiva red flag", comaFlag.emergency && comaFlag.labels.some((label) => label.includes("coscienza")));
h.state.interactive = { firstSymptom: "carcinoma", present: [] };
check("carcinoma non attiva red flag coma", h.detectTriageRedFlags([]).emergency === false);
h.state.interactive = { firstSymptom: "nessun coma ma vomito", present: [] };
check("coma negato non attiva red flag", h.detectTriageRedFlags([]).emergency === false);
h.state.interactive = { firstSymptom: "paresi acuta", present: [] };
check("paresi acuta conserva il contesto red flag", h.detectTriageRedFlags([]).emergency === true);
h.state.interactive = { firstSymptom: "paresi acuta non rilevata", present: [] };
check("paresi acuta negata non attiva red flag", h.detectTriageRedFlags([]).emergency === false);

const redFlagLiterals = [
  "dispnea", "distress respiratorio", "difficolta respiratoria", "cianosi",
  "collasso", "sincope", "svenimento",
  "coma", "incoscienza", "stupor",
  "convulsioni", "stato epilettico", "crisi epilettica",
  "emorragia", "sanguinamento", "epistassi", "ematochezia", "melena", "ematemesi",
  "shock",
  "dilatazione gastrica", "volvolo", "gdv", "distensione addominale",
  "anuria", "ostruzione uretrale", "blocco urinario", "globo vescicale",
  "distocia", "parto",
  "trauma", "politrauma", "investimento",
  "tossicosi", "avvelenamento", "intossicazione",
  "ittero",
  "colpo di calore", "ipertermia", "ipotermia",
  "paralisi", "paresi acuta", "paraplegia",
];
for (const literal of redFlagLiterals) {
  h.state.interactive = { firstSymptom: literal, present: [] };
  check(`red flag positiva: ${literal}`, h.detectTriageRedFlags([]).emergency === true);
  h.state.interactive = { firstSymptom: `assenza di ${literal}`, present: [] };
  check(`red flag negata: ${literal}`, h.detectTriageRedFlags([]).emergency === false);
}
for (const phrase of [
  "stato epilettico non rilevato",
  "distensione addominale non osservata",
  "blocco urinario non evidenziato",
  "colpo di calore non riferito",
]) {
  h.state.interactive = { firstSymptom: phrase, present: [] };
  check(`red flag multiword postposta negata: ${phrase}`, h.detectTriageRedFlags([]).emergency === false);
}

// E) Prove sul dataset reale: impediscono che test solo sintetici mascherino
// regressioni di estrazione o di compatibilita con i nomi effettivi.
const realDbPath = path.join(
  ROOT,
  "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
);
const realDb = JSON.parse(fs.readFileSync(realDbPath, "utf8"));
const { normalized: realNormalized } = h.normalizeEntries(realDb);
h.state.normalized = realNormalized;
h.state.entryByIdx = new Map(realNormalized.map((entry) => [entry.idx, entry]));
h.state.symptomN = realNormalized.length;
const realDf = new Map();
for (const entry of realNormalized) {
  for (const token of entry.symptomTokenSet ?? []) realDf.set(token, (realDf.get(token) ?? 0) + 1);
}
h.state.symptomDf = realDf;
h.ensurePathologyProfiles();
const realEligible = realNormalized.filter((entry) => !h.isTriageExcludedEntry(entry));

const realWeightLoss = h.filterInitialTriageCandidates(realEligible, ["perdita_peso"]);
check("dataset reale: perdita peso produce candidati", realWeightLoss.length > 0, `${realWeightLoss.length}/${realEligible.length}`);
check("dataset reale: perdita peso non diventa filtro universale", realWeightLoss.length < realEligible.length, `${realWeightLoss.length}/${realEligible.length}`);

const realCkd = h.filterInitialTriageCandidates(realEligible, h.parseClinicalSymptomInput("CKD").presentMatchTokens);
const realAki = h.filterInitialTriageCandidates(realEligible, h.parseClinicalSymptomInput("AKI").presentMatchTokens);
check(
  "dataset reale: CKD include Malattia renale cronica",
  realCkd.some((entry) => /malattia renale cronica/i.test(entry.name) || /chronic kidney disease/i.test(entry.nameOriginal)),
  realCkd.slice(0, 6).map((entry) => entry.name).join(" | ")
);
check(
  "dataset reale: AKI include Danno renale acuto",
  realAki.some((entry) => /danno renale acuto/i.test(entry.name) || /acute kidney injury/i.test(entry.nameOriginal)),
  realAki.slice(0, 6).map((entry) => entry.name).join(" | ")
);
const akiTokens = h.parseClinicalSymptomInput("AKI").presentMatchTokens;
h.state.interactive = {
  active: true,
  species: "all",
  age: "all",
  sex: "all",
  durationBucket: "unknown",
  firstSymptom: "AKI",
  firstSymptomTokens: akiTokens,
  candidateIdxs: realAki.map((entry) => entry.idx),
  asked: new Set(akiTokens),
  present: [],
  presentNorms: new Set(),
  absent: [],
  absentNorms: new Set(),
  tokenWeightByNorm: new Map(akiTokens.map((token) => [token, 1])),
};
const realAkiRank = h.scoreInteractiveEntries(realAki).results;
check(
  "dataset reale: AKI mette Danno renale acuto al primo posto",
  (/danno renale acuto/i.test(realAkiRank[0]?.entry?.name ?? "") || /acute kidney injury/i.test(realAkiRank[0]?.entry?.nameOriginal ?? "")) &&
    (realAkiRank.length < 2 || realAkiRank[0].probability > realAkiRank[1].probability),
  realAkiRank.map((item) => `${item.entry.name}:${item.probability.toFixed(2)}`).join(" | ")
);

const controlledAbbreviations = [
  {
    input: "UTI",
    canonical: "infezione_del_tratto_urinario_inferiore",
    target: /infezione del tratto urinario inferiore/i,
    forbidden: /uretere ectopico/i,
  },
  {
    input: "IVDD",
    canonical: "malattia_del_disco_intervertebrale",
    target: /malattia del disco intervertebrale/i,
    forbidden: /addome acuto|cisti subaracnoidea/i,
  },
  {
    input: "MMVD",
    canonical: "malattia_mixomatosa_della_valvola_mitrale",
    target: /malattia mixomatosa della valvola mitrale/i,
    forbidden: /stenosi aortica/i,
  },
];
for (const item of controlledAbbreviations) {
  const abbreviationTokens = h.parseClinicalSymptomInput(item.input).presentMatchTokens;
  check(
    `abbreviazione controllata ${item.input} -> canonico reale`,
    abbreviationTokens.length === 1 && abbreviationTokens[0] === item.canonical,
    JSON.stringify(abbreviationTokens)
  );
  const candidates = h.filterInitialTriageCandidates(realEligible, abbreviationTokens);
  check(
    `dataset reale: ${item.input} include il target`,
    candidates.some((entry) => item.target.test(entry.name)),
    candidates.slice(0, 8).map((entry) => entry.name).join(" | ")
  );
  check(
    `dataset reale: ${item.input} esclude falsi noti`,
    !candidates.some((entry) => item.forbidden.test(entry.name)),
    candidates.slice(0, 8).map((entry) => entry.name).join(" | ")
  );
  h.state.interactive = {
    active: true,
    species: "all",
    age: "all",
    sex: "all",
    durationBucket: "unknown",
    firstSymptom: item.input,
    firstSymptomTokens: abbreviationTokens,
    candidateIdxs: candidates.map((entry) => entry.idx),
    asked: new Set(abbreviationTokens),
    present: [],
    presentNorms: new Set(),
    absent: [],
    absentNorms: new Set(),
    tokenWeightByNorm: new Map(abbreviationTokens.map((token) => [token, 1])),
  };
  const ranked = h.scoreInteractiveEntries(candidates).results;
  check(
    `dataset reale: ${item.input} mette un target al primo posto`,
    item.target.test(ranked[0]?.entry?.name ?? ""),
    ranked.slice(0, 5).map((row) => `${row.entry.name}:${row.probability.toFixed(2)}`).join(" | ")
  );
}
check("dataset reale: typo febre risolve una sola evidenza", JSON.stringify(h.buildSymptomMatchTokens("febre")) === JSON.stringify(["febbre"]), JSON.stringify(h.buildSymptomMatchTokens("febre")));
check("dataset reale: fuzzy ambiguo non diventa AND", h.buildSymptomMatchTokens("tensine").length === 1, JSON.stringify(h.buildSymptomMatchTokens("tensine")));

// F) Le chiusure legacy alimentano le sole metriche storiche e non possono
// chiudere per inferenza un caso salvato. Chiusure duplicate contano un caso una volta.
const closureSummary = h.summarizeTriageClosureStats(
  [
    { case_id: "case-1", triage_hit_top1: true },
    { case_id: "case-1", triage_hit_top1: false },
    { case_id: "case-2", triage_hit_top1: true },
    { triage_hit_top1: true },
  ],
  [{ case_id: "case-1" }, { case_id: "case-2" }, { case_id: "case-3" }]
);
check("statistiche: casi chiusi distinti", closureSummary.nClosed === 2, JSON.stringify(closureSummary));
check("statistiche: chiusura legacy separata", closureSummary.nLegacyUnlinked === 1, JSON.stringify(closureSummary));
check("statistiche: legacy non chiude casi per inferenza", closureSummary.nPending === 1, JSON.stringify(closureSummary));
check("statistiche: metriche storiche includono tutte le chiusure", closureSummary.nMetricClosures === 4, JSON.stringify(closureSummary));

console.log(`\nRISULTATO: ${failures === 0 ? "TUTTE LE REGRESSIONI LOGICHE OK" : `${failures} FAIL`}`);
process.exit(failures === 0 ? 0 : 1);
