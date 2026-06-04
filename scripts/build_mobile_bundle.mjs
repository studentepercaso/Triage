import { cp, mkdir, readFile, rm, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, "..");
const WEB_DIR = path.join(ROOT, "web");
const OUT_DIR = path.join(ROOT, "mobile-shell", "www");
const OUT_DATA_DIR = path.join(OUT_DIR, "data");
const DATASET_SOURCE = path.join(
  ROOT,
  "veterinary_database_tradotto_pulito_rimappato_aggiornato_v7_inline_farmaci_it_repair_full_linee_guida_web.json"
);

const STATIC_FILES = ["index.html", "styles.css", "app.js", "manifest.webmanifest", "sw.js"];
const STATIC_DIRS = ["icons"];

async function exists(target) {
  try {
    await stat(target);
    return true;
  } catch {
    return false;
  }
}

async function main() {
  if (!(await exists(DATASET_SOURCE))) {
    throw new Error(`Dataset attivo non trovato: ${DATASET_SOURCE}`);
  }

  await rm(OUT_DIR, { recursive: true, force: true });
  await mkdir(OUT_DATA_DIR, { recursive: true });

  for (const file of STATIC_FILES) {
    await cp(path.join(WEB_DIR, file), path.join(OUT_DIR, file));
  }
  for (const dir of STATIC_DIRS) {
    await cp(path.join(WEB_DIR, dir), path.join(OUT_DIR, dir), { recursive: true });
  }

  await cp(DATASET_SOURCE, path.join(OUT_DATA_DIR, "current-dataset.json"));

  const rawDataset = JSON.parse(await readFile(DATASET_SOURCE, "utf8"));
  const meta = rawDataset?.metadata && typeof rawDataset.metadata === "object" ? rawDataset.metadata : {};
  const datasetLabel = `Bundle mobile locale${meta?.totale_voci ? ` (${meta.totale_voci} voci)` : ""}`;

  const mobileConfig = `window.VETAPP_CONFIG = {\n  datasetUrl: "./data/current-dataset.json",\n  datasetLabel: ${JSON.stringify(
    datasetLabel
  )},\n  apiBaseUrl: "",\n  useServerApi: false,\n  mobileMode: true,\n  enableServiceWorker: false,\n  hideExternalLinks: true\n};\n`;
  await writeFile(path.join(OUT_DIR, "app-config.js"), mobileConfig, "utf8");

  const buildMeta = {
    built_at: new Date().toISOString(),
    dataset_source: path.relative(ROOT, DATASET_SOURCE).replaceAll("\\", "/"),
    output_dir: path.relative(ROOT, OUT_DIR).replaceAll("\\", "/"),
    total_voci: meta?.totale_voci ?? null,
    versione: meta?.versione ?? null
  };
  await writeFile(path.join(OUT_DIR, "mobile-build.json"), JSON.stringify(buildMeta, null, 2), "utf8");

  console.log(`[mobile] bundle creato in ${path.relative(ROOT, OUT_DIR)}`);
  console.log(`[mobile] dataset copiato in ${path.relative(ROOT, path.join(OUT_DATA_DIR, "current-dataset.json"))}`);
}

main().catch((err) => {
  console.error(`[mobile] errore: ${err?.message || err}`);
  process.exitCode = 1;
});
