import { access, readFile, stat } from "node:fs/promises";
import { constants as fsConstants } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, "..");

const failures = [];
const warnings = [];

function rel(p) {
  return path.relative(ROOT, p).replaceAll("\\", "/");
}

async function exists(target) {
  try {
    await access(target, fsConstants.F_OK);
    return true;
  } catch {
    return false;
  }
}

function logOk(label, detail = "") {
  console.log(`[ok] ${label}${detail ? ` - ${detail}` : ""}`);
}

function logWarn(label, detail = "") {
  const msg = `${label}${detail ? ` - ${detail}` : ""}`;
  warnings.push(msg);
  console.warn(`[warn] ${msg}`);
}

function logFail(label, detail = "") {
  const msg = `${label}${detail ? ` - ${detail}` : ""}`;
  failures.push(msg);
  console.error(`[fail] ${msg}`);
}

function runCommand(label, command, args, cwd = ROOT) {
  const res = spawnSync(command, args, {
    cwd,
    encoding: "utf8",
    shell: false,
  });

  if (res.status !== 0) {
    const stderr = (res.stderr || "").trim();
    const stdout = (res.stdout || "").trim();
    const detail = stderr || stdout || `exit ${res.status}`;
    throw new Error(detail);
  }

  logOk(label);
  return res;
}

function runNpxCommand(label, args, cwd = ROOT) {
  if (process.platform === "win32") {
    return runCommand(label, "cmd.exe", ["/d", "/s", "/c", `npx ${args.join(" ")}`], cwd);
  }
  return runCommand(label, "npx", args, cwd);
}

async function assertFileMinSize(label, filePath, minSize = 1) {
  if (!(await exists(filePath))) {
    throw new Error(`file non trovato: ${rel(filePath)}`);
  }
  const info = await stat(filePath);
  if (info.size < minSize) {
    throw new Error(`dimensione troppo piccola (${info.size} B): ${rel(filePath)}`);
  }
  logOk(label, `${rel(filePath)} (${info.size} B)`);
}

async function main() {
  const appJs = path.join(ROOT, "web", "app.js");
  const capacitorConfigPath = path.join(ROOT, "capacitor.config.json");
  const bundleDir = path.join(ROOT, "mobile-shell", "www");
  const bundleDataset = path.join(bundleDir, "data", "current-dataset.json");
  const bundleConfig = path.join(bundleDir, "app-config.js");
  const androidDataset = path.join(ROOT, "android", "app", "src", "main", "assets", "public", "data", "current-dataset.json");
  const iosDataset = path.join(ROOT, "ios", "App", "App", "public", "data", "current-dataset.json");

  try {
    runCommand("Sintassi web/app.js", process.execPath, ["--check", appJs]);
  } catch (err) {
    logFail("Sintassi web/app.js", err.message);
  }

  try {
    const raw = await readFile(capacitorConfigPath, "utf8");
    const cfg = JSON.parse(raw);
    if (cfg.webDir !== "mobile-shell/www") {
      throw new Error(`webDir inatteso: ${cfg.webDir}`);
    }
    logOk("Config Capacitor", `webDir=${cfg.webDir}`);
  } catch (err) {
    logFail("Config Capacitor", err.message);
  }

  try {
    runCommand("Build bundle mobile", process.execPath, [path.join(ROOT, "scripts", "build_mobile_bundle.mjs")]);
  } catch (err) {
    logFail("Build bundle mobile", err.message);
  }

  try {
    await assertFileMinSize("Bundle index", path.join(bundleDir, "index.html"), 1000);
    await assertFileMinSize("Bundle app.js", path.join(bundleDir, "app.js"), 1000);
    await assertFileMinSize("Bundle app-config", bundleConfig, 50);
    await assertFileMinSize("Bundle dataset", bundleDataset, 1_000_000);

    const rawConfig = await readFile(bundleConfig, "utf8");
    if (!rawConfig.includes("useServerApi: false")) throw new Error("config mobile non forza useServerApi: false");
    if (!rawConfig.includes('datasetUrl: "./data/current-dataset.json"')) {
      throw new Error("config mobile non punta al dataset bundle");
    }
    logOk("Config runtime mobile", "dataset bundle + offline mode");
  } catch (err) {
    logFail("Bundle mobile", err.message);
  }

  try {
    runNpxCommand("Capacitor sync", ["cap", "sync"]);
  } catch (err) {
    logFail("Capacitor sync", err.message);
  }

  if (await exists(path.join(ROOT, "android"))) {
    try {
      await assertFileMinSize("Asset Android dataset", androidDataset, 1_000_000);
    } catch (err) {
      logFail("Asset Android", err.message);
    }
  } else {
    logWarn("Piattaforma Android", "cartella android/ non presente");
  }

  if (await exists(path.join(ROOT, "ios"))) {
    try {
      await assertFileMinSize("Asset iOS dataset", iosDataset, 1_000_000);
    } catch (err) {
      logFail("Asset iOS", err.message);
    }
  } else {
    logWarn("Piattaforma iOS", "cartella ios/ non presente");
  }

  const javaCheck = spawnSync(process.platform === "win32" ? "where" : "which", [process.platform === "win32" ? "java" : "java"], {
    cwd: ROOT,
    encoding: "utf8",
    shell: false,
  });
  if (javaCheck.status === 0) {
    logOk("Toolchain Java", "java rilevato");
  } else {
    logWarn("Toolchain Java", "java/JAVA_HOME non configurati: build Android non eseguibile in questo ambiente");
  }

  if (process.platform === "darwin") {
    const xcodeCheck = spawnSync("xcodebuild", ["-version"], {
      cwd: ROOT,
      encoding: "utf8",
      shell: false,
    });
    if (xcodeCheck.status === 0) {
      logOk("Toolchain Xcode", "xcodebuild rilevato");
    } else {
      logWarn("Toolchain Xcode", "xcodebuild non disponibile");
    }
  } else {
    logWarn("Toolchain Xcode", "test build iOS non eseguibile fuori da macOS");
  }

  console.log("");
  console.log(`Smoke test mobile completato: ${failures.length ? "KO" : "OK"}`);
  console.log(`- failure: ${failures.length}`);
  console.log(`- warning: ${warnings.length}`);

  if (failures.length) {
    process.exitCode = 1;
  }
}

main().catch((err) => {
  console.error(`[fail] test runner - ${err?.message || err}`);
  process.exitCode = 1;
});
