// p175_prod_pics103.mjs — 11 Dec 2026: pictures for 334103 (production) — the request log of p174 drawn as a page (key never shown) and ZZCTPRE Cod103 4090 card, both at 2x.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./'+process.env.PDIR+'/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = { utc: new Date().toISOString() }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c';
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: 'bilal.muzamil+serviceadvisornoreports@shopview.com', password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const loginData = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; o.fePerms = (fep?.fe_permissions || []).length;
await ctx.addInitScript(([user, fep]) => { try { localStorage.setItem('user', JSON.stringify({ data: user })); if (fep) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(fep)); if (user?.token) localStorage.setItem('token', user.token); } catch (e) {} }, [loginData, fep]);
await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); const OUTD = OUT; const d = JSON.parse(fs.readFileSync(new URL('./p174/out.json', import.meta.url).pathname, 'utf8'));
const row = (n, req, res) => `<tr><td>${n}</td><td><code>${req}</code></td><td><code>${res}</code></td></tr>`;
const html = `<html><body style="font-family:Arial;padding:30px"><h2>Public API requests to app.shopview.com (organization Truck Hill), 11 Dec 2026 — customer ZZCTPRE Cod103 4090</h2>
<p>Base address https://api.shopview.com/api/v1 · key: Settings → Open API credential "ZZAUTOTEST Credit Terms 334103" (key hidden). Amounts come back in cents: 100000 = $1,000.00.</p>
<table border=1 cellpadding=10 style="border-collapse:collapse;font-size:18px"><tr><th>Step</th><th>Request</th><th>Answer</th></tr>
${row('Before', 'GET /customers/c3570463-…', `credit_term "COD", credit_limit ${d.s0.limit}, telephone ${d.s0.phone}`)}
${row(1, `PATCH /customers/c3570463-… {"telephone": "${d.s1.sent.telephone}"}`, `${d.s1.status} accepted`)}
${row(2, 'GET /customers/c3570463-…', `credit_term "${d.s2.term}", <b>credit_limit ${d.s2.limit}</b>, telephone ${d.s2.phone}`)}
${row(3, 'PATCH /customers/c3570463-… {"credit_term": "COD"}', `${d.s3.status} accepted`)}
${row(4, 'GET /customers/c3570463-…', `credit_term "${d.s4.term}", <b>credit_limit ${d.s4.limit}</b>, telephone ${d.s4.phone}`)}
</table></body></html>`;
await p.setContent(html); await p.waitForTimeout(500); const boxes = {}; for (const k of [2, 4]) { const bb = await p.locator('tr').nth(k + 1).boundingBox(); boxes[k] = bb; } await p.screenshot({ path: OUTD + '01-api-log.png' });
const p2 = await ctx.newPage(); await p2.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p2.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, LOC); await p2.goto(APP + '/customers/c3570463-4a67-4d55-a909-52d119534804', { waitUntil: 'domcontentloaded' }); await p2.waitForTimeout(7000);
const bx = async (t) => { const l = p2.getByText(t, { exact: true }).first(); return (await l.count()) ? await l.boundingBox() : null; }; boxes.term = await bx('Credit term'); boxes.limit = await bx('Credit limit'); boxes.phone = await bx('Phone'); await p2.screenshot({ path: OUTD + '02-card.png' });
o.boxes = boxes; save(); console.log(JSON.stringify(o)); await b.close(); process.exit(0);
