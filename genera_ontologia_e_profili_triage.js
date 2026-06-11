#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = __dirname;
const DB_PATH = path.join(ROOT, "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json");
const OUT_ONTOLOGY = path.join(ROOT, "triage_ontologia_sintomi_v1.json");
const OUT_PROFILES = path.join(ROOT, "triage_profili_patologie_v7.json");

function loadContext(appPath) {
  let source = fs.readFileSync(appPath, "utf8");
  const stripped = source.replace(/main\(\)\.catch\([\s\S]*$/, "");
  if (stripped.length >= source.length) {
    throw new Error("bootstrap main().catch( non trovato in web/app.js: aggiornare la regex di strip");
  }
  source = stripped;
  source += `
globalThis.__triageExport = {
  state,
  normalizeEntries,
  ensurePathologyProfiles: typeof ensurePathologyProfiles === "function" ? ensurePathologyProfiles : undefined,
  normalizeForSearch,
  SYMPTOM_PHRASE_ALIASES,
  SYMPTOM_TOKEN_ALIASES,
  SYMPTOM_NEGATION_CUES,
  CLINICAL_SEVERITY_HINTS,
  CLINICAL_DURATION_HINTS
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
      throw new Error("fetch non usato");
    },
  };
  vm.createContext(context);
  new vm.Script(source, { filename: appPath }).runInContext(context);
  return context.__triageExport;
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

function main() {
  const appPath = path.join(ROOT, "web", "app.js");
  const ctx = loadContext(appPath);
  const db = JSON.parse(fs.readFileSync(DB_PATH, "utf8"));
  const { normalized } = ctx.normalizeEntries(db);
  // dal commit 404288e i pathologyProfile sono LAZY: senza questa chiamata i profili escono vuoti
  ctx.state.normalized = normalized;
  if (typeof ctx.ensurePathologyProfiles === "function") {
    ctx.ensurePathologyProfiles();
  } else {
    throw new Error("ensurePathologyProfiles non trovata in web/app.js: API cambiata, aggiornare il benchmark");
  }
  const symptomDf = computeSymptomDf(normalized);

  const phraseAliases = (ctx.SYMPTOM_PHRASE_ALIASES ?? []).map(([rx, repl]) => ({
    pattern: rx?.source ?? "",
    flags: rx?.flags ?? "",
    replace_with: repl,
  }));
  const tokenAliases = [...(ctx.SYMPTOM_TOKEN_ALIASES ?? new Map()).entries()].map(([from, to]) => ({ from, to }));
  const negations = [...(ctx.SYMPTOM_NEGATION_CUES ?? new Set())].sort((a, b) => a.localeCompare(b));
  const severity = (ctx.CLINICAL_SEVERITY_HINTS ?? []).map((x) => ({ level: x.level, pattern: x.re?.source ?? "" }));
  const duration = (ctx.CLINICAL_DURATION_HINTS ?? []).map((x) => ({ bucket: x.bucket, pattern: x.re?.source ?? "" }));
  const commonSymptoms = [...symptomDf.entries()]
    .map(([symptom, df]) => ({ symptom, df }))
    .sort((a, b) => b.df - a.df || a.symptom.localeCompare(b.symptom))
    .slice(0, 300);

  const ontology = {
    version: "1.0.0",
    generated_at: new Date().toISOString(),
    source_db: path.basename(DB_PATH),
    phrase_aliases: phraseAliases,
    token_aliases: tokenAliases,
    negation_cues: negations,
    severity_hints: severity,
    duration_hints: duration,
    common_symptoms_df_top300: commonSymptoms,
  };

  const profiles = normalized
    .filter((entry) => (entry.kind ?? "").toString().toLowerCase() === "disease")
    .map((entry) => ({
      idx: entry.idx,
      name: entry.name,
      page: entry.page,
      species: entry.species,
      age: entry.ageProfile,
      sex: entry.sexProfile,
      cardinal_symptoms: entry.pathologyProfile?.cardinalSymptoms ?? [],
      secondary_symptoms: entry.pathologyProfile?.secondarySymptoms ?? [],
      discriminating_exams: entry.pathologyProfile?.discriminatingExams ?? [],
      duration_hint: entry.pathologyProfile?.durationHint ?? "unknown",
    }));

  fs.writeFileSync(OUT_ONTOLOGY, JSON.stringify(ontology, null, 2), "utf8");
  fs.writeFileSync(OUT_PROFILES, JSON.stringify(profiles, null, 2), "utf8");

  console.log(`[export] ontology: ${OUT_ONTOLOGY}`);
  console.log(`[export] profiles: ${OUT_PROFILES} (${profiles.length} patologie)`);
}

main();
