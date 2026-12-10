// p168_prod_release_check.mjs — header added 10 Dec 2026 so recall.py finds it — PRODUCTION: is the Credit Terms release live yet? reads /api/organizations/finance/credit-terms and the work orders screen.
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
// p168_prod_release_check.mjs — is the Credit Terms release on production yet? Read-only: the credit-terms list endpoint (404 on old code, p162) and Settings > Credit Terms.
try { await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
  const t = await call('/api/organizations/finance/credit-terms', null, 'GET'); o.terms = [t.status, JSON.stringify(t.j).slice(0, 160)];
  o.bundle = await p.evaluate(() => [...document.scripts].map((s) => s.src).filter((x) => /index/.test(x)).join(' '));
} catch (e) { o.ERR = String(e).slice(0, 300); }
save(); console.log(JSON.stringify(o)); await b.close(); process.exit(0);
