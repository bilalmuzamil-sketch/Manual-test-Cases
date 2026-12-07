// p157_prod_shapes.mjs — 7 Dec 2026 (QA lead's lesson L0745): create on PRODUCTION, while it still runs the pre-release code, the old-data shapes the 10 'from before
// the release' Credit Terms tests need, so they can run on production the day the release lands there (Staging's released code refuses every route: s17).
// Contacts import + Vendors import (old code stores text as sent), then each record read back through the app's own calls. Names 'ZZCTPRE …' + T.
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
import { IMP, CONTACT_COLS, csvOf } from './implib.mjs';
const T = String(Date.now() % 10000).padStart(4, '0');
try {
  await p.goto(APP + '/customers', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  const s = { page: p, HOST: 'app.shopview.com', shot }; const im = IMP(s, OUT);
  const C = [['847', 'ZZCTPRE Blank847', '', ''], ['856', 'ZZCTPRE Blank856', '', ''], ['016', 'ZZCTPRE Blank016', '', ''], ['943', 'ZZCTPRE Blank943', '', '500'], ['942', 'ZZCTPRE Hold942', 'Credit Hold', '1000'], ['940', 'ZZCTPRE Cod940', 'COD', '1000'], ['103', 'ZZCTPRE Cod103', 'COD', '1000']];
  const rows = C.map(([k, n, t, l]) => ({ company_name: `${n} ${T}`, address_1: '1 Test Street', city: 'Calgary', state_or_province: 'AB', postal_code: 'T2P 1A1', credit_terms: t, credit_limit: l, first_name: 'ZZ', last_name: 'Pre' }));
  const r1 = await im.run('contacts', csvOf(CONTACT_COLS, rows), 'pre-contacts'); o.contacts = { preview: r1.preview?.slice(0, 3), toasts: r1.toasts, after: r1.after?.slice(0, 200) };
  const VCOLS = fs.readFileSync(new URL('./p70/vendors-template.csv', import.meta.url).pathname, 'utf8').split('\n')[0].trim().split(',');
  const V = [['017', 'ZZCTPRE VendNET45', 'NET 45'], ['017b', 'ZZCTPRE VendNet45Inactive', 'Net 45'], ['016v', 'ZZCTPRE VendBlank016', '']];
  const vrows = V.map(([k, n, t]) => ({ name: `${n} ${T}`, address_1: '1 Test Road', city: 'Edmonton', state_or_province: 'Alberta', postal_code: 'T5J 0N3', telephone: '7805550101', credit_terms: t }));
  const r2 = await im.run('vendors', csvOf(VCOLS, vrows), 'pre-vendors'); o.vendors = { preview: r2.preview?.slice(0, 3), toasts: r2.toasts, after: r2.after?.slice(0, 200) };
  o.made = {};
  for (const [k, n] of C) { const nm = `${n} ${T}`; const sr = await call('/api/search?q=' + encodeURIComponent(nm), null, 'GET'); const it = (sr.j?.data?.groups || []).flatMap((g) => g.items || []).find((i) => i.type === 'customers' && i.primary === nm); if (!it) { o.made[k] = { name: nm, found: false }; continue; } const v = await call('/api/customers/view/' + it.id, null, 'GET'); const c = v.j?.data?.company || {}; o.made[k] = { name: nm, id: it.id, term: c.credit_term, limit: c.credit_limit }; }
  for (const [k, n] of V) { const nm = `${n} ${T}`; const sr = await call('/api/search?q=' + encodeURIComponent(nm), null, 'GET'); const it = (sr.j?.data?.groups || []).flatMap((g) => g.items || []).find((i) => i.type === 'vendors' && i.primary === nm); o.made[k] = { name: nm, id: it?.id, fields: it?.fields }; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
save(); console.log(JSON.stringify(o).slice(0, 4000)); await b.close(); process.exit(0);
