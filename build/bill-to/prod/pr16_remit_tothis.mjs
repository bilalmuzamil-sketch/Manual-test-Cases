// pr16_remit_tothis.mjs — 16 Dec 2026, Bill To case 10000926 (Rules 121/143/146): PRODUCTION TODAY — does a modern invoice made with the
// Create Invoice BUTTON at a location whose Remit To is "To this address" (Truck Hill 1: remit_to = its own id) print "REMIT PAYMENT TO"? Staging (Bill To
// release, v26.50.2-f74af8d) printed NO remit block on 4 of 4 such invoices at Staging Lethbridge (zz-verify-remit.spec.ts). Takes a Complete work order at
// Truck Hill 1 (or reverses an UNPAID invoiced one there), presses Create Invoice on screen, reads the Finance tab and the PDF. Dummy data (Rule 107).
// Sign-in: the production test account (/tmp/shopview/prod-user.txt + prod-pass.txt, never committed). Output prod/pr16/ (pictures not committed).
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./pr16/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c'; const o = { at: new Date().toISOString() };
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: fs.readFileSync('/tmp/shopview/prod-user.txt', 'utf8').trim(), password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const user = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; const names = (fep?.fe_permissions || []).map((x) => x.name || x); o.perms = { n: names.length, woCE: names.includes('workOrdersCreateAndEdit') };
await ctx.addInitScript(([u, f]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fep]); await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); p.setDefaultTimeout(20000); await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
const call = (path) => p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc } }); try { return { status: r.status, j: await r.json() } } catch { return { status: r.status } } }, [API + path, LOC]);
o.version = await p.evaluate(() => document.querySelector('meta[name="app-version"]')?.content || null);
await ctx.addInitScript((loc) => { try { if (!localStorage.getItem('location')) localStorage.setItem('location', JSON.stringify(loc)); } catch {} }, LOC);
o.design = (await call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
const wp = await call('/api/workplaces'); const me = (wp.j?.data?.collection || []).find((w) => w.id === LOC); o.loc = { name: me?.name, remit_to_is_self: me?.remit_to === LOC, remit_to_type: me?.remit_to_type };
const r = await call('/api/work-orders?per_page=100'); const L = (r.j?.data?.work_orders || r.j?.data?.collection || []).map((x) => ({ id: x.id || x.workOrderId, num: x.displayNumber || x.display_number, st: String(x.displayStatus || x.status || '').toLowerCase(), wp: x.workplace_id || x.workplaceId || x.location_id, bal: x.invoice_balance ?? x.balance }));
o.counts = L.reduce((a, x) => { a[x.st] = (a[x.st] || 0) + 1; return a; }, {});
let w = L.find((x) => x.st === 'complete' && (!x.wp || x.wp === LOC)); o.route = 'complete work order';
const openFin = async (id) => { await p.goto(APP + '/workorders/' + id, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); await p.getByRole('tab', { name: /^\s*Finance/ }).first().click(); await p.waitForTimeout(5000); };
if (!w) { o.route = 'reverse an unpaid invoice first'; const inv = L.filter((x) => x.st === 'invoiced' && (!x.wp || x.wp === LOC));
  for (const c of inv) { const v = (await call('/api/work-orders/view/' + c.id)).j?.data; const wo = v?.work_order || v; if (Number(wo?.invoice_balance ?? 1) > 0 && Number(wo?.paid_amount ?? 0) === 0) { w = c; break; } }
  if (w) { await openFin(w.id); const kb = p.locator('main i').filter({ hasText: /^more_vert$/ }); let found = false;
    for (let i = 0; i < await kb.count() && !found; i++) { await kb.nth(i).click(); await p.waitForTimeout(1200); const it = p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }); if (await it.count()) { await it.click(); found = true; } else await p.keyboard.press('Escape'); }
    o.reverseFound = found; if (found) { await p.waitForTimeout(1500); await p.locator('.q-dialog:visible button', { hasText: /^\s*Reverse\s*$/ }).last().click(); await p.waitForTimeout(6000); } } }
o.wo = w; if (!w) { fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await b.close(); process.exit(0); }
await openFin(w.id); await p.screenshot({ path: OUT + '1-finance-before.png' });
const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first(); o.createButton = await ci.count(); if (o.createButton) { await ci.click(); await p.waitForTimeout(7000); if (await p.locator('.q-dialog:visible').count()) { await p.screenshot({ path: OUT + '2-after-create.png' }); await p.keyboard.press('Escape'); await p.waitForTimeout(1500); } }
await openFin(w.id); await p.waitForTimeout(2000); const prev = (await p.locator('main').innerText()).replace(/\s+/g, ' '); await p.screenshot({ path: OUT + '3-finance-invoiced.png' });
o.previewHasRemit = /REMIT PAYMENT TO/i.test(prev); o.previewAddresses = (prev.match(/ADDRESSES.{0,300}/i) || [''])[0];
const v2 = (await call('/api/work-orders/view/' + w.id)).j?.data; const wo2 = v2?.work_order || v2; o.after = { status: wo2?.status || wo2?.displayStatus, invoice_id: wo2?.invoice_id, number: wo2?.display_number };
if (wo2?.invoice_id) { const t = await p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { 'x-location-id': loc } }); return { st: r.status, len: (await r.arrayBuffer()).byteLength }; }, [API + `/api/invoices/preview?invoice_id=${wo2.invoice_id}&type=pdf&isEstimate=0&includeDeclined=0`, LOC]); o.pdf = t; }
o.end = new Date().toISOString(); o.clock = { browser: 'America/Edmonton', utc: o.end };
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await b.close(); process.exit(0);
