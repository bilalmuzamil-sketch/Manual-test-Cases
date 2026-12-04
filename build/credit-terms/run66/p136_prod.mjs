// p136_prod.mjs — 4 Dec 2026, run 66 retest of the Blocked tests (QA lead: "retest those and try to unblock yourself"; standing ruling "Yes expected IF prod behaves
// the same way - Always verify on prod"). Production (app.shopview.com, dummy data, second admin test account) — what it has for the held questions:
// (a) is there a Credit Terms page; (b) New Customer: labels and what the Credit Terms / Credit Limit fields show (Default tag?); (c) a customer saved with a name only:
// its card lines (Credit term / Credit limit?) and Edit Customer's Credit Limit when nothing was typed; (d) a customer with an address: its card lines.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./'+process.env.PDIR+'/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = { utc: new Date().toISOString() }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c';
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: 'bilal.muzamil+serviceadvisornoreports@shopview.com', password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const loginData = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; o.fePerms = (fep?.fe_permissions || []).length;
await ctx.addInitScript(([user, fep]) => { try { localStorage.setItem('user', JSON.stringify({ data: user })); if (fep) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(fep)); if (user?.token) localStorage.setItem('token', user.token); } catch (e) {} }, [loginData, fep]);
await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); p.setDefaultTimeout(30000); let n = 0; const shot = async (t) => { const f = OUT + String(++n).padStart(2, '0') + '-' + t + '.png'; await p.screenshot({ path: f }).catch(() => {}); return f; };
const call = (path, body, method = 'POST') => p.evaluate(async ([u, bd, m, loc]) => { const r = await fetch(u, { method: m, credentials: 'include', headers: { 'content-type': 'application/json', accept: 'application/json', 'x-location-id': loc }, body: bd ? JSON.stringify(bd) : undefined }); const t = await r.text(); let j; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: r.status, j }; }, [API + path, body, method, LOC]);
const toasts = []; setInterval(async () => { try { for (const t of await p.evaluate(() => [...document.querySelectorAll('.q-notification')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()))) if (!toasts.includes(t)) toasts.push(t); } catch {} }, 150);
const T = String(Date.now() % 10000).padStart(4, '0');
try {
  await p.goto(APP + '/customers', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
  o.version = (await p.locator('body').innerText().catch(() => '')).match(/v\d{2}\.\d+\.\d+[-\w]*/)?.[0] || 'not on screen';
  const ct = await call('/api/organizations/finance/credit-terms', null, 'GET'); o.ctApi = ct.status;
  await p.goto(APP + '/administration/credit-terms', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o.ctPage = { url: p.url().replace(APP, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 200) }; o.pic1 = await shot('prod-credit-terms');
  await p.goto(APP + '/customers', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); await p.getByRole('button', { name: /New Customer/i }).first().click(); await p.waitForTimeout(4000);
  const D = p.locator('.q-dialog:visible').last(); o.ncLabels = (await D.locator('.q-field__label').allInnerTexts()).map((x) => x.trim());
  o.ncCredit = await D.locator('.q-field').filter({ hasText: /Credit|Terms/i }).evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
  o.pic2 = await shot('prod-new-customer');
  const nm = 'ZZ CT Prod NameOnly ' + T; await D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Customer Name|^\s*Name/ }) }).first().locator('input').fill(nm);
  await D.locator('button').filter({ hasText: /^\s*Save\s*$/ }).last().click(); await p.waitForTimeout(5000); o.afterSave = { toasts: [...toasts], dialogs: await p.locator('.q-dialog:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').slice(0, 80))) }; o.pic3 = await shot('prod-after-save');
  for (let i = 0; i < 3 && (await p.locator('.q-dialog:visible').count()); i++) { await p.keyboard.press('Escape'); await p.waitForTimeout(800); const x = p.locator('.q-dialog:visible button').filter({ hasText: /^\s*(close|Cancel|Skip)\s*$/i }).last(); if (await x.count()) await x.click().catch(() => {}); await p.waitForTimeout(800); }
  const lst = await call('/api/customers?search=' + encodeURIComponent(nm), null, 'GET'); const id = JSON.stringify(lst.j).match(/"(?:company_)?id":"([0-9a-f-]{36})"/)?.[1]; o.newId = !!id;
  if (id) { await p.goto(APP + '/customers/' + id, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.cardNameOnly = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 500); o.pic4 = await shot('prod-card-nameonly');
    const ed = p.locator('main').getByText('edit', { exact: true }).first(); if (await ed.count()) { await ed.click(); await p.waitForTimeout(3500); o.editCredit = await p.locator('.q-dialog:visible .q-field').filter({ hasText: /Credit/i }).evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); o.pic5 = await shot('prod-edit-nameonly'); await p.keyboard.press('Escape'); }
    const v = await call('/api/customers/view/' + id, null, 'GET'); o.stored = { term: v.j?.data?.company?.credit_term, limit: v.j?.data?.company?.credit_limit }; }
  const all = await call('/api/customers?pagination%5BrowsPerPage%5D=50', null, 'GET'); const withAddr = (JSON.stringify(all.j).match(/"id":"([0-9a-f-]{36})"[^}]{0,400}"address(?:_1|1)?":"[^"]+"/) || [])[1];
  if (withAddr) { await p.goto(APP + '/customers/' + withAddr, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.cardWithAddr = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 500); o.pic6 = await shot('prod-card-address'); }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
o.toasts = toasts; save(); console.log(JSON.stringify(o).slice(0, 4000)); await b.close(); process.exit(0);
