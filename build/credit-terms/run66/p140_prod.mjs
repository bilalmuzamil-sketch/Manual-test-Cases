// p140_prod.mjs — 4 Dec 2026, run 66 333917 on production (QA lead's ruling): work order S1-1776 belongs to Truck Hill 1. Switch to Trucks Hill 2 (the screen's own
// switch: avatar > Change Location; the same call the app makes, /api/iam/change-location, plus the page's stored location), open the work order's link and its Finance
// tab, and read where the page lands; also the top search for "1776". Location put back on Truck Hill 1 at the end.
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
const WO = 'a7eb02fc-682a-4ba9-b4b3-499603cfe6b8', B2 = 'b617914c-16e9-4485-8e8b-193cd86aa416';
const sw = async (id) => { const r = await call('/api/iam/change-location', { workplace_id: id, workplace_timezone: 'America/Edmonton' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, id); return r.status; };
try {
  await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); o.swA = await sw(LOC); await p.goto(APP + '/workorders/' + WO + '/finance', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000); o.atA = { url: p.url().replace(APP, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 160) }; o.pic1 = await shot('A-wo-finance');
  o.swB = await sw(B2); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o.header = (await p.locator('header').innerText()).replace(/\s+/g, ' ').slice(-60);
  await p.goto(APP + '/workorders/' + WO + '/finance', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.atB = { url: p.url().replace(APP, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 200) }; o.pic2 = await shot('B-wo-link');
  await p.locator('header').getByText(/Searc/).first().click().catch(() => {}); await p.waitForTimeout(800); await p.keyboard.type('1776', { delay: 60 }); await p.waitForTimeout(4000); o.search = (await p.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).join(' | ').replace(/\s+/g, ' ').slice(0, 300); o.pic3 = await shot('B-search');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
try { o.back = await sw(LOC); } catch {}

o.toasts = toasts; save(); console.log(JSON.stringify(o).slice(0, 4000)); await b.close(); process.exit(0);
