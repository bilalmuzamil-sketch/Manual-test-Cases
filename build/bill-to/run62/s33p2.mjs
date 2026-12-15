// s33p2.mjs — 14 Dec 2026, Bill To 587674 (case 10006519, PRD v33 S16-R2a: on the portal invoice no one sees a deposit's reference number or memo; portal
// admins see both on the deposit's own page), on today's customer portal (sv12289's). Work order V2 (seedV33.json): "BT-S16-3 Fleet" billed to "BT-S16-3 Payer",
// $20.00 CHECK deposit, reference "CHK-1611", memo "ZZ deposit memo 1611", invoiced (S12289-20331). Step 1 as "BT-S16-3 Payer Contact", step 2 as
// "BT-S16-3 Fleet Contact" (portallib.mjs), step 3 as the shop's admin in the portal (sv12289 Profile menu → Customer Portal → Deposits → the deposit).
// The portal has no admin role for customer contacts (/admin/contacts lists Name, Customer, Email, Status, Last Login only), so "portal admin" = the
// shop's admin side of the portal. Evidence ev/587674/ (marks for annotate.py, boxes ×2, dpr 2). Address lines are blurred before any picture.
import { portal, BASE } from './portallib.mjs'; import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedV33.json')); const num = S.V2.number; const INV = S.V2.inv.invoice_id; const dir = new URL(process.env.EVDIR || './ev/587674/', import.meta.url).pathname;
fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); const marks = []; let n = 0; const o = {};
const BLUR = '*{} :is(td,span,div,p,a):where(:not(:has(*))) {}'; const blur = async (p) => { await p.evaluate(() => { for (const e of document.querySelectorAll('body *')) { if (!e.children.length && /@/.test(e.textContent || '')) e.style.filter = 'blur(6px)'; } }).catch(() => {}); };
const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 4000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const mk = (p) => async (tag, m, title, full = false) => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await blur(p); await p.waitForTimeout(500); const r = []; for (const x of m) { const b = x.box || await box(x.loc); r.push(b ? { b, kind: x.kind || 'good', text: x.text } : { b: null, kind: x.kind || 'good', text: x.text, missing: true }); } await p.screenshot({ path: f, fullPage: full }); marks.push({ n, file: f, tag, title, marks: r }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); };
const txt = async (p) => (await p.locator('body').innerText()).replace(/\s+/g, ' ');
const unfold = async (p) => { const d = p.getByText(/Deposits applied/).first(); if (await d.count()) { await d.scrollIntoViewIfNeeded().catch(() => {}); await d.click().catch(() => {}); await p.waitForTimeout(2500); } return d; };
// Step 1 — the payer's contact
{ const P = await portal('BT-S16-3 Payer Contact'); const p = P.page; const snap = mk(p); p.setDefaultTimeout(15000);
  await p.goto(BASE + '/invoices', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const t = await txt(p); o.s1list = t.includes(num);
  await snap('payer-list', [{ loc: p.locator('main, body').first(), kind: o.s1list ? 'good' : 'bad', text: o.s1list ? `${num} listed` : `${num} (billed to BT-S16-3 Payer) is not in the payer contact's Invoices list` }], 'Step 1: the portal Invoices list as BT-S16-3 Payer Contact');
  await p.goto(BASE + '/invoices/' + INV, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); const t2 = await txt(p); o.s1direct = t2.slice(0, 300); o.s1ref = t2.includes('CHK-1611'); o.s1memo = t2.includes('ZZ deposit memo 1611');
  if (t2.includes(num)) { await unfold(p); const t3 = await txt(p); o.s1refOpen = t3.includes('CHK-1611'); o.s1memoOpen = t3.includes('ZZ deposit memo 1611'); }
  const hid1 = t2.includes(num) && !o.s1refOpen && !o.s1memoOpen; await snap('payer-direct', [{ loc: p.locator('main, body').first(), kind: t2.includes(num) ? 'good' : 'bad', text: t2.includes(num) ? `Invoice ${num} opens for the payer's contact` : `Opening invoice ${num} by its link: not shown to the payer's contact` }, { loc: p.getByText(/Deposits applied/).first(), kind: hid1 ? 'good' : 'bad', text: hid1 ? 'Deposit $20.00 shown - no "CHK-1611", no memo' : 'Reference or memo shown' }], "Step 1: the invoice's own link opened as BT-S16-3 Payer Contact"); await P.close(); }
// Step 2 — the work customer's contact
{ const P = await portal('BT-S16-3 Fleet Contact'); const p = P.page; const snap = mk(p); p.setDefaultTimeout(15000);
  await p.goto(BASE + '/invoices', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const row = p.locator('tr').filter({ hasText: num }).first(); o.s2list = await row.count();
  await snap('fleet-list', [{ loc: row, text: `${num}: billed to BT-S16-3 Payer, listed for the work customer's contact` }], 'Step 2: the portal Invoices list as BT-S16-3 Fleet Contact');
  await row.click(); await p.waitForTimeout(7000); const d = await unfold(p); const t = await txt(p); o.s2ref = t.includes('CHK-1611'); o.s2memo = t.includes('ZZ deposit memo 1611'); o.s2pay = /Pay Now|Pay \$/.test(t); o.s2billed = /Billed to/i.test(t); o.s2dep = (t.match(/Deposits applied \(1\)[^P]{0,120}/) || [])[0];
  const payBtn = p.getByRole('button', { name: /Pay/ }).first(); const depRow = p.getByText(/CHECK · DEP-/).first();
  await snap('fleet-invoice', [{ loc: d, text: 'Deposits applied (1): −$20.00' }, { loc: depRow, text: 'Date, method and deposit number only: no "CHK-1611", no memo' }, { loc: o.s2pay ? payBtn : p.getByText(/Billed to/i).first(), kind: o.s2pay ? 'bad' : 'good', text: o.s2pay ? 'Pay button shown: the invoice is not read-only for the work customer' : 'Read-only: "Billed to BT-S16-3 Payer", no Pay button' }], `Step 2: invoice ${num} as BT-S16-3 Fleet Contact`, true);
  await P.close(); }
// Step 3 — the shop's admin side of the portal, the deposit's own page
{ process.env.QAFILE = '/tmp/qa-cookies/sv12289-full.json'; process.env.CK = 'sv_sso_session,PHPSESSID,cf_clearance'; const s = await qaStart('/tmp/claude-0/s33p2/'); const sp = s.page;
  await s.go('/workorders?tab=estimate'); await sp.waitForTimeout(7000); await sp.locator('header .q-avatar, header [class*="avatar" i]').last().click(); await sp.waitForTimeout(2000);
  const [np] = await Promise.all([sp.context().waitForEvent('page', { timeout: 20000 }).catch(() => null), sp.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click()]); const p = np || sp; await p.waitForTimeout(8000);
  await p.setViewportSize({ width: 1440, height: 900 }); const snap = mk(p);
  await p.goto(new URL('/deposits', p.url()).href, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); { const q = p.locator('main input:visible').first(); await q.click().catch(() => {}); await q.pressSequentially(num, { delay: 40 }).catch(() => {}); await p.waitForTimeout(5000); } const row = p.locator('tr').filter({ hasText: num }).first(); o.s3row = (await row.innerText().catch(() => '')).replace(/\s+/g, ' ');
  await snap('admin-deposits', [{ loc: row, text: `The deposit of ${num} in the portal's Deposits list (shop admin)` }], "Step 3: the portal's Deposits list as the shop's admin");
  await row.click(); await p.waitForTimeout(6000); o.s3url = p.url(); let t = await txt(p); if (!t.includes('CHK-1611')) { const v = row.getByRole('button').first(); await v.click().catch(() => {}); await p.waitForTimeout(4000); t = await txt(p); o.s3url2 = p.url(); }
  o.s3ref = t.includes('CHK-1611'); o.s3memo = t.includes('ZZ deposit memo 1611'); o.s3text = t.slice(0, 600);
  await snap('admin-deposit', [{ loc: p.getByText('CHK-1611').first(), text: 'Reference number CHK-1611' }, { loc: p.getByText('ZZ deposit memo 1611').first(), text: 'Memo ZZ deposit memo 1611' }], "Step 3: the deposit's own page as the shop's admin", true); }
fs.writeFileSync(dir + 'facts.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); process.exit(0);
