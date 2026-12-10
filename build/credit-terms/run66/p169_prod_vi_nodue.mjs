// p169_prod_vi_nodue.mjs — header added 10 Dec 2026 so recall.py finds it — PRODUCTION: vendor invoice with no due date — how production shows it (comparison for Credit Terms).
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
// p169_prod_vi_nodue.mjs — 7 Dec 2026 (333916 second half, QA lead "never stay blocked"): on PRODUCTION (old code) make a vendor invoice for the blank-term vendor
// ZZCTPRE VendBlank016 4090 (PO → Receive with invoice date Oct 5, 2026) and read its stored due date. If the old code stores none, it is the "vendor invoice B with no
// stored due date" the test needs after the release (Vendor Bill Export must show it blank). Screen route via polib (New PO, Receive, vendor invoice page).
import { PO } from './polib.mjs';
const S = { page: p, HOST: 'app.shopview.com', shot: (t) => shot(t) }; const P = PO(S, OUT); const V = 'ZZCTPRE VendBlank016 4090'; const T = String(Date.now() % 1e4); const INV = 'ZZ916B-' + T;
try { await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  o.po = await P.newPO(V, 'ZZ916B' + T, 20); save();
  o.rc = await P.receive(V, INV, '10/05/2026', 'b'); save();
  if (o.rc.found) { o.fin = await P.finish(INV, '10/05/2026', 'b'); save(); }
  o.vi = await P.openVI(INV, 'b'); save();
  const d = await call('/api/inventory/deliveries?pagination[rowsPerPage]=30&sortBy=invoice_date&descending=true', null, 'GET'); const col = d.j?.data?.collection || []; const row = col.find((x) => x.invoice_number === INV); o.stored = row ? { invoice_date: row.invoice_date, due_date: row.due_date, vendor: row.vendor_name, id: row.id } : 'not in the first 30';
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
save(); console.log(JSON.stringify({ stored: o.stored, vi: o.vi?.head, po: { vendor: o.po?.vendor, open: o.po?.open, err: o.po?.ERR }, rc: o.rc?.found, fin: o.fin?.toast, ERR: o.ERR })); await b.close(); process.exit(0);
