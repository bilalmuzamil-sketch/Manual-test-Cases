// zz-stg-invmail.spec.ts — 17 Dec 2026, Staging: run 62 items 296803 (C10000834, "The invoice created email goes to the payer's portal contact, not the
// customer's") and 587673 (C10006518, "A Bill To with no portal contacts gets no invoice created email"). Source of every expected result: Bill To PRD v35
// (Confluence 1003585538) S16-R3. The mailbox half is read with the Gmail connector afterwards (pictures name the contact, never the address — mailpic.mjs).
// Three phases, each run alone (records in /tmp/claude-0/invmail-1217.json, so a re-run never seeds twice):
//   @invmailseed  — customers + contacts with "Customer Portal Access" (plus-addresses of /tmp/claude-0/mailbase, tags m3f / m3p / m10f — never committed),
//                   one work order per test, billed to the payer and Complete. The portal then emails each contact an invitation.
//   @invmailreg   — BT_INVITES = JSON {"m3f": "<accept link>", ...} read from the invitation emails; each contact accepts and registers (password in /tmp only).
//   @invmailinv   — Finance tab → "Create Invoice" ON SCREEN for both work orders, pictures + the time of each click (for the mailbox check).
// Traps: never close the window Create Invoice opens (it cancels the invoice, L0856); a contact only becomes a portal user after Register (precondition).
import { test, expect } from '../fixtures/test.js';
import { customer, contact, workOrder, billTo, makeComplete, view, STAMP } from '../fixtures/api.js';
import { norm, woBillTo } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import fs from 'node:fs';

const FN = process.env.BT_INVFILE || '/tmp/claude-0/invmail-1217.json';   // 19 Dec final pass: BT_INVFILE + BT_INVTAG give a fresh set (a portal email registers once)
const S: any = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {};
const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const EVD = (process.env.BT_EVINV || '/tmp/claude-0/ev-invmail') + '/';
const mail = (tag: string) => { const [u, d] = fs.readFileSync('/tmp/claude-0/mailbase', 'utf8').trim().split('@'); return `${u}+${process.env.BT_INVTAG || 'btstg1217'}${tag}@${d}`; };

test('seed the two invoice-email tests @invmailseed', async ({ s }) => {
  test.setTimeout(10 * 60_000);
  const sfx = S.sfx || (S.sfx = String(STAMP || Date.now()).slice(-4)); save();
  const cust = async (k: string, name: string) => { if (!S[k]) { S[k] = { name: `${name} ${sfx}`, id: await customer(s, `${name} ${sfx}`) }; save(); } return S[k]; };
  const F3 = await cust('F3', 'BT-S16-3 Fleet'), P3 = await cust('P3', 'BT-S16-3 Payer'), F10 = await cust('F10', 'BT-S16-10 Fleet'), P10 = await cust('P10', 'BT-S16-10 Payer');
  for (const [k, c, last] of [['m3f', F3, 'BT-S16-3 Fleet'], ['m3p', P3, 'BT-S16-3 Payer'], ['m10f', F10, 'BT-S16-10 Fleet']] as const) {
    if (!S['c_' + k]) { S['c_' + k] = { name: `${last} Contact`, id: await contact(s, c.id, last, 'Contact', { email: mail(k), has_portal_access: true }), at: new Date().toISOString() }; save(); } }
  for (const [k, f, p, unit] of [['W3', F3, P3, 'BT-S16-3 Unit'], ['W10', F10, P10, 'BT-S16-10 Unit']] as const) {
    if (!S[k]) { const w = await workOrder(s, f.id, `${unit} ${sfx}`); S[k] = { id: w.id, number: w.number }; save(); }
    if (!S[k].bt) { await billTo(s, S[k].id, p.id); S[k].bt = 1; save(); }
    if (!S[k].cp) { await makeComplete(s, S[k].id); S[k].cp = 1; save(); }
    const v = await view(s, S[k].id); Object.assign(S[k], { status: v.status, bill_to: v.bill_to_company_name, number: v.display_number || S[k].number }); save(); }
  console.log('invmail seeded', JSON.stringify({ W3: [S.W3.number, S.W3.status, S.W3.bill_to], W10: [S.W10.number, S.W10.status, S.W10.bill_to] }));
  expect(S.W3.status, 'work order for 296803 is Complete').toMatch(/Complete/i); expect(S.W10.status, 'work order for 587673 is Complete').toMatch(/Complete/i);
  expect(S.W3.bill_to).toBe(P3.name); expect(S.W10.bill_to).toBe(P10.name);
});

test('register the three portal contacts from their invitations @invmailreg', async () => {
  test.setTimeout(10 * 60_000); const { chromium } = await import('playwright'); const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  const links = JSON.parse(process.env.BT_INVITES || '{}'); const pw = fs.readFileSync('/tmp/claude-0/portal-contact-pw', 'utf8').trim();
  for (const k of Object.keys(links)) { if (S['c_' + k]?.registered) continue;
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
    await p.goto(links[k]); await p.waitForTimeout(6000);
    const acc = p.getByRole('button', { name: /Accept Invitation/i }).or(p.getByRole('link', { name: /Accept Invitation/i })).first(); if (await acc.count()) { await acc.click(); await p.waitForTimeout(5000); }
    const pwd = p.locator('input[type=password]'); expect(await pwd.count(), `${k}: the Register form`).toBeGreaterThanOrEqual(2);
    await pwd.nth(0).fill(pw); await pwd.nth(1).fill(pw); await p.getByRole('button', { name: /Register/i }).first().click(); await p.waitForTimeout(9000);
    const body = norm(await p.locator('body').innerText().catch(() => '')); S['c_' + k].registered = /Invoices/.test(body) ? new Date().toISOString() : null; S['c_' + k].after = body.slice(0, 200); save();
    fs.mkdirSync(EVD + 'reg', { recursive: true }); await p.screenshot({ path: `${EVD}reg/${k}.png` }); await ctx.close();
    expect(S['c_' + k].registered, `${k}: the portal opened on Invoices after Register`).toBeTruthy(); }
  await browser.close();
});

test('create both invoices on screen @invmailinv', async ({ page }) => {
  test.setTimeout(10 * 60_000);
  for (const [k, item, payer] of [['W3', '296803', S.P3?.name], ['W10', '587673', S.P10?.name]] as const) { const w = S[k]; if (w.invAt) { console.log(k, 'already invoiced at', w.invAt); continue; }
    const dir = EVD + item + '/'; fs.mkdirSync(dir, { recursive: true }); const marks: any[] = []; let n = 0;
    const shot = async (tag: string, title: string, m: { loc: any; kind?: string; text: string }[]) => { await page.waitForTimeout(700); n++; const f = `${dir}Screenshot-${n}-${tag}.png`; const mk: any[] = [];
      for (const x of m) { let b = null; try { const bb = await x.loc.first().boundingBox({ timeout: 3000 }); b = bb ? [bb.x * 2, bb.y * 2, bb.width * 2, bb.height * 2].map(Math.round) : null; } catch {} mk.push({ b, kind: x.kind || 'good', text: x.text, missing: !b }); }
      await page.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); };
    await openFinance(page, w.id); await page.waitForTimeout(2500);
    const ci = page.locator('button:visible', { hasText: 'Create Invoice' }).first(); const bt = norm(await woBillTo(page).innerText().catch(() => ''));
    await shot('finance', `Step 1: work order ${w.number}, Finance tab - billed to ${payer}`, [{ loc: woBillTo(page), text: `Bill To: ${payer}` }, { loc: ci, text: '"Create Invoice"' }]);
    expect(bt, 'step 1: billed to the payer').toContain(payer); expect(await ci.count(), 'step 2: Create Invoice is there').toBe(1);
    w.invAt = new Date().toISOString(); save(); await ci.click(); await page.waitForTimeout(9000); // never close what Create Invoice opens (L0856)
    await page.reload(); await page.waitForTimeout(6000);
    const main = norm(await page.locator('main').innerText().catch(() => '')); w.after = main.slice(0, 400); w.version = await page.locator('meta[name=app-version]').getAttribute('content').catch(() => null); save();
    await shot('invoiced', `Step 2: after "Create Invoice" - work order ${w.number} is invoiced`, [{ loc: page.getByText(/^\s*Invoiced\s*$/).first(), text: `Work order ${w.number}: Invoiced` }]);
    expect(main, 'step 2: the invoice was created').toMatch(/Invoiced|INV|Invoice #/); }
});
