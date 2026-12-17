// zz-stg-old.spec.ts — 17 Dec 2026, Staging: run-62 tests that need OLD data shapes.
//   @oldpaidseed — 10000673 (item 296631) precondition: a work order whose status is Complete while its invoice is paid in full (data from before
//                 Create Invoice marked work orders Invoiced). The case's precondition allows making it ("ask a developer to set a paid work order back
//                 to Complete keeping its invoice and payment"); here the app's own status call is tried on a paid work order and READ BACK — if the
//                 product refuses, the refusal is recorded and nothing is faked. Records: /tmp/claude-0/old-1217.json.
import { test, expect } from '../fixtures/test.js';
import { customer, asset, workOrderOn, billTo, makeComplete, invoiceWO, payFull, view, call } from '../fixtures/api.js';
import fs from 'node:fs';

const FN = '/tmp/claude-0/old-1217.json'; const S: any = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));

test('old paid work order back to Complete @oldpaidseed', async ({ s }) => {
  test.setTimeout(10 * 60_000); const sfx = S.sfx || (S.sfx = String(Date.now()).slice(-4)); save();
  for (const k of ['Shop', 'Payer', 'Other']) if (!S[k]) { S[k] = { name: `BT-S3-10 ${k} ${sfx}`, id: await customer(s, `BT-S3-10 ${k} ${sfx}`) }; save(); }
  if (!S.W) { const a = await asset(s, S.Shop.id, `BT-S3-10 Unit ${sfx}`); const w = await workOrderOn(s, S.Shop.id, a); S.W = { id: w.id }; save(); await billTo(s, w.id, S.Payer.id); await makeComplete(s, w.id); }
  let v = await view(s, S.W.id); if (!v.invoice_id) { await invoiceWO(s, S.W.id); v = await view(s, S.W.id); }
  if (!/paid/i.test(String(v.status))) { await payFull(s, S.W.id); v = await view(s, S.W.id); }
  S.W.before = { number: v.display_number, status: v.status, invoice: v.invoice_id, balance: v.invoice_balance, bill_to: v.bill_to_company_name }; save();
  const tries: any[] = [];
  for (const body of [{ id: S.W.id, status: 'complete' }, { id: S.W.id, status: 'completed' }]) { const r = await call(s, '/api/work-orders/change-status', body); tries.push({ body: body.status, status: r.status, j: JSON.stringify(r.j).slice(0, 300) }); v = await view(s, S.W.id); if (/^complete$/i.test(String(v.status))) break; }
  S.W.tries = tries; S.W.after = { status: v.status, invoice: v.invoice_id, balance: v.invoice_balance, bill_to: v.bill_to_company_name }; save();
  console.log('oldpaid', JSON.stringify(S.W));
});

// ---- shared picture helper (annotate.py marks.json shape, DPR 2) ----
import { openCustomer, openJob, dlg, norm, woBillTo, saveCustomerWindow } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { APP } from '../fixtures/boot.js';
import type { Page } from 'playwright/test';
function ev(c: string, page: Page) { const dir = `${process.env.BT_EVOLD || '/tmp/claude-0/ev-old'}/${c}/`; fs.mkdirSync(dir, { recursive: true }); const marks: any[] = []; let n = 0;
  const shot = async (tag: string, title: string, m: { loc: any; kind?: string; text: string }[] = []) => { await page.waitForTimeout(700); n++; const f = `${dir}Screenshot-${n}-${tag}.png`; const mk: any[] = [];
    for (const x of m) { let b = null; try { const bb = await x.loc.first().boundingBox({ timeout: 3000 }); b = bb ? [bb.x * 2, bb.y * 2, bb.width * 2, bb.height * 2].map(Math.round) : null; } catch {} mk.push({ b, kind: x.kind || 'good', text: x.text, missing: !b }); }
    await page.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
  return { shot, dir }; }
const fldE = (page: Page, label: string) => dlg(page).locator('label').filter({ hasText: new RegExp('^\\s*' + label) }).first();

// 10000959 (item 296705): S3-14144 at Staging Lethbridge - 4310 was invoiced 6 Apr 2026, long before Bill To reached Staging (16 Dec); its customer
// "Apollo Beach Truck & Equipment Repair" is used by no other test. S7-R1a (PRD v35): "Invoices created before release keep printing the customer's
// current phone." The phone is changed to 555-0141 and set back (read back) in the same test.
test('10000959 · An invoice from before the Bill To release prints the customer\'s current phone @r10000959', async ({ s, page }) => {
  test.setTimeout(15 * 60_000); const WO = 'd2323e48-7f59-43c1-aaa0-68793011659b', CUST = '4f8e5beb-78a2-44ed-9dfe-eebc1bc2e8f4'; const { shot, dir } = ev('10000959', page); const F: any = {};
  const digits = (t: string) => t.replace(/\D/g, ''); const phoneOnPage = async () => norm(await page.locator('main').innerText()).match(/Phone\s*([()\d\s.+-]{7,})/)?.[1]?.trim() || '';
  await openCustomer(page, CUST); F.phone0 = await phoneOnPage(); await shot('customer', `Step 1: the customer page shows its phone number: ${F.phone0}`, [{ loc: page.locator('main').getByText(F.phone0 || 'Phone').first(), text: `Phone: ${F.phone0}` }]);
  expect(digits(F.phone0).length, 'step 1: a phone number is on file').toBeGreaterThanOrEqual(10);
  const doc = async (n: number) => { await openFinance(page, WO); await page.waitForTimeout(2000); const pdf = await printPdf(page); fs.writeFileSync(`${dir}pdf-${n}.pdf`, pdf.bytes); fs.writeFileSync(`${dir}items-${n}.json`, JSON.stringify(pdf.items)); return norm(pdf.text); };
  F.doc1 = await doc(2); F.has0 = digits(F.doc1).includes(digits(F.phone0)); expect(F.has0, 'step 2: the printed invoice shows the phone written down').toBeTruthy();
  try {
    await openCustomer(page, CUST); await shot('customer-again', 'Step 3: the customer page opens', []);
    await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2000); await expect(dlg(page)).toContainText('Edit Customer'); await shot('edit', 'Step 4: the Edit Customer window opens', [{ loc: fldE(page, 'Phone'), text: 'Phone' }]);
    const ph = fldE(page, 'Phone').locator('input'); await ph.fill(''); await ph.type('5550141'); await page.waitForTimeout(800); F.typed = await ph.inputValue();
    await shot('phone-typed', `Step 5: the phone field shows ${F.typed}`, [{ loc: fldE(page, 'Phone'), text: `Phone: ${F.typed}` }]); expect(digits(F.typed)).toBe('5550141');
    await saveCustomerWindow(page); await page.waitForTimeout(2000); F.phone1 = await phoneOnPage(); await shot('saved', `Step 6: the window closes and the customer page shows ${F.phone1}`, [{ loc: page.locator('main').getByText(F.phone1 || '555').first(), text: `Phone: ${F.phone1}` }]);
    expect(digits(F.phone1)).toBe('5550141');
    F.doc2 = await doc(7); F.has1 = digits(F.doc2).includes('5550141'); F.still0 = digits(F.doc2).includes(digits(F.phone0)); expect(F.has1, 'step 7: the printed invoice now shows 555-0141').toBeTruthy();
  } finally {
    await openCustomer(page, CUST); await page.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await page.waitForTimeout(2000);
    const ph = fldE(page, 'Phone').locator('input'); await ph.fill(''); await ph.type(digits(F.phone0)); await page.waitForTimeout(800); F.back = await ph.inputValue();
    await shot('restore', `Step 9: the phone field shows the number written down, ${F.back}`, [{ loc: fldE(page, 'Phone'), text: `Phone: ${F.back}` }]);
    await saveCustomerWindow(page); await page.waitForTimeout(2000); F.phone2 = await phoneOnPage(); await shot('restored', `Step 10: the customer page shows ${F.phone2} again`, [{ loc: page.locator('main').getByText(F.phone2 || 'Phone').first(), text: `Phone: ${F.phone2}` }]);
    fs.writeFileSync(dir + 'facts.json', JSON.stringify({ ...F, doc1: F.doc1?.slice(0, 900), doc2: F.doc2?.slice(0, 900) }, null, 1));
  }
  expect(digits(F.phone2), 'step 10: the phone is back').toBe(digits(F.phone0));
});

// 10005314 (item 296642): a work order made from a due maintenance service starts billed to the customer's default (Bill Invoices To).
// Set-up as on the QA site (L0785): Settings > Maintenance > schedule "ZZ BT Schedule" (service "ZZ BT Service", every 1 month); asset Maintenance tab >
// "Enroll in Schedule"; row ⋮ "Mark complete" on a past date makes it due; row ⋮ "Create work order".
test('10005314 · A work order made from a due maintenance service starts billed to the default @r10005314', async ({ s, page }) => {
  test.setTimeout(20 * 60_000); const { shot, dir } = ev('10005314', page); const F: any = {}; const sfx = String(Date.now()).slice(-4);
  const P = `BT-S3-21 Payer ${sfx}`, B = `BT-S3-21 Branch ${sfx}`; const pid = await customer(s, P); const bid = await customer(s, B, pid); const a = await asset(s, bid, `BT-S3-21 Unit ${sfx}`); Object.assign(F, { P, B, vehicle: a.vehicle_id });
  const items = () => page.locator('.q-menu:visible .q-item');
  await page.goto(`${APP}/administration/maintenance-schedules`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); F.hasSched = /ZZ BT Schedule/.test(await page.locator('body').innerText());
  if (!F.hasSched) { await page.locator('button:visible').filter({ hasText: /New schedule/ }).first().click(); await page.waitForTimeout(4000);
    await page.locator('button:visible').filter({ hasText: /^\s*edit\s*$/ }).first().click(); await page.waitForTimeout(1200); const nmI = page.locator('input:visible').first(); await nmI.fill('ZZ BT Schedule'); await nmI.press('Enter'); await page.waitForTimeout(1200);
    await page.locator('button:visible').filter({ hasText: /Add service/ }).first().click(); await page.waitForTimeout(3000); const d = page.locator('.q-dialog:visible').last();
    await d.locator('[data-test-id=input_maintenance_service_name] input, input[aria-label="Service name"]').first().fill('ZZ BT Service');
    const iv = d.locator('[data-test-id=select_maintenance_interval_value_calendar]').first(); await iv.click(); await page.waitForTimeout(1200); await items().filter({ hasText: /^\s*(check\s*)?1\s*$/ }).first().click();
    await d.locator('button').filter({ hasText: /^\s*Add service\s*$/ }).last().evaluate((b) => (b as HTMLElement).click()); await page.waitForTimeout(3000);
    await page.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().evaluate((b) => (b as HTMLElement).click()); await page.waitForTimeout(4000); F.schedSaved = (await page.locator('.q-notification').allInnerTexts()).map(norm); fs.writeFileSync(dir + 'facts.json', JSON.stringify(F, null, 1)); }
  const assetUrl = `${APP}/customers/vehicle/${a.vehicle_id}/maintenance?companyId=${bid}`; const row = () => page.locator('main tr, main .q-item').filter({ hasText: 'ZZ BT Service' }).last();
  await page.goto(assetUrl, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
  await page.locator('button:visible').filter({ hasText: /Enroll in Schedule/ }).first().click(); await page.waitForTimeout(3000); const d2 = page.locator('.q-dialog:visible').last();
  const sel = d2.locator('[data-test-id=select_maintenance_enrolment_schedule]').first(); await sel.click(); await page.waitForTimeout(1500); // the list is long and only draws what is scrolled to (typing does not filter it): scroll the menu down until the option is drawn
  for (let i = 0; i < 40 && !(await items().filter({ hasText: 'ZZ BT Schedule' }).count()); i++) { await page.locator('.q-menu:visible').first().evaluate((el) => { el.scrollTop += 400; }); await page.waitForTimeout(400); }
  F.schedOptions = (await items().allInnerTexts()).map(norm).slice(0, 8); await items().filter({ hasText: 'ZZ BT Schedule' }).first().click({ timeout: 20000 }); await page.waitForTimeout(800);
  await d2.locator('button:enabled').filter({ hasText: /^\s*Enroll\s*$/ }).last().click(); await page.waitForTimeout(4000);
  await page.goto(assetUrl, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); F.rowEnrolled = norm(await row().innerText().catch(() => ''));
  const rowMenu = async (item: RegExp) => { await row().locator('i, button').filter({ hasText: /more_vert/ }).last().click(); await page.waitForTimeout(1500); await items().filter({ hasText: item }).first().click(); await page.waitForTimeout(3000); };
  await rowMenu(/Mark complete/); const d3 = page.locator('.q-dialog:visible').last(); F.completeWin = norm(await d3.innerText().catch(() => '')).slice(0, 500);
  const dt = d3.locator('label').filter({ hasText: /date|Date/ }).locator('input').first(); if (await dt.count()) { await dt.click(); await dt.fill('10/01/2026'); await dt.press('Tab'); await page.waitForTimeout(800); }
  await d3.locator('button:enabled').filter({ hasText: /^\s*(Mark complete|Complete|Save|Confirm)\s*$/i }).last().click(); await page.waitForTimeout(4000); for (let i = 0; i < 2 && await page.locator('.q-dialog:visible').count(); i++) await page.keyboard.press('Escape');
  await page.goto(assetUrl, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); F.rowDue = norm(await row().innerText().catch(() => ''));
  await shot('maintenance-due', `Step 1: asset "BT-S3-21 Unit ${sfx}" - Maintenance tab: the service is due`, [{ loc: row(), text: 'ZZ BT Service - ' + (F.rowDue.match(/(Overdue|Due[^A-Z]*)/i)?.[0] || 'due') }]);
  expect(F.rowDue, 'precondition: the service is due').toMatch(/Overdue|Due/i);
  await row().locator('i, button').filter({ hasText: /more_vert/ }).last().click(); await page.waitForTimeout(1500); await shot('row-menu', 'Step 1: the service row menu - "Create work order"', [{ loc: items().filter({ hasText: /Create work order/ }).first(), text: 'Create work order' }]);
  await items().filter({ hasText: /Create work order/ }).first().click(); await page.waitForTimeout(6000);
  for (let i = 0; i < 4 && await page.locator('.q-dialog:visible').count(); i++) { const b = dlg(page).locator('button:enabled').filter({ hasText: /^\s*(Create|Create Work Order|Create work order|Save|Next|Confirm|OK|Yes)\s*$/i }).last(); if (await b.count()) { await b.click(); await page.waitForTimeout(6000); } else { await page.keyboard.press('Escape'); await page.waitForTimeout(1000); } }
  for (let i = 0; i < 2 && await page.locator('.q-dialog:visible').filter({ hasText: 'New Line' }).count(); i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(1200); } // the usual New Line window opens with a new work order
  F.url = page.url(); F.main = norm(await page.locator('body').innerText().catch(() => '')).slice(0, 1500); // the Customer card sits outside <main>
  await shot('new-wo', `Step 1: a new work order opens for "${B}"`, [{ loc: page.locator('main').getByText(B).first(), text: `New work order for ${B}` }]);
  F.bt = norm(await woBillTo(page).innerText().catch(() => '')); await shot('card', `Step 2: the new work order's Customer card - "Bill To" reads "${P}"`, [{ loc: woBillTo(page), text: `Bill To: ${F.bt.replace(/^Bill To\s*/, '')}` }]);
  fs.writeFileSync(dir + 'facts.json', JSON.stringify(F, null, 1));
  expect(F.main, 'step 1: work order for the Branch').toContain(B); expect(F.bt, 'step 2: Bill To = the default').toContain(P);
});
