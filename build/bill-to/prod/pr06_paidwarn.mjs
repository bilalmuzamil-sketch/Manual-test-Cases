// pr06_paidwarn.mjs — 10 Dec 2026, Bill To 296763/296764/296766 (Rule 146/143): on PRODUCTION today (old code), Reverse on a PAID invoice opens a "Warning"
// window — are its buttons shown in capitals (PRD S11-R6: "in capitals, as it does today")? Nothing changes: the window is read and closed with its X.
// on its toolbar, as an Approved / In Progress one does? Read-only: open, read the toolbar buttons and the Finance ⋮ menu items, picture; nothing saved.
// Sign-in: the second admin test account of the Credit Terms passes (/tmp/shopview/prod-pass.txt — never committed), Truck Hill location.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./pr06/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c'; const o = { at: new Date().toISOString() };
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: fs.readFileSync('/tmp/shopview/prod-user.txt', 'utf8').trim(), password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const user = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; const names = (fep?.fe_permissions || []).map((x) => x.name || x); o.perms = { n: names.length, woCE: names.includes('workOrdersCreateAndEdit') };
await ctx.addInitScript(([u, f]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fep]); await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); p.setDefaultTimeout(20000); await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
const call = (path) => p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc } }); try { return { status: r.status, j: await r.json() } } catch { return { status: r.status } } }, [API + path, LOC]);
o.version = await p.evaluate(() => document.querySelector('meta[name="app-version"]')?.content || null);

let found = null;
for (let pg = 1; pg <= 5 && !found; pg++) { const inv = await call(`/api/invoices/list?per_page=50&page=${pg}`); for (const x of inv.j?.data?.collection || []) { if (/paid/i.test(x.status || x.payment_status || '') && !/partial|unpaid/i.test(x.status || x.payment_status || '') && x.work_order_id) { found = x; break; } } }
o.found = found ? { wo: found.work_order_display_number, status: found.status, pay: found.payment_status } : null;
if (found) { await p.goto(`${APP}/workorders/${found.work_order_id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(6000);
  await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1500); o.menu = await p.locator('.q-menu:visible .q-item').allInnerTexts();
  await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await p.waitForTimeout(3000);
  const d = p.locator('.q-dialog:visible').last(); o.dialog = (await d.innerText()).replace(/\s+/g, ' ');
  o.buttons = await d.locator('button').evaluateAll((es) => es.map((e) => ({ text: e.innerText.trim(), content: e.textContent.replace(/\s+/g, ' ').trim(), tt: getComputedStyle(e.querySelector('.q-btn__content') || e).textTransform })));
  await p.screenshot({ path: OUT + '1-paid-reverse-warning.png' }); await d.locator('button').filter({ hasText: /^\s*close\s*$/ }).first().click().catch(() => p.keyboard.press('Escape')); await p.waitForTimeout(1500); o.after = await p.locator('.q-dialog:visible').count(); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await b.close(); process.exit(0);
