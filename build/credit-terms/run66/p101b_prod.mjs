// p101b_prod.mjs — 4 Dec (follow-up on the same work order: Mark Reviewed → Create Invoice → X) 2026, QA lead: "Yes expected IF prod behaves the same way - Always verify on prod when a confusion or such question arises."
// Question (run 66, 333965 / 333921): on the QA site, closing the payment window (X) after Create Invoice takes a Net 30 / shop-term invoice back off,
// while the tests expect it to stay. Production (app.shopview.com, dummy data, second admin test account — never the QA lead's own) is checked the same day:
// a Net 30 customer, a complete + reviewed work order at Truck Hill 1, Finance > Create Invoice, close the payment window with X, then read the work order.
// Session: PHPSESSID from /tmp/shopview/prod-cookies.txt (password sign-in, ENVIRONMENT-CREDENTIALS §1). Rule 143: zones recorded; production build read on screen.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./p101b/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const o = { utc: new Date().toISOString() }; const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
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
const woId = 'd2b8b3b9-2e3e-4041-8c35-396e6e5e42af'; const net = []; p.on('response', async (r) => { if (/api\.shopview\.com\/api\//.test(r.url()) && r.request().method() !== 'GET') { let t = ''; try { t = (await r.text()).slice(0, 300); } catch {} net.push([r.request().method(), r.url().replace(API, ''), r.status(), t]); } });
const fin = async () => { await p.goto(`${APP}/workorders/${woId}/finance`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); for (let i = 0; i < 2; i++) await p.keyboard.press('Escape').catch(() => {}); };
const btns = async () => (await p.locator('main button').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 12);
try {
  await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.evaluate((l) => { localStorage.setItem('location', JSON.stringify(l)); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }, LOC); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
  await fin(); o.b0 = await btns(); o.pic0 = await shot('finance');
  await p.locator('button', { hasText: 'Mark Reviewed' }).first().click(); await p.waitForTimeout(3500); o.dlg1 = (await p.locator('.q-dialog:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').slice(0, 500)); o.pic1 = await shot('after-mark-click');
  const dbtn = p.locator('.q-dialog:visible button'); o.dlgBtns = (await dbtn.allInnerTexts()).map((x) => x.trim());
  const ok = p.locator('.q-dialog:visible button').filter({ hasText: /^\s*(Mark Reviewed|Confirm|Yes|OK|Continue|Save|Submit)\s*$/i }).last(); if (await ok.count()) { await ok.click(); await p.waitForTimeout(5000); o.clickedOk = true; }
  o.toasts1 = [...toasts]; o.pic2 = await shot('after-confirm'); o.b1 = await btns();
  await fin(); o.b2 = await btns(); o.pic3 = await shot('finance-2');
  const ci = p.locator('button', { hasText: 'Create Invoice' }); o.create = await ci.count(); save();
  if (o.create) { await ci.first().click(); await p.waitForTimeout(6000); const d = p.locator('.q-dialog:visible').last(); o.dialog = (await d.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 500); o.pic4 = await shot('payment-window');
    const x = d.locator('button').filter({ hasText: /^\s*close\s*$/ }).first(); o.xBtn = await x.count(); if (o.xBtn) await x.click(); else await d.getByText('close', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(5000);
    o.afterX = { dialogs: (await p.locator('.q-dialog:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').slice(0, 200)), toasts: [...toasts], buttons: await btns() }; o.pic5 = await shot('after-x');
    await fin(); o.after = { buttons: await btns(), title: ((await p.locator('main').innerText()).match(/(Invoice|Estimate):?\s*\S+/) || [])[0] }; o.pic6 = await shot('finance-after');
    const v2 = await call('/api/work-orders/view/' + woId, null, 'GET'); const dd = v2.j?.data || {}; o.after.api = { status: dd.status || dd.work_order?.status, invoice_id: dd.invoice_id || dd.work_order?.invoice_id || null, invoice_number: dd.invoice_number || dd.work_order?.invoice_number || null }; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await shot('error'); }
o.net = net.slice(0, 30); save(); console.log(JSON.stringify(o).slice(0, 4000)); await b.close(); process.exit(0);
