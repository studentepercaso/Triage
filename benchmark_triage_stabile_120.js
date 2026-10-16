#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = __dirname;
const DEFAULT_DB = path.join(ROOT, "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json");
const DEFAULT_REPORT = path.join(ROOT, "REPORT_BENCHMARK_TRIAGE_120_STABILE.md");
const DEFAULT_CASES_OUT = path.join(ROOT, "benchmark_triage_cases_stabile_120.json");
const TARGET_CASES = 120;

const SURFACE_FORMS = Object.freeze({
  vomito: ["vomito", "emesi", "vomitazioni", "vomitto"],
  diarrea: ["diarrea", "feci molli", "scariche liquide", "diarreaa"],
  letargia: ["letargia", "abbattimento", "apatia", "letarggia"],
  febbre: ["febbre", "piressia"],
  ipertermia: ["ipertermia"],
  polidipsia: ["polidipsia", "beve molto", "aumentata sete", "polidpsia"],
  poliuria: ["poliuria", "urina molto", "minzione frequente", "poliurua"],
  dispnea: ["dispnea", "respiro affannoso", "difficolta respiratoria"],
  ematuria: ["ematuria", "sangue nelle urine", "urine con sangue"],
  disuria: ["disuria", "difficolta a urinare", "dissuria"],
  stranguria: ["stranguria", "sforzo a urinare", "stranguriaa"],
  zoppia: ["zoppia", "zoppa"],
  anoressia: ["anoressia"],
  iporessia: ["iporessia", "appetito ridotto", "scarso appetito"],
  disidratazione: ["disidratazione", "disidratato"],
  mucose_secche: ["mucose secche"],
  ittero: ["ittero", "itterizia", "itterica"],
  tachipnea: ["tachipnea", "respirazione rapida"],
});

function parseArgs(argv) {
  const out = {
    db: DEFAULT_DB,
    report: DEFAULT_REPORT,
    casesOut: DEFAULT_CASES_OUT,
    target: TARGET_CASES,
  };
  for (let i = 2; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--db" && argv[i + 1]) out.db = path.resolve(ROOT, argv[++i]);
    else if (arg === "--report" && argv[i + 1]) out.report = path.resolve(ROOT, argv[++i]);
    else if (arg === "--cases-out" && argv[i + 1]) out.casesOut = path.resolve(ROOT, argv[++i]);
    else if (arg === "--target" && argv[i + 1]) out.target = Math.max(100, Number(argv[++i]) || TARGET_CASES);
  }
  return out;
}

function loadHarness(appPath) {
  let source = fs.readFileSync(appPath, "utf8");
  source = source.replace(/main\(\)\.catch\([\s\S]*$/, "");
  source += `
globalThis.__triageBenchHarness = {
  state,
  normalizeEntries,
  ensurePathologyProfiles: typeof ensurePathologyProfiles === "function" ? ensurePathologyProfiles : undefined,
  normalizeForSearch,
  normalizeSymptomText,
  parseClinicalSymptomInput,
  extractQueryTokens,
  buildSymptomTokenSet,
  matchesInitialSymptom,
  hasSymptom,
  speciesMatch,
  ageMatch,
  sexMatch,
  isTriageExcludedEntry,
  pickNextQuestion,
  scoreInteractiveEntries,
  filterInitialTriageCandidates,
  filterByManualSymptomCandidates,
  resolveManualSymptomCandidates,
  recordInteractiveSymptomOutcome,
  recordManualSymptomEvidence,
  isActionableQuestionToken,
  isGenericTriageToken,
  isMatchableSymptomToken
};
`;

  const context = {
    console,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    navigator: { clipboard: { writeText: async () => {} } },
    localStorage: { getItem: () => null, setItem: () => {} },
    document: { getElementById: () => null, addEventListener: () => {} },
    fetch: async () => {
      throw new Error("fetch non disponibile nel benchmark");
    },
  };
  vm.createContext(context);
  new vm.Script(source, { filename: appPath }).runInContext(context);
  return context.__triageBenchHarness;
}

function computeSymptomDf(normalized) {
  const df = new Map();
  for (const entry of normalized) {
    const set = entry.symptomTokenSet ?? new Set(entry.symptomTokens ?? []);
    for (const token of set) {
      const t = (token ?? "").toString().trim();
      if (!t) continue;
      df.set(t, (df.get(t) ?? 0) + 1);
    }
  }
  return df;
}

function assertSurfaceFormsRoundTrip(h) {
  const mismatches = [];
  for (const [expected, surfaces] of Object.entries(SURFACE_FORMS)) {
    for (const surface of surfaces) {
      const tokens = h.parseClinicalSymptomInput(surface).presentMatchTokens ?? [];
      if (!tokens.includes(expected)) {
        mismatches.push(`${expected}:${surface}->[${tokens.join(",")}]`);
      }
    }
  }
  if (mismatches.length) {
    throw new Error(`SURFACE_FORMS non allineato al parser: ${mismatches.join(" | ")}`);
  }
}

function pickSurfaceForm(token, seed) {
  const opts = SURFACE_FORMS[token] ?? [token];
  if (!opts.length) return token;
  return opts[Math.abs(seed) % opts.length];
}

function chooseSignalment(entry) {
  const species = entry.species ?? { dog: false, cat: false };
  const age = entry.ageProfile ?? { young: false, adult: false, senior: false };
  const sex = entry.sexProfile ?? { male: false, female: false };

  let speciesFilter = "all";
  if (species.dog && !species.cat) speciesFilter = "dog";
  else if (!species.dog && species.cat) speciesFilter = "cat";

  let ageFilter = "all";
  if (age.young && !age.adult && !age.senior) ageFilter = "young";
  else if (!age.young && age.adult && !age.senior) ageFilter = "adult";
  else if (!age.young && !age.adult && age.senior) ageFilter = "senior";

  let sexFilter = "all";
  if (sex.male && !sex.female) sexFilter = "male";
  else if (!sex.male && sex.female) sexFilter = "female";

  return { speciesFilter, ageFilter, sexFilter };
}

function buildNegativePool(h, normalized) {
  const df = computeSymptomDf(normalized);
  return [...df.entries()]
    .map(([token, freq]) => ({ token, freq }))
    .filter((x) => x.token && !x.token.includes("_"))
    .filter((x) => h.isActionableQuestionToken(x.token))
    .sort((a, b) => b.freq - a.freq || a.token.localeCompare(b.token))
    .slice(0, 180)
    .map((x) => x.token);
}

function uniq(items) {
  const out = [];
  const seen = new Set();
  for (const item of items ?? []) {
    const v = (item ?? "").toString().trim();
    if (!v || seen.has(v)) continue;
    seen.add(v);
    out.push(v);
  }
  return out;
}

function buildStableCases(h, normalized, target) {
  const pool = buildNegativePool(h, normalized);
  const base = normalized
    .filter((entry) => (entry.kind ?? "").toString().toLowerCase() === "disease")
    // un'entry esclusa dal triage non puo mai essere la risposta attesa: non va usata come caso target.
    .filter((entry) => !(typeof h.isTriageExcludedEntry === "function" && h.isTriageExcludedEntry(entry)))
    .filter((entry) => (entry.pathologyProfile?.cardinalSymptoms?.length ?? 0) > 0 || (entry.pathologyProfile?.secondarySymptoms?.length ?? 0) > 1)
    .sort((a, b) => (a.name ?? "").localeCompare(b.name ?? ""));

  const out = [];
  for (const entry of base) {
    const profile = entry.pathologyProfile ?? {};
    const positives = uniq([
      ...(profile.cardinalSymptoms ?? []),
      ...(profile.secondarySymptoms ?? []),
      ...[...(entry.symptomTokenSet ?? new Set())].filter((t) => !t.includes("_")),
    ])
      .filter((t) => h.isActionableQuestionToken(t))
      .slice(0, 8);

    if (positives.length < 2) continue;

    const firstToken = positives[0];
    const additionalTokens = positives.slice(1, 4);
    const tokenSet = entry.symptomTokenSet ?? new Set();
    const negOffset = (entry.idx * 11) % Math.max(1, pool.length);
    const absentTokens = [];
    for (let i = 0; i < pool.length && absentTokens.length < 3; i++) {
      const token = pool[(negOffset + i) % pool.length];
      if (!token || tokenSet.has(token) || positives.includes(token)) continue;
      absentTokens.push(token);
    }
    if (!absentTokens.length) continue;

    const signalment = chooseSignalment(entry);
    out.push({
      id: `S${String(out.length + 1).padStart(3, "0")}`,
      expectedIdx: entry.idx,
      expectedName: entry.name,
      species: signalment.speciesFilter,
      age: signalment.ageFilter,
      sex: signalment.sexFilter,
      firstToken,
      firstSymptom: pickSurfaceForm(firstToken, entry.idx),
      additionalTokens,
      absentTokens,
      additionalSurface: additionalTokens.map((t, i) => pickSurfaceForm(t, entry.idx + i + 1)),
    });

    if (out.length >= target) break;
  }
  return out;
}

function reductionPct(initialCount, finalCount) {
  if (!initialCount) return 0;
  return ((initialCount - finalCount) / initialCount) * 100;
}

function median(values) {
  const arr = [...values].sort((a, b) => a - b);
  if (!arr.length) return 0;
  const mid = Math.floor(arr.length / 2);
  if (arr.length % 2) return arr[mid];
  return (arr[mid - 1] + arr[mid]) / 2;
}

function simulateCase(h, normalized, oneCase) {
  const parsed = h.parseClinicalSymptomInput(oneCase.firstSymptom);
  const firstTokens = uniq(parsed.presentMatchTokens ?? []).filter((t) => h.isMatchableSymptomToken(t));
  const firstNegTokens = uniq(parsed.negatedTokens ?? []).filter((t) => h.isMatchableSymptomToken(t));
  if (!firstTokens.length && !firstNegTokens.length) return null;

  let candidates = normalized.filter(
    (entry) =>
      !h.isTriageExcludedEntry(entry) &&
      h.speciesMatch(entry, oneCase.species) &&
      h.ageMatch(entry, oneCase.age) &&
      h.sexMatch(entry, oneCase.sex)
  );
  if (firstTokens.length) {
    candidates = h.filterInitialTriageCandidates(candidates, firstTokens);
  }
  if (!candidates.length) return null;
  const initialCount = candidates.length;

  const expectedPresent = new Set([oneCase.firstToken, ...(oneCase.additionalTokens ?? [])].filter(Boolean));
  const expectedAbsent = new Set([...(oneCase.absentTokens ?? [])].filter(Boolean));
  const tokenWeightByNorm = new Map();
  const firstWeight = Math.max(0.65, Math.min(1.6, (parsed.severityFactor ?? 1) * (parsed.durationFactor ?? 1)));
  for (const t of firstTokens) tokenWeightByNorm.set(t, firstWeight);
  for (const t of firstNegTokens) tokenWeightByNorm.set(t, Math.max(0.62, firstWeight * 0.9));

  h.state.interactive = {
    active: true,
    species: oneCase.species,
    age: oneCase.age,
    sex: oneCase.sex,
    firstSymptom: oneCase.firstSymptom,
    firstSymptomNorm: parsed.normalizedText,
    firstSymptomTokens: firstTokens,
    durationBucket: parsed.duration ?? "unknown",
    severityLevel: parsed.severity ?? "unknown",
    candidateIdxs: candidates.map((x) => x.idx),
    asked: new Set([...firstTokens, ...firstNegTokens]),
    history: [],
    present: [],
    presentNorms: new Set(),
    absent: firstNegTokens.map((t) => `non ${t}`),
    absentNorms: new Set(firstNegTokens),
    tokenWeightByNorm,
    currentQuestion: null,
    confidenceByIdx: new Map(),
    probabilityByIdx: new Map(),
    logScoreByIdx: new Map(),
  };

  const questionTrace = [];
  let questions = 0;
  let genericQuestions = 0;
  let positiveIgQuestions = 0;
  let monotonic = true;

  for (let step = 0; step < 8 && candidates.length > 1; step++) {
    const scored = h.scoreInteractiveEntries(candidates);
    h.state.interactive.probabilityByIdx = scored.probabilityByIdx;
    const q = h.pickNextQuestion(candidates, h.state.interactive.asked, scored.probabilityByIdx);
    if (!q) break;

    const before = candidates.length;
    let answer = "skip";

    if (expectedPresent.has(q.norm)) answer = "yes";
    else if (expectedAbsent.has(q.norm)) answer = "no";

    h.recordInteractiveSymptomOutcome(h.state.interactive, q, answer);
    questions += 1;
    if (!h.isActionableQuestionToken(q.norm)) genericQuestions += 1;
    if ((q.infoGain ?? 0) > 0) positiveIgQuestions += 1;
    if (candidates.length > before) monotonic = false;
    questionTrace.push({
      label: q.label,
      norm: q.norm,
      answer,
      before,
      after: candidates.length,
      ig: q.infoGain ?? 0,
    });
  }

  for (const token of oneCase.additionalTokens ?? []) {
    if (!token || candidates.length <= 1) continue;
    const before = candidates.length;
    const manualParsed = h.parseClinicalSymptomInput(token);
    const positive = (manualParsed.presentMatchTokens ?? []).filter((item) => h.isMatchableSymptomToken(item));
    const negative = (manualParsed.negatedTokens ?? []).filter((item) => h.isMatchableSymptomToken(item));
    const selected = h.filterByManualSymptomCandidates(candidates, token, positive, negative);
    candidates = h.resolveManualSymptomCandidates(candidates, selected, "yes");
    h.recordManualSymptomEvidence(h.state.interactive, manualParsed, "yes", 1.0);
    h.state.interactive.candidateIdxs = candidates.map((entry) => entry.idx);
    if (candidates.length > before) monotonic = false;
  }

  const finalScore = h.scoreInteractiveEntries(candidates);
  const finalResults = finalScore.results;
  const top3 = finalResults.slice(0, 3);
  const top1Hit = top3[0]?.entry?.idx === oneCase.expectedIdx;
  const top3Hit = top3.some((item) => item.entry?.idx === oneCase.expectedIdx);
  const finalCount = candidates.length;

  return {
    id: oneCase.id,
    expectedIdx: oneCase.expectedIdx,
    expectedName: oneCase.expectedName,
    initialCount,
    finalCount,
    reduction: reductionPct(initialCount, finalCount),
    top1Hit,
    top3Hit,
    top1Name: top3[0]?.entry?.name ?? "-",
    top1Prob: top3[0]?.probability ?? 0,
    monotonic,
    questions,
    genericQuestions,
    positiveIgQuestions,
    questionTrace,
  };
}

function escapeMd(s) {
  return (s ?? "").toString().replace(/\|/g, "\\|");
}

function buildReport(dbPath, casesPath, metrics, rows) {
  const lines = [];
  lines.push("# REPORT REGRESSIONE SINTETICA TRIAGE STABILE (>=100 CASI)");
  lines.push("");
  lines.push("> **Limite di validita:** casi, segni e diagnosi attesa sono derivati dallo stesso database e dagli stessi profili usati dal motore. I segni assenti indicano solo che non sono menzionati nella scheda. Questo benchmark rileva regressioni interne, ma non misura accuratezza diagnostica o validita clinica indipendente.");
  lines.push("");
  lines.push(`- Data: ${new Date().toISOString()}`);
  lines.push(`- DB: \`${path.basename(dbPath)}\``);
  lines.push(`- Casi benchmark: \`${path.basename(casesPath)}\``);
  lines.push(`- Casi valutati: **${metrics.total}**`);
  lines.push(`- Recupero atteso sintetico Top-1: **${metrics.top1.toFixed(1)}%**`);
  lines.push(`- Recupero atteso sintetico Top-3: **${metrics.top3.toFixed(1)}%**`);
  lines.push(`- Riduzione media candidati: **${metrics.reductionAvg.toFixed(1)}%**`);
  lines.push(`- Riduzione mediana candidati: **${metrics.reductionMedian.toFixed(1)}%**`);
  lines.push(`- Domande medie per caso: **${metrics.avgQuestions.toFixed(2)}**`);
  lines.push(`- Domande non cliniche: **${metrics.genericRate.toFixed(2)}%**`);
  lines.push(`- Domande con IG > 0: **${metrics.positiveIgRate.toFixed(2)}%**`);
  lines.push(`- Flusso monotono: **${metrics.monotonicRate.toFixed(1)}%**`);
  lines.push("");

  lines.push("| Caso | Patologia attesa | Init | Final | Riduzione | Top1 | Top1 p | Top1 hit | Top3 hit | Domande | IG>0 |");
  lines.push("|---|---|---:|---:|---:|---|---:|---|---|---:|---:|");
  for (const row of rows) {
    lines.push(
      `| ${row.id} | ${escapeMd(row.expectedName)} | ${row.initialCount} | ${row.finalCount} | ${row.reduction.toFixed(1)}% | ${escapeMd(row.top1Name)} | ${row.top1Prob.toFixed(1)}% | ${row.top1Hit ? "si" : "no"} | ${row.top3Hit ? "si" : "no"} | ${row.questions} | ${row.positiveIgQuestions} |`
    );
  }

  const fails = rows.filter((x) => !x.top3Hit).slice(0, 20);
  if (fails.length) {
    lines.push("");
    lines.push("## Casi critici (Top-3 miss)");
    for (const row of fails) {
      lines.push("");
      lines.push(`### ${row.id} - ${row.expectedName}`);
      lines.push(`- Init: ${row.initialCount} | Final: ${row.finalCount} | Riduzione: ${row.reduction.toFixed(1)}%`);
      lines.push(`- Top1: ${row.top1Name} (${row.top1Prob.toFixed(1)}%)`);
      lines.push(
        `- Trace: ${row.questionTrace
          .slice(0, 6)
          .map((q) => `${q.label}=>${q.answer} (${q.before}->${q.after}, IG ${q.ig.toFixed(2)})`)
          .join(" | ")}`
      );
    }
  }

  return lines.join("\n") + "\n";
}

function main() {
  const args = parseArgs(process.argv);
  const appPath = path.join(ROOT, "web", "app.js");
  const harness = loadHarness(appPath);

  const db = JSON.parse(fs.readFileSync(args.db, "utf8"));
  const { normalized } = harness.normalizeEntries(db);
  harness.state.normalized = normalized;
  // dal commit 404288e i pathologyProfile sono LAZY: vanno costruiti esplicitamente
  if (typeof harness.ensurePathologyProfiles === "function") {
    harness.ensurePathologyProfiles();
  } else {
    throw new Error("ensurePathologyProfiles non trovata in web/app.js: API cambiata, aggiornare il benchmark");
  }
  harness.state.entryByIdx = new Map(normalized.map((entry) => [entry.idx, entry]));
  harness.state.symptomN = normalized.length;
  harness.state.symptomDf = computeSymptomDf(normalized);
  assertSurfaceFormsRoundTrip(harness);

  const stableCases = buildStableCases(harness, normalized, args.target);
  if (stableCases.length < 100) {
    throw new Error(`Casi stabili insufficienti: ${stableCases.length} (<100)`);
  }
  fs.writeFileSync(args.casesOut, JSON.stringify(stableCases, null, 2), "utf8");

  const rows = [];
  for (const oneCase of stableCases) {
    const result = simulateCase(harness, normalized, oneCase);
    if (!result) continue;
    rows.push(result);
  }
  if (rows.length < 100) {
    throw new Error(`Casi valutati insufficienti: ${rows.length} (<100)`);
  }

  const total = rows.length;
  const top1 = (rows.filter((x) => x.top1Hit).length / total) * 100;
  const top3 = (rows.filter((x) => x.top3Hit).length / total) * 100;
  const reductionAvg = rows.reduce((acc, x) => acc + x.reduction, 0) / total;
  const reductionMedian = median(rows.map((x) => x.reduction));
  const avgQuestions = rows.reduce((acc, x) => acc + x.questions, 0) / total;
  const totalQuestions = rows.reduce((acc, x) => acc + x.questions, 0);
  const genericQuestions = rows.reduce((acc, x) => acc + x.genericQuestions, 0);
  const positiveIgQuestions = rows.reduce((acc, x) => acc + x.positiveIgQuestions, 0);
  const monotonicRate = (rows.filter((x) => x.monotonic).length / total) * 100;
  const genericRate = totalQuestions ? (genericQuestions / totalQuestions) * 100 : 0;
  const positiveIgRate = totalQuestions ? (positiveIgQuestions / totalQuestions) * 100 : 0;

  const metrics = {
    total,
    top1,
    top3,
    reductionAvg,
    reductionMedian,
    avgQuestions,
    monotonicRate,
    genericRate,
    positiveIgRate,
  };

  const report = buildReport(args.db, args.casesOut, metrics, rows);
  fs.writeFileSync(args.report, report, "utf8");

  console.log(`[bench120] cases generated: ${stableCases.length}, evaluated: ${rows.length}`);
  console.log(
    `[bench120] syntheticTop1=${top1.toFixed(1)}% syntheticTop3=${top3.toFixed(1)}% reductionAvg=${reductionAvg.toFixed(1)}% genericQ=${genericRate.toFixed(2)}% ig>0=${positiveIgRate.toFixed(2)}%`
  );
  console.log(`[bench120] report: ${args.report}`);
}

main();
