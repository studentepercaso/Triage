import { readFileSync } from "node:fs";

const html = readFileSync("web/index.html", "utf8");
const css = readFileSync("web/styles.css", "utf8");
const app = readFileSync("web/app.js", "utf8");

let failures = 0;
function check(label, condition, detail = "") {
  if (condition) {
    console.log(`[ OK ] ${label}${detail ? ` -> ${detail}` : ""}`);
  } else {
    failures += 1;
    console.error(`[FAIL] ${label}${detail ? ` -> ${detail}` : ""}`);
  }
}

const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map((match) => match[1]);
const duplicateIds = [...new Set(ids.filter((id, index) => ids.indexOf(id) !== index))];
check("ID HTML univoci", duplicateIds.length === 0, duplicateIds.join(", "));

const emergencyButtons = [...html.matchAll(/<button\b[^>]*class="[^"]*emergency-chip[^"]*"[^>]*>/g)].map((match) => match[0]);
check("8 scorciatoie emergenza", emergencyButtons.length === 8, String(emergencyButtons.length));
check("ogni emergenza ha data-red-flag", emergencyButtons.every((button) => /\bdata-red-flag="[^"]+"/.test(button)));

check("ricerca esposta come combobox", /id="queryInput"[\s\S]*?role="combobox"/.test(html));
check("lista risultati etichettata", /id="resultsList"[^>]*role="listbox"/.test(html));
check("dialog modale descritto", /role="dialog"[^>]*aria-describedby="aboutDescription"[^>]*tabindex="-1"/.test(html));
check("tab inattivo fuori dal tab order", /id="tabBtnTriage"[^>]*tabindex="-1"/.test(html));
check("regioni live per stati principali", ["metaLeft", "resultsSummary", "triageStatus", "triageCloseStatus", "triageFeedbackStatus"].every((id) => new RegExp(`id="${id}"[^>]*aria-live=`).test(html)));

check("relay tab anche per tastiera", app.includes('document.addEventListener("vetapp:tabchange"'));
check("risultati attivabili con Invio/Spazio", app.includes('e.key !== "Enter" && e.key !== " "'));
check("focus confinato nel dialog", app.includes('if (e.key === "Tab")') && app.includes("aboutReturnFocus"));
check("nessuna autoselezione del primo paziente", !app.includes("if (!desired && state.patients.length)"));
check("paziente sincronizzato col segnalamento", app.includes("function syncPatientToTriageSignalment"));
check("cache cliniche invalidate al reload", app.includes("__pathologyProfilesBuilt = false;") && app.includes("state._crossLinkIndex = null;"));
check("fonti strutturate e link canonici", app.includes("function formatExternalSourcesHtml") && app.includes("canonical.canonical_url"));
check("salvataggi locali restituiscono esito", /function saveLocalJsonArray[\s\S]*?return true;[\s\S]*?return false;/.test(app));
check("supporto reduced motion", css.includes("@media (prefers-reduced-motion: reduce)"));

function rgb(hex) {
  return [1, 3, 5].map((index) => Number.parseInt(hex.slice(index, index + 2), 16) / 255);
}
function luminance(hex) {
  const channels = rgb(hex).map((value) => value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4);
  return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
}
function contrast(left, right) {
  const values = [luminance(left), luminance(right)].sort((a, b) => b - a);
  return (values[0] + 0.05) / (values[1] + 0.05);
}

const contrastPairs = [
  ["testo light", "#1a2e30", "#ffffff"],
  ["muted light", "#3f625f", "#ffffff"],
  ["primary light", "#ffffff", "#087565"],
  ["danger light", "#ffffff", "#a52f36"],
  ["testo dark", "#e4f0ee", "#102122"],
  ["muted dark", "#a3c0bd", "#102122"],
  ["primary dark", "#062d27", "#35bda7"],
  ["danger dark", "#321014", "#ff8c92"],
];
for (const [label, foreground, background] of contrastPairs) {
  const ratio = contrast(foreground, background);
  check(`contrasto ${label} >= 4.5:1`, ratio >= 4.5, `${ratio.toFixed(2)}:1`);
}

for (const filename of ["app.js", "index.html", "styles.css"]) {
  const web = readFileSync(`web/${filename}`, "utf8");
  const mobile = readFileSync(`mobile-shell/www/${filename}`, "utf8");
  check(`bundle mobile sincronizzato: ${filename}`, web === mobile);
}

if (failures) {
  console.error(`\nRISULTATO UX: ${failures} invarianti fallite`);
  process.exit(1);
}
console.log("\nRISULTATO UX: TUTTE LE INVARIANTI OK");
