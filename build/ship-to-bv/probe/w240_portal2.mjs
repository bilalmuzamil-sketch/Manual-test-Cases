// 24 Dec: is the customer portal back for sv13430 ("portal-2")? Saved contact sign-in on the address of 23 Dec. Read only.
import { createRequire } from 'module'; const { chromium } = createRequire('/home/user/Manual-test-Cases/')('playwright'); import fs from 'fs';
const O = process.env.OUT + '/w240'; fs.mkdirSync(O, { recursive: true }); const T = s => (s || '').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
const base = process.env.BASE || new URL(fs.readFileSync('/tmp/portal/invite-sv13430.txt', 'utf8').trim()).origin;
const b = await chromium.launch(); const ctx = await b.newContext({ storageState: '/tmp/portal/state-sv13430.json', viewport: { width: 1500, height: 950 } }); const page = await ctx.newPage(); page.setDefaultTimeout(12000);
const hosts = new Set(); page.on('request', r => { const h = new URL(r.url()).host; if (/shopview/.test(h)) hosts.add(h); }); const bad = []; page.on('response', r => { if (r.status() >= 400 && /shopview/.test(r.url())) bad.push(r.status() + ' ' + r.url().split('?')[0].slice(0, 90)); });
for (const p of ['/', '/invoices', '/approvals']) { const r = await page.goto(base + p).catch(e => ({ status: () => e.message.slice(0, 80) })); await page.waitForTimeout(5000); console.log(p, r.status(), page.url().split('?')[0], '|', T(await page.locator('body').innerText().catch(() => '')).slice(0, 500)); await page.screenshot({ path: `${O}/p${p.replace(/\W/g, '_')}.png` }); }
console.log('HOSTS', [...hosts]); console.log('REFUSED', [...new Set(bad)].slice(0, 8)); await b.close();
