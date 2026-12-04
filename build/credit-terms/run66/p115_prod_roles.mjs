// p115_prod_roles.mjs — 4 Dec 2026, run 66 333782: production's Create Custom Role → Settings switched on → its sub-switches, to compare with the QA site's seven
// (App Settings, Service, Parts, Finance, Integrations, Data Import, View/Manage Wages). Nothing is saved (Cancel). Header of p101 kept below.
// p101_prod.mjs — 4 Dec 2026, QA lead: "Yes expected IF prod behaves the same way - Always verify on prod when a confusion or such question arises."
// Question (run 66, 333965 / 333921): on the QA site, closing the payment window (X) after Create Invoice takes a Net 30 / shop-term invoice back off,
// while the tests expect it to stay. Production (app.shopview.com, dummy data, second admin test account — never the QA lead's own) is checked the same day:
// a Net 30 customer, a complete + reviewed work order at Truck Hill 1, Finance > Create Invoice, close the payment window with X, then read the work order.
// Session: PHPSESSID from /tmp/shopview/prod-cookies.txt (password sign-in, ENVIRONMENT-CREDENTIALS §1). Rule 143: zones recorded; production build read on screen.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./p115/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = { utc: new Date().toISOString() }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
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
  await p.goto(APP + '/administration/roles-permissions', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.url = p.url(); o.bundle = await p.evaluate(() => [...document.scripts].map((s) => s.src).filter((x) => /index/.test(x)).join(' '));
  await p.getByRole('button', { name: /Create Custom Role/i }).first().click(); await p.waitForTimeout(3000); const sk = p.locator('.q-dialog:visible button').filter({ hasText: /^\s*Skip\s*$/ }); o.skip = await sk.count(); if (o.skip) { await sk.first().click(); await p.waitForTimeout(3000); }
  const lab = p.getByText('Application configuration and administration.', { exact: false }).first(); o.found = await lab.count(); await lab.scrollIntoViewIfNeeded().catch(() => {});
  const tog = lab.locator('xpath=ancestor::*[.//*[@role="switch" or contains(@class,"q-toggle")]][1]').locator('[role=switch], .q-toggle').first(); o.tog = await tog.count(); if (o.tog) await tog.click(); await p.waitForTimeout(1500);
  const t = (await p.locator('body').innerText()).replace(/\s+/g, ' '); const i = t.indexOf('Application configuration and administration.'); o.after = t.slice(i, i + 400); o.pic = await shot('prod-settings-on');
  const c = p.getByRole('button', { name: /^\s*Cancel\s*$/ }).last(); if (await c.count()) await c.click();
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
save(); console.log(JSON.stringify(o).slice(0, 1500)); await b.close(); process.exit(0);
