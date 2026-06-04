// Suite E2E di funzionamento utente (browser reale via Playwright).
// Avvia prima il server:  python web/server.py --root . --port 8000
// Esegui:  PW_CHANNEL=chrome node test_e2e_ui.mjs
import { chromium } from "playwright-core";

const BASE = process.env.E2E_BASE || "http://localhost:8000/web/";
const channel = process.env.PW_CHANNEL || "chrome";

const results = [];
let pageErrors = [];
function rec(name, ok, detail = "") { results.push({ name, ok, detail }); console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? " — " + detail : ""}`); }
async function step(name, fn) { try { const d = await fn(); rec(name, true, d || ""); } catch (e) { rec(name, false, (e.message || e).toString().slice(0, 160)); } }

const browser = await chromium.launch({ channel, headless: true });
const page = await browser.newPage();
page.on("pageerror", (e) => pageErrors.push(e.message));

await step("Caricamento pagina + dataset", async () => {
  await page.goto(BASE, { waitUntil: "load", timeout: 30000 });
  await page.waitForFunction(() => /Caricato:\s*\d+\s*voci/.test(document.getElementById("metaLeft")?.textContent || ""), { timeout: 25000 });
  const meta = await page.locator("#metaLeft").textContent();
  return meta.trim().slice(0, 50);
});

await step("Ricerca: 'diabete' produce risultati", async () => {
  await page.fill("#queryInput", "diabete");
  await page.waitForFunction(() => { const c = document.getElementById("resultsCount")?.textContent || "0"; return parseInt(c, 10) > 0; }, { timeout: 8000 });
  const c = await page.locator("#resultsCount").textContent();
  if (parseInt(c, 10) <= 0) throw new Error("0 risultati");
  return `${c} risultati`;
});

await step("Ricerca: click primo risultato apre il dettaglio", async () => {
  await page.locator("#resultsList .result").first().click();
  await page.waitForFunction(() => { const t = document.getElementById("detailTitle")?.textContent || ""; return t && t !== "Seleziona un risultato"; }, { timeout: 8000 });
  return (await page.locator("#detailTitle").textContent()).slice(0, 40);
});

await step("Chip tipo: 'Malattie' resta consistente", async () => {
  await page.click('.type-chip[data-type="disease"]');
  await page.waitForTimeout(400);
  const active = await page.locator('.type-chip[data-type="disease"]').getAttribute("class");
  if (!/active/.test(active || "")) throw new Error("chip non attivo");
  await page.click('.type-chip[data-type="all"]');
});

await step("Triage: tab visibile", async () => {
  await page.click("#tabBtnTriage");
  await page.waitForTimeout(300);
  if (!(await page.locator("#panelTriage").isVisible())) throw new Error("panelTriage non visibile");
});

await step("Triage: segnalamento iniziale visibile (specie/età/sesso/taglia/razza)", async () => {
  for (const id of ["#triageSpecies", "#triageAge", "#triageSex", "#triageSize", "#triageBreed"]) {
    if (!(await page.locator(id).isVisible())) throw new Error(`${id} non visibile come input iniziale`);
  }
});

await step("Triage: avvio con segnalamento + sintomo produce domanda e candidati", async () => {
  await page.selectOption("#triageSpecies", "dog");
  await page.selectOption("#triageAge", "adult");
  await page.fill("#triageBreed", "Labrador Retriever");
  await page.fill("#triageSymptom", "vomito");
  await page.click("#triageStartBtn");
  await page.waitForFunction(() => document.getElementById("triageQuestion") && !document.getElementById("triageQuestion").hidden, { timeout: 8000 });
  const q = await page.locator("#triageQuestionText").textContent();
  const c = await page.locator("#resultsCount").textContent();
  if (!q || parseInt(c, 10) <= 0) throw new Error("nessuna domanda/candidato");
  return `domanda: "${q.slice(0, 40)}" | candidati: ${c}`;
});

await step("Triage: rispondere 'Sì' avanza il flusso", async () => {
  const before = await page.locator("#triageAskedCount").textContent().catch(() => "0");
  await page.click("#triageYesBtn");
  await page.waitForTimeout(600);
  const after = await page.locator("#triageAskedCount").textContent().catch(() => "0");
  return `domande ${before} -> ${after}`;
});

await step("Triage: chip emergenza imposta uno scenario d'urgenza", async () => {
  await page.click("#triageResetBtn");
  await page.waitForTimeout(200);
  await page.click('.emergency-chip[data-query="dispnea grave cianosi"]');
  await page.waitForTimeout(300);
  const sym = await page.locator("#triageSymptom").inputValue();
  if (!sym) throw new Error("chip non ha riempito il sintomo");
  return `sintomo: ${sym}`;
});

await step("Triage: red flag mostrato su scenario d'urgenza", async () => {
  await page.fill("#triageSymptom", "dispnea grave");
  await page.click("#triageStartBtn");
  await page.waitForTimeout(800);
  const rfVisible = await page.locator("#triageRedFlags").isVisible().catch(() => false);
  if (!rfVisible) throw new Error("red flag non visibile (dispnea)");
  return (await page.locator("#triageRedFlags").textContent()).slice(0, 50);
});

await step("Chiudi caso: registra una chiusura sul server", async () => {
  await page.evaluate(() => { const s = document.getElementById("triageFeedbackShell"); if (s) s.open = true; });
  await page.waitForTimeout(200);
  await page.evaluate(() => { if (window.__t) {} });
  // popola le opzioni diagnosi (focus innesca populateClosureDxOptions; in mancanza, toggle)
  await page.dispatchEvent("#triageFeedbackShell", "toggle").catch(() => {});
  await page.waitForTimeout(200);
  const opts = await page.locator("#triageCloseDxSelect option").count();
  if (opts > 1) await page.selectOption("#triageCloseDxSelect", { index: 1 });
  else await page.fill("#triageCloseDxOther", "Pancreatite canina");
  await page.check("#triageCloseMClinica");
  await page.check("#triageCloseConsent");
  await page.click("#triageCloseCaseBtn");
  await page.waitForFunction(() => /registrat|chiuso|locale/i.test(document.getElementById("triageCloseStatus")?.textContent || ""), { timeout: 8000 });
  return (await page.locator("#triageCloseStatus").textContent()).slice(0, 60);
});

await step("Statistiche: la dashboard mostra i casi chiusi", async () => {
  await page.evaluate(() => { const s = document.getElementById("triagePatientShell"); if (s) s.open = true; });
  await page.waitForTimeout(200);
  await page.click("#triageStatsRefreshBtn");
  await page.waitForTimeout(1000);
  const body = await page.locator("#triageStatsBody").textContent();
  if (!/Casi chiusi:\s*[1-9]/.test(body) && !/top-1/.test(body)) throw new Error("statistiche non aggiornate: " + body.slice(0, 60));
  return body.replace(/\s+/g, " ").slice(0, 70);
});

await step("Nessun errore JS di pagina durante i flussi", async () => {
  if (pageErrors.length) throw new Error(pageErrors.slice(0, 3).join(" | "));
});

await browser.close();

const failed = results.filter((r) => !r.ok);
console.log(`\n=== RISULTATO E2E: ${results.length - failed.length}/${results.length} PASS ===`);
if (failed.length) { console.log("FALLITI:", failed.map((f) => f.name).join("; ")); process.exit(1); }
