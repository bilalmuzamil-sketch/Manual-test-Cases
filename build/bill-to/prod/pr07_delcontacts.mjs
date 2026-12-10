// pr07_delcontacts.mjs — 10 Dec 2026, Bill To 296779 (Rule 146/143): on PRODUCTION today, is Edit Customer's "Delete" greyed out for a customer that has
// contacts, with the tooltip "Deletion is not possible because this company has related contacts."? Read-only: open, hover, Escape; nothing saved.
// on its toolbar, as an Approved / In Progress one does? Read-only: open, read the toolbar buttons and the Finance ⋮ menu items, picture; nothing saved.
// Sign-in: the second admin test account of the Credit Terms passes (/tmp/shopview/prod-pass.txt — never committed), Truck Hill location.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const OUT = new URL('./pr07/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const APP = 'https://app.shopview.com', API = 'https://api.shopview.com', LOC = '555206ea-2a33-4ca1-a29a-5431b0f7648c'; const o = { at: new Date().toISOString() };
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'America/Edmonton', ignoreHTTPSErrors: true });
const lr = await ctx.request.post(API + '/api/login', { data: { username: fs.readFileSync('/tmp/shopview/prod-user.txt', 'utf8').trim(), password: fs.readFileSync('/tmp/shopview/prod-pass.txt', 'utf8').trim() }, headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: APP, Referer: APP + '/login' } }); o.login = lr.status(); const user = lr.status() === 200 ? (await lr.json())?.data : null;
const fe = await ctx.request.get(API + '/api/auth/me/fe-permissions', { headers: { Accept: 'application/json' } }); const fep = fe.status() === 200 ? (await fe.json())?.data : null; const names = (fep?.fe_permissions || []).map((x) => x.name || x); o.perms = { n: names.length, woCE: names.includes('workOrdersCreateAndEdit') };
await ctx.addInitScript(([u, f]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); if (u?.token) localStorage.setItem('token', u.token); } catch {} }, [user, fep]); await ctx.route(/\/api\/(auth\/)?(logout|iam\/logout)/i, (r) => r.abort());
const p = await ctx.newPage(); p.setDefaultTimeout(20000); await p.goto(APP + '/workorders', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
const call = (path) => p.evaluate(async ([u, loc]) => { const r = await fetch(u, { credentials: 'include', headers: { accept: 'application/json', 'x-location-id': loc } }); try { return { status: r.status, j: await r.json() } } catch { return { status: r.status } } }, [API + path, LOC]);
o.version = await p.evaluate(() => document.querySelector('meta[name="app-version"]')?.content || null);


const inv = await call('/api/invoices/list?per_page=10'); const x = (inv.j?.data?.collection || []).find((r) => r.customer_company_id || r.company_id); const cid = x && (x.customer_company_id || x.company_id); o.cid = !!cid; o.company = x?.customer_company_name;
await p.goto(`${APP}/customers/${cid}/work-orders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o.card = (await p.locator('main .q-card').first().innerText()).replace(/\s+/g, ' ').slice(0, 260);
await p.locator('main .q-card').first().locator('i, button').filter({ hasText: /edit_note|edit/ }).first().click(); await p.waitForTimeout(3000);
const del = p.locator('.q-dialog:visible').locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first(); o.disabled = await del.isDisabled(); const bb = await del.boundingBox(); await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(2500);
o.tip = (await p.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' | '); await p.screenshot({ path: OUT + '1-edit-customer-delete.png' }); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2000)); await b.close(); process.exit(0);
