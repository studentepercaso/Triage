#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = __dirname;
const DEFAULT_DB = path.join(ROOT, "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json");
const DEFAULT_CASES = path.join(ROOT, "triage_cases_30_reali_online.json");
const DEFAULT_REPORT = path.join(ROOT, "REPORT_TEST_TRIAGE_30_CASI_REALI_LINEE_GUIDA_WEB.md");
const STRICT_MATCH_MODE = "top1";
const DEFAULT_MATCH_MODE = "top10";

const DIAGNOSIS_KEYWORD_ALIASES = new Map([
  ["intussuscezione", ["ileo", "intussuszione", "ostruzione intestinale"]],
  ["peritonite infettiva felina", ["fip", "peritonite felina"]],
  ["infezione da virus della leucemia felina", ["felv", "leucemia felina", "leukemia felina"]],
  ["infezione da virus dell'immunodeficienza felina", ["fiv", "immunodeficienza felina", "aids felina"]],
  ["infezione da calicivirus felino", ["calicivi", "caliciv"]],
  ["infezione da herpesvirus felino", ["herpesvirus", "fhv"]],
  ["epilessia genetica", ["epilessia"]],
  ["miastenia grave", ["miastenia"]],
  ["urolitiasi, struvite", ["struvite"]],
  ["giardiasi", ["giardia"]],
  ["bronchite cronica", ["tosse cronica", "asmas"]],
  ["leishmaniosi", ["leishmania"]],
]);

const DIAGNOSIS_STOPWORDS = new Set(["continua", "canis", "cani", "feline", "felines", "feli", "felina", "felini"]);

function normalizeCaseLabel(value) {
  return normText(value)
    .replace(/\b(?:sindrome|disturbo|patologia|malattia)\s+/gi, "")
    .replace(/\s*\([^)]*\)/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function parseArgs(argv) {
  const out = {
    db: DEFAULT_DB,
    cases: DEFAULT_CASES,
    report: DEFAULT_REPORT,
    matchMode: DEFAULT_MATCH_MODE,
  };

  for (let i = 2; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--db" && argv[i + 1]) out.db = path.resolve(ROOT, argv[++i]);
    else if (arg === "--cases" && argv[i + 1]) out.cases = path.resolve(ROOT, argv[++i]);
    else if (arg === "--report" && argv[i + 1]) out.report = path.resolve(ROOT, argv[++i]);
    else if (arg === "--strict" || arg === "--strict-match") out.matchMode = STRICT_MATCH_MODE;
  }
  return out;
}

function normText(value) {
  return (value ?? "")
    .toString()
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function pct(n, d) {
  if (!d) return 0;
  return Math.round((n / d) * 100);
}

function loadHarness(appPath) {
  let source = fs.readFileSync(appPath, "utf8");
  source = source.replace(/main\(\)\.catch\([\s\S]*$/, "");
  source += `
globalThis.__triageHarness = {
  state,
  normalizeEntries,
  normalizeForSearch,
  normalizeSymptomText,
  extractQueryTokens,
  buildSymptomTokenSet,
  matchesInitialSymptom,
  speciesMatch,
  ageMatch,
  sexMatch,
  isTriageExcludedEntry,
  pickNextQuestion,
  hasSymptom,
  computeInteractiveWeightedScore,
  computeProbabilitiesFromScores,
  scoreInteractiveEntries,
  ensurePathologyProfiles,
  isGenericTriageToken,
  isMatchableSymptomToken,
  isActionableQuestionToken,
  parseClinicalSymptomInput,
  buildSymptomMatchTokens,
  prettyToken,
  filterInitialTriageCandidates,
  filterByManualSymptomCandidates,
  resolveManualSymptomCandidates,
  recordInteractiveSymptomOutcome,
  recordManualSymptomEvidence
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
      throw new Error("fetch non usato nel test");
    },
  };

  vm.createContext(context);
  new vm.Script(source, { filename: appPath }).runInContext(context);
  return context.__triageHarness;
}

function buildSymptomDf(normalized) {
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

function normalizedTokenSet(text, minLen = 2) {
  return new Set(
    (normText(text).split(" ").map((token) => token.trim()).filter((token) => token && token.length >= minLen && !DIAGNOSIS_STOPWORDS.has(token)))
  );
}

function buildExpectedNeedles(pathology, targetKeywords) {
  const rawNeedles = new Set();
  const add = (value) => {
    const n = normalizeCaseLabel(value);
    if (!n) return;
    rawNeedles.add(n);
    for (const token of n.split(" ")) {
      if (token.length >= 4) rawNeedles.add(token);
    }
  };

  add(pathology);
  if (Array.isArray(targetKeywords)) {
    for (const raw of targetKeywords) add(raw);
  }

  const needles = [];
  for (const raw of rawNeedles) {
    const norm = normText(raw);
    if (!norm) continue;
    needles.push({
      full: norm,
      tokens: [...normalizedTokenSet(norm, 4)],
    });
  }
  for (const key of rawNeedles) {
    const base = normalizeCaseLabel(key);
    for (const [anchor, aliases] of DIAGNOSIS_KEYWORD_ALIASES.entries()) {
      if (normText(base).includes(normText(anchor)) || normText(anchor).includes(normText(base))) {
        for (const alias of aliases) {
          const aliasNorm = normText(alias);
          if (!aliasNorm) continue;
          const t = normalizedTokenSet(aliasNorm, 4);
          needles.push({ full: aliasNorm, tokens: [...t] });
        }
      }
    }
  }
  return needles;
}

function keywordHit(results, pathology, targetKeywords, opts = {}) {
  const nameOnly = opts.nameOnly === true;
  const needles = buildExpectedNeedles(pathology, targetKeywords);
  if (!needles.length || !results.length) return false;
  for (const item of results) {
    const fields = [
      item.entry?.name ?? "",
      item.entry?.nameOriginal ?? "",
      item.entry?.nameSearch ?? "",
    ];

    if (!nameOnly) {
      fields.push(item.entry?.symptomsSearch ?? "", item.entry?.fullSearch ?? "", item.entry?.sectionsConcatSearch ?? "");
    }

    const candidateText = fields
      .join(" ")
      .toLowerCase();
    const candidateNorm = normText(candidateText);
    if (!candidateNorm) continue;
    const candidateTokens = normalizedTokenSet(candidateNorm, 4);

    for (const needle of needles) {
      if (!needle.full) continue;
      if (candidateNorm.includes(needle.full)) return true;

      const tokenHit = needle.tokens.length ? needle.tokens.filter((token) => candidateTokens.has(token)).length : 0;
      if (!needle.tokens.length) continue;
      if (needle.tokens.length <= 2 && tokenHit >= 1) return true;
      if (tokenHit / needle.tokens.length >= 0.6) return true;

      for (const token of needle.tokens) {
        if (token.length < 6 || candidateTokens.has(token)) continue;
        for (const c of candidateTokens) {
          if (c.length < 6 || Math.abs(token.length - c.length) > 1) continue;
          if (token[0] !== c[0]) continue;
          let diff = 0;
          for (let i = 0; i < token.length && i < c.length; i++) {
            if (token[i] !== c[i]) diff += 1;
          }
          diff += Math.abs(token.length - c.length);
          if (diff <= 1) return true;
        }
      }
    }
  }
  return false;
}

function expectedMatchRank(results, pathology, targetKeywords, opts = {}) {
  if (!results.length) return 0;
  for (let i = 0; i < results.length; i++) {
    if (keywordHit([results[i]], pathology, targetKeywords, opts)) return i + 1;
  }
  return 0;
}

function runCase(h, normalized, oneCase, matchMode = DEFAULT_MATCH_MODE) {
  const species = oneCase.species || "all";
  const age = oneCase.age || "all";
  const sex = oneCase.sex || "all";
  const firstSymptom = oneCase.first_symptom || "";
  const firstNorm = h.normalizeSymptomText(firstSymptom);
  const firstParsed = h.parseClinicalSymptomInput(firstSymptom);
  const firstTokens = (firstParsed.presentMatchTokens ?? [])
    .filter((x) => h.isMatchableSymptomToken(x))
    .slice(0, 10);
  const firstNegTokens = (firstParsed.negatedTokens ?? [])
    .filter((x) => h.isMatchableSymptomToken(x))
    .slice(0, 8);

  let candidates = normalized.filter(
    (entry) =>
      !h.isTriageExcludedEntry(entry) &&
      h.speciesMatch(entry, species) &&
      h.ageMatch(entry, age) &&
      h.sexMatch(entry, sex)
  );
  if (firstTokens.length) candidates = h.filterInitialTriageCandidates(candidates, firstTokens);

  const initialCount = candidates.length;
  const trace = [];
  const genericQuestions = [];
  let monotonic = true;

  h.state.interactive = {
    active: true,
    species,
    age,
    sex,
    firstSymptom,
    firstSymptomNorm: firstNorm,
    firstSymptomTokens: firstTokens,
    durationBucket: firstParsed.duration ?? "unknown",
    severityLevel: firstParsed.severity ?? "unknown",
    sizeFilter: "all",
    breedFilter: "",
    candidateIdxs: candidates.map((x) => x.idx),
    asked: new Set([...firstTokens, ...firstNegTokens]),
    history: [],
    present: [],
    presentNorms: new Set(),
    absent: firstNegTokens.map((token) => `non ${h.prettyToken(token)}`),
    absentNorms: new Set(firstNegTokens),
    tokenWeightByNorm: new Map(),
    currentQuestion: null,
    confidenceByIdx: new Map(),
    probabilityByIdx: new Map(),
    logScoreByIdx: new Map(),
  };
  const firstWeight = Math.max(0.65, Math.min(1.6, (firstParsed.severityFactor ?? 1) * (firstParsed.durationFactor ?? 1)));
  for (const token of firstTokens) {
    h.state.interactive.tokenWeightByNorm.set(token, firstWeight);
  }
  for (const token of firstNegTokens) {
    h.state.interactive.tokenWeightByNorm.set(token, Math.max(0.62, firstWeight * 0.9));
  }

  const casePresentTokens = new Set();
  const caseAbsentTokens = new Set();
  for (const raw of [firstSymptom, ...(oneCase.additional_symptoms ?? [])]) {
    const parsed = h.parseClinicalSymptomInput(raw);
    for (const token of parsed.presentMatchTokens ?? []) casePresentTokens.add(token);
    for (const token of parsed.negatedTokens ?? []) caseAbsentTokens.add(token);
  }

  for (let step = 0; step < 8; step++) {
    if (candidates.length <= 1) break;
    const roundScore = h.scoreInteractiveEntries(candidates);
    h.state.interactive.probabilityByIdx = roundScore.probabilityByIdx;
    const question = h.pickNextQuestion(candidates, h.state.interactive.asked, roundScore.probabilityByIdx);
    if (!question) break;

    const before = candidates.length;
    const qNorm = question.norm;
    const qLabel = question.label;
    const qIsGeneric = !h.isActionableQuestionToken(qNorm);
    if (qIsGeneric) genericQuestions.push(qLabel);

    const questionTokens = new Set([
      qNorm,
      h.normalizeSymptomText(qLabel),
      ...h.buildSymptomMatchTokens(qLabel),
    ]);
    let answer = "skip";
    if ([...questionTokens].some((token) => casePresentTokens.has(token))) answer = "yes";
    else if ([...questionTokens].some((token) => caseAbsentTokens.has(token))) answer = "no";

    h.recordInteractiveSymptomOutcome(h.state.interactive, question, answer);
    const after = candidates.length;
    if (after > before) monotonic = false;
    trace.push({ label: qLabel, norm: qNorm, answer, before, after, generic: qIsGeneric });
  }

  for (const symptom of oneCase.additional_symptoms ?? []) {
    const before = candidates.length;
    const parsed = h.parseClinicalSymptomInput(symptom);
    const positive = (parsed.presentMatchTokens ?? []).filter(h.isMatchableSymptomToken).slice(0, 12);
    const negative = (parsed.negatedTokens ?? []).filter(h.isMatchableSymptomToken).slice(0, 8);
    const selected = h.filterByManualSymptomCandidates(candidates, symptom, positive, negative);
    candidates = h.resolveManualSymptomCandidates(candidates, selected, "yes");
    const localWeight = Math.max(0.65, Math.min(1.6, (parsed.severityFactor ?? 1) * (parsed.durationFactor ?? 1)));
    h.recordManualSymptomEvidence(h.state.interactive, parsed, "yes", localWeight);
    h.state.interactive.candidateIdxs = candidates.map((entry) => entry.idx);
    if (candidates.length > before) monotonic = false;
    if (candidates.length <= 1) break;
  }

  h.state.interactive.candidateIdxs = candidates.map((x) => x.idx);

  const finalScore = h.scoreInteractiveEntries(candidates);
  const top = finalScore.results.slice(0, 10);

  const probabilitySum = Number(finalScore.results.reduce((acc, item) => acc + Number(item.probability || 0), 0).toFixed(4));
  const probabilityNormOk = Math.abs(probabilitySum - 100) <= 0.05 || finalScore.results.length === 0;
  const finalCount = candidates.length;
  const reduction = initialCount > 0 ? pct(initialCount - finalCount, initialCount) : 0;
  const expectedMatch = expectedMatchRank(top, oneCase.patologia_attesa, oneCase.target_keywords, {
    nameOnly: matchMode === STRICT_MATCH_MODE,
  });
  const expectedHit = expectedMatch > 0;
  const expectedTop1 = expectedMatch === 1;
  const flowOk = initialCount > 0 && finalCount > 0 && monotonic && genericQuestions.length === 0;
  const status =
    matchMode === STRICT_MATCH_MODE ? (flowOk && expectedTop1 ? "OK" : "KO") : flowOk && expectedHit ? "OK" : flowOk ? "PARZIALE" : "KO";

  return {
    id: oneCase.id,
    pathology: oneCase.patologia_attesa,
    sourceUrl: oneCase.source_url,
    initialCount,
    finalCount,
    reduction,
    firstQuestion: trace[0]?.label ?? "-",
    expectedMatch,
    expectedTop1,
    genericQuestions,
    monotonic,
    flowOk,
    expectedHit,
    probabilityNormOk,
    probabilitySum,
    top,
    trace,
    status,
  };
}

function mdEscape(value) {
  return (value ?? "").toString().replace(/\|/g, "\\|");
}

function buildReport(dbPath, casePath, results) {
  const total = results.length;
  const ok = results.filter((r) => r.status === "OK").length;
  const parziali = results.filter((r) => r.status === "PARZIALE").length;
  const ko = results.filter((r) => r.status === "KO").length;
  const flowOk = results.filter((r) => r.flowOk).length;
  const expectedOk = results.filter((r) => r.expectedHit).length;
  const expectedTop1Ok = results.filter((r) => r.expectedTop1).length;
  const expectedTop5Ok = results.filter((r) => r.expectedMatch && r.expectedMatch <= 5).length;
  const probNormOk = results.filter((r) => r.probabilityNormOk).length;
  const avgReduction = total ? Math.round(results.reduce((acc, r) => acc + r.reduction, 0) / total) : 0;

  const lines = [];
  lines.push(`# REPORT TEST TRIAGE (${total} CASI REALI ONLINE)`);
  lines.push("");
  lines.push(`- Data: ${new Date().toISOString()}`);
  lines.push(`- DB: \`${path.basename(dbPath)}\``);
  lines.push(`- Casi: \`${path.basename(casePath)}\``);
  lines.push(`- Esito globale: **${ok}/${total} OK** | Parziali: ${parziali} | KO: ${ko}`);
  lines.push(`- Flusso triage valido: **${flowOk}/${total}**`);
  lines.push(`- Match patologia attesa (top-10): **${expectedOk}/${total}**`);
  lines.push(`- Match patologia attesa (top-5): **${expectedTop5Ok}/${total}**`);
  lines.push(`- Match patologia attesa (top-1): **${expectedTop1Ok}/${total}**`);
  lines.push(`- Normalizzazione probabilita (somma=100): **${probNormOk}/${total}**`);
  lines.push(`- Riduzione media candidati: **${avgReduction}%**`);
  lines.push("");
  lines.push(
    "| Caso | Patologia | Init | Final | Riduzione | Prima domanda | Top1 (prob.) | Match atteso (pos.) | Match top1 | Generic? | Stato |"
  );
  lines.push("|---|---|---:|---:|---:|---|---|---|---|---|---|");

  for (const r of results) {
    const top1 = r.top[0] ? `${r.top[0].entry.name} (${r.top[0].probability.toFixed(1)}%)` : "-";
    const generic = r.genericQuestions.length ? "si" : "no";
    lines.push(
      `| ${mdEscape(r.id)} | ${mdEscape(r.pathology)} | ${r.initialCount} | ${r.finalCount} | ${r.reduction}% | ${mdEscape(r.firstQuestion)} | ${mdEscape(top1)} | ${r.expectedMatch || "-"} | ${r.expectedTop1 ? "si" : "no"} | ${generic} | ${r.status} |`
    );
  }

  const issues = results.filter((r) => r.status !== "OK");
  if (issues.length) {
    lines.push("");
  lines.push("## Casi non OK");
  for (const r of issues) {
      lines.push("");
      lines.push(`### ${r.id} - ${r.pathology}`);
      lines.push(`- Fonte: ${r.sourceUrl}`);
      lines.push(`- Stato: ${r.status}`);
      lines.push(
        `- Flusso: ${r.flowOk ? "OK" : "KO"} | Match: ${r.expectedHit ? "OK" : "KO"} (top1=${r.expectedTop1}) | Posizione: ${r.expectedMatch || "-"} | ProbSum: ${r.probabilitySum}`
      );
      if (r.genericQuestions.length) lines.push(`- Domande generiche rilevate: ${r.genericQuestions.join(", ")}`);
      if (r.top.length) lines.push(`- Top candidati: ${r.top.slice(0, 5).map((x) => `${x.entry.name} (${x.probability.toFixed(1)}%)`).join(" ; ")}`);
      if (r.trace.length) lines.push(`- Traccia domande: ${r.trace.map((t) => `${t.label}=>${t.answer} (${t.before}->${t.after})`).join(" | ")}`);
    }
  }

  lines.push("");
  lines.push("## Fonti online usate");
  for (const r of results) {
    lines.push(`- ${r.id} ${r.pathology}: ${r.sourceUrl}`);
  }

  return lines.join("\n") + "\n";
}

function main() {
  const args = parseArgs(process.argv);
  const appPath = path.join(ROOT, "web", "app.js");
  const harness = loadHarness(appPath);

  const db = JSON.parse(fs.readFileSync(args.db, "utf8"));
  const cases = JSON.parse(fs.readFileSync(args.cases, "utf8"));
  if (!Array.isArray(cases) || !cases.length) throw new Error("File casi vuoto o non valido.");

  const { normalized } = harness.normalizeEntries(db);
  harness.state.normalized = normalized;
  harness.ensurePathologyProfiles();
  harness.state.entryByIdx = new Map(normalized.map((entry) => [entry.idx, entry]));
  harness.state.symptomN = normalized.length;
  harness.state.symptomDf = buildSymptomDf(normalized);

  const results = cases.map((oneCase) => runCase(harness, normalized, oneCase, args.matchMode));
  const report = buildReport(args.db, args.cases, results);
  fs.writeFileSync(args.report, report, "utf8");

  const ok = results.filter((r) => r.status === "OK").length;
  const flowOk = results.filter((r) => r.flowOk).length;
  const expectedOk = results.filter((r) => r.expectedHit).length;
  const genericIssues = results.filter((r) => r.genericQuestions.length > 0).length;

  console.log(`[triage] report scritto: ${args.report}`);
  console.log(`[triage] OK ${ok}/${results.length} | flow ${flowOk}/${results.length} | match ${expectedOk}/${results.length} | generic-issues ${genericIssues}`);
}

main();
