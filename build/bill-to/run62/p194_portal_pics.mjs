// p194_portal_pics.mjs — 12 Dec 2026, test 536339: annotated pictures in the customer portal as "BT-S16-2 Fleet Contact" — (1) the Invoices list row of
// S12289-20324, (2) its invoice page: "Deposits applied" with date · method · deposit number · amount, and the "Payments (Deposit)" line; the reference
// "CHK-1609" and memo "ZZ deposit memo 1609" appear nowhere (body text searched). Writes ev/536339/marks.json for annotate.py (boxes ×2, dpr 2).
import { portal, BASE } from './portallib.mjs'; import fs from 'fs';
const dir = 'ev/536339/'; fs.mkdirSync(dir, { recursive: true }); const marks = []; let n = 0; const num = 'S12289-20324'; const o = {};
const P = await portal('BT-S16-2 Fleet Contact'); const p = P.page; p.setDefaultTimeout(15000);
const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 4000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const snap = async (tag, m, title, full = false) => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(500); const mk = []; for (const x of m) { const b = await box(x.loc); mk.push(b ? { b, kind: x.kind || 'good', text: x.text } : { b: null, kind: x.kind || 'good', text: x.text, missing: true }); } await p.screenshot({ path: f, fullPage: full }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); };
await p.goto(BASE + '/invoices', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); const row = p.locator('tr').filter({ hasText: num }).first();
await snap('portal-list', [{ loc: row, text: `${num}: billed to BT-S16-3 Payer, shown to the work's customer` }], 'Step 1: the portal opens for BT-S16-2 Fleet Contact');
await row.click(); await p.waitForTimeout(7000); const body = (await p.locator('body').innerText()).replace(/\s+/g, ' ');
o.ref = body.includes('CHK-1609'); o.memo = body.includes('ZZ deposit memo 1609'); o.depLine = (body.match(/Deposits applied \(1\)[^P]*/) || [])[0];
const dep = p.getByText(/Deposits applied/).first(); const depRow = p.getByText(/CHECK · DEP-/).first(); const payLine = p.getByText(/Payments \(Deposit\)/).first();
await dep.scrollIntoViewIfNeeded().catch(() => {}); await dep.click().catch(() => {}); await p.waitForTimeout(2500); /* the deposit rows fold out under "Deposits applied (1)" */
const body2 = (await p.locator('body').innerText()).replace(/\s+/g, ' '); o.refOpen = body2.includes('CHK-1609'); o.memoOpen = body2.includes('ZZ deposit memo 1609'); o.rowVisible = await depRow.isVisible().catch(() => false); await depRow.hover().catch(() => {}); await p.waitForTimeout(1500); const body3 = (await p.locator('body').innerText()).replace(/\s+/g, ' '); o.refHover = body3.includes('CHK-1609'); o.memoHover = body3.includes('ZZ deposit memo 1609');
await snap('deposit', [{ loc: dep, text: 'Deposits applied (1): −$20.00' }, { loc: depRow, text: 'Date, method (CHECK) and deposit number only; no reference "CHK-1609", no memo' }], 'Step 2: the deposit on the invoice page');
await payLine.scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(600); if (await payLine.isVisible().catch(() => false)) await snap('deposit-line', [{ loc: payLine, text: 'Payments (Deposit): Dec 12, 2026 - CHECK $20.00; no reference, no memo' }], 'Step 2: the deposit line in the invoice summary');
o.marks = marks.map((m) => [m.n, m.marks.map((k) => !!k.b)]); console.log(JSON.stringify(o)); await P.close(); process.exit(0);
