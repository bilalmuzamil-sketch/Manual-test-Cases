// p143_prod.mjs — 4 Dec 2026, run 66 333871-333873 (Escape after clicking a greyed menu item) on the QA lead's ruling: production has no Credit Terms page, so the same
// menu component is compared where production greys an item. Work orders of every status are opened (paid / invoiced first), their "more_vert" menus read; the first greyed
// item found is clicked, then Escape is pressed (twice, 1 s apart) and whether the menu is still open is recorded; plain Escape on the same menu as the control.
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
const seen = []; const res = [];
const tryOne = async (url) => { await p.goto(APP + url, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6500); const btns = p.locator('main button').filter({ hasText: /^\s*(more_vert|more_horiz)\s*$/ }); const n = Math.min(await btns.count(), 6);
  for (let i = 0; i < n; i++) { await btns.nth(i).click().catch(() => {}); await p.waitForTimeout(1200); const m = p.locator('.q-menu:visible').last(); if (!(await m.count())) continue;
    const items = await m.locator('.q-item').evaluateAll((es) => es.map((e) => [e.innerText.replace(/\s+/g, ' ').trim().slice(0, 40), e.classList.contains('disabled') || e.classList.contains('q-item--disabled') || e.getAttribute('aria-disabled') === 'true' || getComputedStyle(e).opacity < 0.7]));
    seen.push([url.slice(0, 40), i, items.map((x) => x[0] + (x[1] ? ' [greyed]' : '')).join(' / ').slice(0, 200)]); const dis = items.findIndex((x) => x[1]);
    if (dis >= 0) { const r = { url, i, item: items[dis][0] }; await p.keyboard.press('Escape'); await p.waitForTimeout(900); r.controlPlainEscapeClosed = !(await p.locator('.q-menu:visible').count());
      await btns.nth(i).click(); await p.waitForTimeout(1200); const m2 = p.locator('.q-menu:visible').last(); await m2.locator('.q-item').nth(dis).click({ force: true }).catch(() => {}); await p.waitForTimeout(900); r.openAfterClick = await p.locator('.q-menu:visible').count(); r.dialogs = await p.locator('.q-dialog:visible').count(); r.pic1 = await shot('greyed-clicked');
      await p.keyboard.press('Escape'); await p.waitForTimeout(1000); r.openAfterEscape1 = await p.locator('.q-menu:visible').count(); await p.keyboard.press('Escape'); await p.waitForTimeout(1000); r.openAfterEscape2 = await p.locator('.q-menu:visible').count(); r.pic2 = await shot('after-escape'); res.push(r); return true; }
    await p.keyboard.press('Escape'); await p.waitForTimeout(600); } return false; };
try {
  await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  const wl = await call('/api/work-orders?pagination[rowsPerPage]=60', null, 'GET'); const dd = wl.j?.data; const col = Array.isArray(dd) ? dd : (dd?.collection || dd?.items || dd?.data || Object.values(dd || {}).find(Array.isArray) || []); o.woKeys = dd ? Object.keys(dd).slice(0, 8) : null; o.statuses = [...new Set(col.map((x) => x.status || x.status_name))].slice(0, 12);
  const order = [...col].sort((a, b) => (/(paid|invoic)/i.test(String(b.status || b.status_name)) ? 1 : 0) - (/(paid|invoic)/i.test(String(a.status || a.status_name)) ? 1 : 0));
  for (const w of order.slice(0, 8)) { if (await tryOne('/workorders/' + w.id + '/finance')) break; if (await tryOne('/workorders/' + w.id + '/lines')) break; }
  if (!res.length) for (const u of ['/parts/orders', '/parts/part-sales', '/customers', '/schedule']) if (await tryOne(u)) break;
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
o.seen = seen.slice(0, 25); o.res = res;

o.toasts = toasts; save(); console.log(JSON.stringify(o).slice(0, 5000)); await b.close(); process.exit(0);
