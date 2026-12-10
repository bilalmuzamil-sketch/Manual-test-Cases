// pr15_headshift.mjs — 10 Dec 2026, Bill To 296796 step 5 (Rule 146/143): on PRODUCTION today, do the asset Work Orders tab's column headings move
// when the list is narrowed to fewer rows (Status filter)? Finds an asset with several work orders, reads heading positions before and after. Read-only. prod/pr15/.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./pr15' + (process.env.W ? '-' + process.env.W : '') + '/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c'; const o = { at: new Date().toISOString() };
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: fs.readFileSync('/tmp/shopview/prod-user.txt', 'utf8').trim(), password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const user = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; const names = (fep?.fe_permissions || []).map((x) => x.name || x); o.perms = { n: names.length, woCE: names.includes('workOrdersCreateAndEdit') };
await ctx.addInitScript(([u, f]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fep]); await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); p.setDefaultTimeout(20000); await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
const call = (path) => p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc } }); try { return { status: r.status, j: await r.json() } } catch { return { status: r.status } } }, [API + path, LOC]);
o.version = await p.evaluate(() => document.querySelector('meta[name="app-version"]')?.content || null);
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); let shot = 0; const snap = async (tag) => { shot++; await p.screenshot({ path: `${OUT}${shot}-${tag}.png` }); };
const api = (path, body) => p.evaluate(async ([u, loc, b]) => { const r = await fetch(u, { method: b === null ? 'GET' : 'POST', credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc, ...(b === null ? {} : { 'content-type': 'application/json' }) }, body: b === null ? undefined : JSON.stringify(b) }); const t = await r.text(); let j = null; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: r.status, j }; }, [API + path, LOC, body === undefined ? null : body]);
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); const dlg = () => p.locator('.q-dialog:visible').last();

const wr = await api('/api/work-orders?per_page=100'); o.wr = { status: wr.status, keys: Object.keys(wr.j || {}), dkeys: Object.keys(wr.j?.data || {}).slice(0, 10) }; const wl = wr.j?.data?.work_orders || wr.j?.data?.data || (Array.isArray(wr.j?.data) ? wr.j.data : []); const byV = {};
for (const w of wl) { if (w.vin) (byV[w.vin] ||= []).push(w); }
const best0 = Object.entries(byV).sort((a, b) => b[1].length - a[1].length)[0]; o.listKeys = undefined;
let best = null; if (best0) { const wv = (await api('/api/work-orders/view/' + best0[1][0].id)).j?.data || {}; const flat = JSON.stringify(wv); const vm = flat.match(/"vehicle_id":"([0-9a-f-]{36})"/) || flat.match(/"vehicle":\{"id":"([0-9a-f-]{36})"/); const cm = flat.match(/"company_id":"([0-9a-f-]{36})"/);
  best = [vm && vm[1], best0[1]]; o.best = { n: best0[1].length, statuses: best0[1].map((w) => w.status), cid: cm && cm[1], vehicle: !!(vm && vm[1]), cust: best0[1][0].companyName }; }
if (!best) { save(); console.log(JSON.stringify(o).slice(0, 1500)); process.exit(0); }
await p.setViewportSize({ width: 1440, height: 900 }); await p.goto(`${APP}/customers/vehicle/${best[0]}/work-orders?companyId=${o.best.cid}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
const heads = () => p.locator('main thead th:visible').evaluateAll((es) => es.map((e) => [e.innerText.replace(/\s+/g, ' ').trim(), Math.round(e.getBoundingClientRect().x)]));
const rows = () => p.locator('main tbody tr:visible').count();
const thb = async () => { const b = await p.locator('main thead').first().boundingBox(); return b && [b.x, b.y, b.width, b.height].map(Math.round); }; const stb = async () => { const b = await p.locator('main').getByText(/^\s*Status/).first().boundingBox().catch(() => null); return b && [b.x, b.y, b.width, b.height].map(Math.round); };
o.s1 = { rows: await rows(), heads: await heads(), thead: await thb() }; await snap('all');
await p.locator('main').getByText(/^\s*Status/).first().click(); await p.waitForTimeout(1500); o.statusMenu = norm(await p.locator('.q-menu:visible').innerText().catch(() => ''));
const want = process.env.PICK || 'Paid'; o.pick = want;
await p.locator('.q-menu:visible [role=checkbox], .q-menu:visible .q-item').filter({ hasText: new RegExp('^\\s*' + String(want).replace(/_/g, ' ') + '\\s*$', 'i') }).first().click().catch((e) => { o.pickErr = String(e).slice(0, 200); });
await p.keyboard.press('Escape'); await p.waitForTimeout(5000);
o.s2 = { rows: await rows(), heads: await heads(), thead: await thb(), status: await stb() }; await snap('narrowed');
o.moved = (o.s1.heads || []).map(([t, x]) => { const h = (o.s2.heads || []).find((y) => y[0] === t); return h ? [t, x, h[1], h[1] - x] : [t, x, null]; }).filter((r) => r[3]);
save(); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await b.close(); process.exit(0);
