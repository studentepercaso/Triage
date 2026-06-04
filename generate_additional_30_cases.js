#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const ROOT = __dirname;
const DEFAULT_BENCH_CASES = path.join(ROOT, "benchmark_triage_cases_stabile_120_prob_prior_20260313.json");
const DEFAULT_USED_CASES = [
  path.join(ROOT, "triage_cases_30_reali_online.json"),
  path.join(ROOT, "triage_cases_20_nuovi_online.json"),
];
const DEFAULT_OUT = path.join(ROOT, "triage_cases_30_addizionali_stabili_20260313.json");
const DEFAULT_TARGET = 30;

function parseArgs(argv) {
  const out = {
    benchCases: DEFAULT_BENCH_CASES,
    usedCases: [...DEFAULT_USED_CASES],
    out: DEFAULT_OUT,
    target: DEFAULT_TARGET,
  };

  for (let i = 2; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--bench-cases" && argv[i + 1]) out.benchCases = path.resolve(ROOT, argv[++i]);
    else if (arg === "--used-cases" && argv[i + 1]) out.usedCases = argv[++i].split(",").map((x) => path.resolve(ROOT, x.trim())).filter(Boolean);
    else if (arg === "--out" && argv[i + 1]) out.out = path.resolve(ROOT, argv[++i]);
    else if (arg === "--target" && argv[i + 1]) out.target = Math.max(1, Number(argv[++i]) || DEFAULT_TARGET);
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

function normalizeLabel(value) {
  return normText(value)
    .replace(/\b(?:sindrome|disturbo|patologia|malattia)\s+/g, "")
    .replace(/\s+\b(?:cani|gatti|dog|dogs|cat|cats)\b/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function loadJson(filePath) {
  return JSON.parse(fs.readFileSync(filePath, "utf8"));
}

function loadUsedPathologies(files) {
  const used = new Set();
  for (const filePath of files) {
    const rows = loadJson(filePath);
    for (const row of rows) {
      const label = normalizeLabel(row.patologia_attesa ?? row.expectedName ?? "");
      if (label) used.add(label);
    }
  }
  return used;
}

function toCase(row, idx) {
  return {
    id: `A${String(idx + 1).padStart(2, "0")}`,
    patologia_attesa: row.expectedName,
    source_url: "",
    species: row.species ?? "all",
    age: row.age ?? "all",
    sex: row.sex ?? "all",
    first_symptom: row.firstSymptom ?? "",
    additional_symptoms: Array.isArray(row.additionalSurface) ? row.additionalSurface.filter(Boolean) : [],
    target_keywords: [],
  };
}

function main() {
  const args = parseArgs(process.argv);
  const used = loadUsedPathologies(args.usedCases);
  const benchCases = loadJson(args.benchCases);
  const out = [];
  const seen = new Set(used);

  for (const row of benchCases) {
    const label = normalizeLabel(row.expectedName ?? "");
    if (!label || seen.has(label)) continue;
    seen.add(label);
    out.push(toCase(row, out.length));
    if (out.length >= args.target) break;
  }

  if (out.length < args.target) {
    throw new Error(`Casi selezionati insufficienti: ${out.length}/${args.target}`);
  }

  fs.writeFileSync(args.out, JSON.stringify(out, null, 2), "utf8");
  console.log(`[generate-additional-cases] wrote ${out.length} cases to ${path.basename(args.out)}`);
}

main();
