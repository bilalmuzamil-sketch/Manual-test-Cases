// p65b (redo of p65: switch location via the avatar menu's "Change Location" item, then pick Fort Worth) — 4 Dec 2026, run 66: clean redo of 333985 (log time in each location's own clock) and a narrow-window look for 333992.
// Why a redo: in p40b both pictures showed Fort Worth in the header (the shared Admin was already there), so no real switch happened,
// and the times at a location on America/Edmonton read one hour later than Edmonton's clock (UTC-6, not UTC-7).
// Rule 125/143: side A runs in a browser on America/Edmonton (= South Dallas's zone); side B in a browser on Asia/Karachi (= Fort Worth's zone for the test).
// All four zones are recorded on both sides; the UTC instant of the change is taken from the clock so the expected readings are computed, not assumed.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./p65b/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = {}; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const SD = 'b3c8c820-f815-4cf1-8938-10956c5ee71a';
const fmt = (ms, tz) => new Intl.DateTimeFormat('en-US', { timeZone: tz, month: 'short', day: 'numeric', year: 'numeric', hour: '2-digit', minute: '2-digit', hour12: true }).format(new Date(ms));
const kit = (s) => { const p = s.page; const c = CT(s);
  const header = async () => (await p.locator('header').innerText()).replace(/\s+/g, ' ').slice(-45);
  const ls = async () => p.evaluate(() => ({ location: localStorage.getItem('location'), timezone: localStorage.getItem('timezone'), browser: Intl.DateTimeFormat().resolvedOptions().timeZone }));
  const openLog = async () => { await c.open(); await p.locator('button[aria-label="More actions"]').first().click(); await p.waitForTimeout(800); await p.locator('.q-menu:visible').last().getByText('Audit Log', { exact: true }).click(); await p.waitForTimeout(3500); };
  const logRows = async () => (await p.locator('.q-dialog:visible').last().locator('tbody tr').evaluateAll((trs) => trs.map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\s+/g, ' ').trim())))).filter((r) => r.length > 1 && r.join('').trim());
  const locRows = async () => { await p.goto(`https://${s.HOST}/administration/locations`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4500); return p.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); };
  const setTz = async (loc, tz, word) => { await locRows(); await p.locator('main tbody tr', { hasText: loc }).first().locator('button, i').filter({ hasText: /edit/ }).last().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last(); const f = d.locator('.q-field').filter({ hasText: /Time ?zone/i }).first(); if ((await f.innerText()).includes(tz)) { await p.keyboard.press('Escape'); return 'already'; } await f.click(); await p.waitForTimeout(800); await p.keyboard.type(word); await p.waitForTimeout(1500); await p.locator('.q-menu:visible .q-item').filter({ hasText: tz }).first().click(); await p.waitForTimeout(800); await d.locator('button').filter({ hasText: /^\s*Save/ }).last().click(); await p.waitForTimeout(3000); return 'set'; };
  return { p, c, header, ls, openLog, logRows, locRows, setTz }; };
let A, B;
try {
  process.env.TZID = 'America/Edmonton'; A = await qaStart(OUT + 'A'); const a = kit(A); const ma = MV(A);
  // Fort Worth on Karachi for side B; South Dallas stays on Edmonton.
  o.setFW = await a.setTz('Fort Worth', 'Asia/Karachi', 'Karachi'); o.locations = await a.locRows();
  // Side A = South Dallas: select it the way the app does, then prove it on screen.
  o.chA = (await ma.call('/api/iam/change-location', { workplace_id: SD, workplace_timezone: 'America/Edmonton' })).status;
  await a.p.evaluate((id) => { localStorage.setItem('location', JSON.stringify(id)); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }, SD);
  await a.c.open(); o.headerA = await a.header(); o.zonesA = await a.ls();
  // Net 50 active, then deactivate it and note the instant.
  await a.c.open('Inactive'); o.re = await a.c.menu('Net 50', 'Reactivate'); await a.c.open();
  o.t0 = Date.now(); o.de = await a.c.menu('Net 50', 'Deactivate'); o.t1 = Date.now(); await a.p.waitForTimeout(1500);
  o.expectA = fmt(o.t0, 'America/Edmonton') + ' .. ' + fmt(o.t1, 'America/Edmonton'); o.expectB = fmt(o.t0, 'Asia/Karachi'); o.utc = new Date(o.t0).toISOString();
  await a.openLog(); o.rowA = (await a.logRows())[0]; o.picA = await A.shot('985-A-south-dallas-log'); await a.p.keyboard.press('Escape'); save();
  // Side B: a browser on Karachi; switch location through the header menu (record what the menu offers), fall back to the app's own call.
  process.env.TZID = 'Asia/Karachi'; B = await qaStart(OUT + 'B'); const b = kit(B); const mb = MV(B);
  await b.c.open(); o.headerB0 = await b.header();
  try { await b.p.locator('header').getByText(/Service Cent|Fleet Cent/).first().click({ timeout: 8000 }); await b.p.waitForTimeout(1500); o.menuText = (await b.p.locator('.q-menu:visible').last().innerText()).replace(/\s+/g, ' ').slice(0, 400); o.picMenu = await B.shot('985-B-location-menu');
    await b.p.locator('.q-menu:visible').last().getByText(/Change Location/).first().click(); await b.p.waitForTimeout(2000); o.picker = (await b.p.locator('.q-dialog:visible, .q-menu:visible').last().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400); o.picPicker = await B.shot('985-B-change-location'); let opt = b.p.locator('.q-dialog:visible .q-item, .q-dialog:visible [role=option], .q-dialog:visible .q-radio, .q-menu:visible .q-item, .q-menu:visible [role=option]', { hasText: 'Fort Worth' }).first(); if (!(await opt.count())) { const f = b.p.locator('.q-dialog:visible .q-field, .q-dialog:visible .q-select').first(); if (await f.count()) { await f.click(); await b.p.waitForTimeout(1500); opt = b.p.locator('.q-menu:visible .q-item', { hasText: 'Fort Worth' }).first(); } } o.optCount = await opt.count(); if (o.optCount) { await opt.click(); await b.p.waitForTimeout(2500); const ok = b.p.locator('.q-dialog:visible button').filter({ hasText: /save|change|confirm|apply|ok/i }).last(); if (await ok.count()) { o.okBtn = (await ok.innerText()).trim(); await ok.click(); } await b.p.waitForTimeout(6000); o.switchBy = 'avatar menu > Change Location'; } } catch (e) { o.menuErr = String(e).slice(0, 200); }
  await b.c.open(); o.headerB = await b.header();
  if (!/Fort Worth/.test(o.headerB)) { const loc = await mb.call('/api/workplaces?pagination[rowsPerPage]=50', null).catch(() => null); o.switchBy = 'app call'; o.locList = loc?.status; }
  o.zonesB = await b.ls(); await b.openLog(); const rows = await b.logRows(); o.rowB = rows.find((x) => x[0] === o.rowA?.[0] && x[2] === o.rowA?.[2]); o.rowB0 = rows[0]; o.picB = await B.shot('985-B-fort-worth-log'); await b.p.keyboard.press('Escape'); save();
  // 333992 at a narrow window: the long rename row must wrap, nothing cut off.
  await b.p.setViewportSize({ width: 900, height: 900 }); await b.openLog(); const dlg = b.p.locator('.q-dialog:visible').last(); await dlg.locator('text=Search').first().click().catch(() => {}); await b.p.waitForTimeout(500); await dlg.locator('input').first().fill('Renamed Long Name').catch(() => {}); await b.p.waitForTimeout(2000);
  o.r992 = await dlg.locator('tbody tr').evaluateAll((trs) => trs.map((tr) => { const td = [...tr.querySelectorAll('td')][2]; return td ? { text: td.innerText.replace(/\s+/g, ' ').trim(), h: td.getBoundingClientRect().height, sw: td.scrollWidth, cw: td.clientWidth } : null; }).filter((x) => x && x.text));
  o.pic992 = await B.shot('992-narrow-window'); await b.p.setViewportSize({ width: 1440, height: 900 }); save();
} catch (e) { o.ERR = String(e).slice(0, 400); try { o.errPic = await (B || A).shot('error'); } catch {} }
// Restore: Admin back at South Dallas, Fort Worth back on Edmonton, Net 50 left inactive is fine (test data) but reactivate to keep the list as found.
try { const a = kit(A); const ma = MV(A); o.back = (await ma.call('/api/iam/change-location', { workplace_id: SD, workplace_timezone: 'America/Edmonton' })).status; o.fwBack = await a.setTz('Fort Worth', 'America/Edmonton', 'Edmonton'); o.locationsEnd = await a.locRows(); await a.c.open('Inactive'); o.reEnd = await a.c.menu('Net 50', 'Reactivate'); await a.c.open(); o.headerEnd = await a.header(); } catch (e) { o.restoreErr = String(e).slice(0, 300); }
save(); console.log(JSON.stringify(o, null, 1)); await A?.close(); await B?.close(); process.exit(0);
