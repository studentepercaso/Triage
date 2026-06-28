#!/usr/bin/env node
/**
 * test_triage_invarianti.js - Test di regressione degli invarianti del motore triage.
 * Codifica i fix 2026-06-28 (branch migliora-triage-estrazione) cosi' non possono
 * regredire silenziosamente. Carica web/app.js in VM (come benchmark/test_triage).
 *
 * Uso:  node test_triage_invarianti.js [--db PATH]
 * Exit 0 se tutti gli invarianti passano, 1 altrimenti.
 */
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = __dirname;
function argDb() {
  const i = process.argv.indexOf("--db");
  if (i >= 0 && process.argv[i + 1]) return path.resolve(ROOT, process.argv[i + 1]);
  return path.join(ROOT, "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json");
}

function loadHarness() {
  let source = fs.readFileSync(path.join(ROOT, "web", "app.js"), "utf8");
  source = source.replace(/main\(\)\.catch\([\s\S]*$/, "");
  source += `
globalThis.__inv = {
  state, normalizeEntries,
  ensurePathologyProfiles: typeof ensurePathologyProfiles === "function" ? ensurePathologyProfiles : undefined,
  isTriageExcludedEntry, isActionableQuestionToken, isGenericTriageToken, canonicalizeSymptomToken,
};\n`;
  const sb = { console, module: {}, require, process, setTimeout, clearTimeout, setInterval, clearInterval };
  sb.globalThis = sb; sb.self = sb;
  vm.createContext(sb);
  vm.runInContext(source, sb, { filename: "app.js" });
  return sb.__inv;
}

let failures = 0;
function check(name, cond, detail = "") {
  const ok = !!cond;
  console.log((ok ? "[ OK ] " : "[FAIL] ") + name + (detail ? ` -> ${detail}` : ""));
  if (!ok) failures += 1;
}

const h = loadHarness();

// --- A) isTriageExcludedEntry: solo malattie come candidati ---
check("farmaco escluso dal triage", h.isTriageExcludedEntry({ kind: "farmaco" }) === true);
check("procedure esclusa dal triage", h.isTriageExcludedEntry({ kind: "procedure" }) === true);
check("lab_test escluso dal triage", h.isTriageExcludedEntry({ kind: "lab_test" }) === true);
check("capitolo [EM] escluso dal triage", h.isTriageExcludedEntry({ kind: "disease", name: "[EM] Distress respiratorio" }) === true);
check("flag escludi_da_triage rispettato", h.isTriageExcludedEntry({ kind: "disease", raw: { escludi_da_triage: true } }) === true);
check("malattia normale NON esclusa", h.isTriageExcludedEntry({ kind: "disease", name: "Piometra" }) === false);

// --- B) isActionableQuestionToken: sintomi forti + ontologia estesa ---
const ACTIONABLE = [
  "dolore", "debolezza",                                   // sintomi forti riabilitati
  "cecita", "nodulo", "emorragia", "scolo",               // fisici aggiunti
  "ansia", "aggressivita", "marcatura",                   // comportamentali
  "incontinenza", "collasso", "tremori",                  // neuro/urinari
];
for (const t of ACTIONABLE) {
  check(`token actionable: ${t}`, h.isActionableQuestionToken(t) === true);
}
// le forme di superficie devono canonicalizzare a un token actionable
const SURFACE = { cieco: "cecita", noduli: "nodulo", sanguinamento: "emorragia", secrezione: "scolo", aggressione: "aggressivita", incontinente: "incontinenza", collassato: "collasso", tremore: "tremori" };
for (const [surf, canon] of Object.entries(SURFACE)) {
  const c = h.canonicalizeSymptomToken(surf);
  check(`canon "${surf}" -> "${canon}" actionable`, c === canon && h.isActionableQuestionToken(c) === true, `ottenuto "${c}"`);
}
// stopword/anchor vaghi NON devono essere actionable
for (const t of ["che", "alla", "perdita", "aumento", "obiettivo"]) {
  check(`token NON actionable: ${t}`, h.isActionableQuestionToken(t) === false);
}

// --- C) Copertura profili: il gap estrazione non deve regredire ---
try {
  const db = JSON.parse(fs.readFileSync(argDb(), "utf8"));
  const { normalized } = h.normalizeEntries(db);
  h.state.normalized = normalized;
  if (typeof h.ensurePathologyProfiles === "function") h.ensurePathologyProfiles();
  const profCount = (e) => (e.pathologyProfile?.cardinalSymptoms?.length || 0) + (e.pathologyProfile?.secondarySymptoms?.length || 0);
  const disease = normalized.filter((e) => (e.kind || "") === "disease");
  const withSignal = disease.filter((e) => profCount(e) > 0).length;
  const segLen = (e) => { const s = e.sections || e.sezioni || (e.raw && e.raw.sezioni) || {}; const t = s.SEGNI_CLINICI || ""; return typeof t === "string" ? t.trim().length : 0; };
  const gap = disease.filter((e) => profCount(e) === 0 && segLen(e) >= 20 && !(e.name || "").startsWith("[EM]")).length;
  console.log(`       (disease=${disease.length}, con segnale=${withSignal}, gap-estrazione=${gap})`);
  check("profili disease con segnale >= 620", withSignal >= 620, `${withSignal}`);
  check("gap-estrazione (non-[EM]) <= 60", gap <= 60, `${gap}`);
} catch (e) {
  check("copertura profili calcolabile (serve dataset canonico)", false, e.message);
}

console.log(`\nRISULTATO: ${failures === 0 ? "TUTTI GLI INVARIANTI OK" : failures + " FAIL"}`);
process.exit(failures === 0 ? 0 : 1);
