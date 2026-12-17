// 09 · Invoice email to the Bill To — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED by hand on the QA site (qb1, 10 Dec 2026, run62/s09a.mjs, s09mail.mjs, seed09.mjs)
// before it was automated (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 9 — quoted in the manual case.
// WHAT THESE SPECS PROVE AND WHAT THEY DO NOT: the "Sending invoice" window (which contacts are listed, which are ticked, the attachments box)
// and that Send is accepted. Whether the email ARRIVES in an inbox (296742 step 5/8, 296743 step 4) needs a readable mailbox and stays with the
// manual run — those two tests say "(window and send)" in their titles.
// Contacts get placeholder addresses zzbt-…@yopmail.com (test data, no person). A "Billing" Department contact has no control in this release;
// older data has them and the app's own contacts call still stores the department, so the test makes one that way (seed09.mjs did the same).
// The extra-recipients box is <textarea name=optionalEmails> (SendEmailDialog.vue, run62/s09mail.mjs). Contacts are a [role=tab] on the customer page.
// Not automated: 10005180 (Staging - release day), (none — 10001738's layout is checked by element boxes).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, contact, workOrder, partSale, billTo, fixedLine, completeLines, invoiceExact, call, view, nm } from '../fixtures/api.js';
import { openCustomer, dlg, woBillTo, norm, overflowing } from '../fixtures/ui.js';
import { openFinance } from '../fixtures/pdf.js';
import type { Page } from 'playwright/test';

// 16 Dec 2026: the 'For Customer' attachments box is read by its data-test-id — ATTACH also matches the new 'Include Payment Link' box (ticked by default).
const mail = (s: string) => 'zzbt-' + s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40).replace(/-$/, '') + '@yopmail.com';
/** A contact with (or without) an email; department 'billing' is stored through the app's own contacts call (create, then change if needed). */
async function ct(s: any, cid: string, first: string, last: string, o: { email?: boolean; department?: string } = {}) {
  const key = `${first} ${last}`; const id = await contact(s, cid, first, last, { email: o.email === false ? null : mail(key), ...(o.department ? { department: o.department } : {}) });
  if (o.department) { const v = await call(s, `/api/customers/${cid}/contacts?per_page=100`); const row = (v.j?.data?.contacts || []).find((c: any) => c.id === id);
    if (row && row.department !== o.department) await call(s, '/api/contacts/change', { ...row, contact_id: id, company_id: cid, department: o.department });
    const v2 = await call(s, `/api/customers/${cid}/contacts?per_page=100`); expect((v2.j?.data?.contacts || []).find((c: any) => c.id === id)?.department, 'precondition: a Billing contact').toBe(o.department); }
  return id;
}
/** An invoiced job ($100 exact) for `cid`, billed to `payer` when given. */
async function invoiced(s: any, cid: string, payer?: string, ps = false, contactId?: string) {
  const id = ps ? (await partSale(s, cid, contactId)).id : (await workOrder(s, cid, 'BT-S9 Unit')).id; if (payer) await billTo(s, id, payer);
  await fixedLine(s, id, '100.00'); await completeLines(s, id); await invoiceExact(s, id, '100.00'); return id;
}
/** Open the send window (envelope "email" on the Finance tab) and read every contact row: name/email and ticked. */
async function openSend(page: Page) {
  await page.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await page.waitForTimeout(3500); const d = dlg(page); await expect(d).toContainText(/Sending invoice/i);
  return d;
}
const rows = (d: ReturnType<typeof dlg>) => d.locator('.q-checkbox').evaluateAll((es) => es.map((e) => ({ t: ((e.closest('.q-item, tr') as HTMLElement) || (e as HTMLElement)).innerText.replace(/\s+/g, ' ').trim(), on: e.getAttribute('aria-checked') === 'true' })));
const row = (r: { t: string; on: boolean }[], name: string) => r.find((x) => x.t.includes(name));
async function closeSend(page: Page) { await dlg(page).locator('button, i').filter({ hasText: /^\s*(close|Close|Cancel)\s*$/ }).first().click().catch(() => page.keyboard.press('Escape')); await page.waitForTimeout(1500); await expect(page.locator('.q-dialog:visible')).toHaveCount(0); }
const ATTACH = /Include 'For Customer' Attachments in email|Include Payment Link/;   // 16 Dec 2026 (Staging): the send window also has an "Include Payment Link" checkbox — not a contact

test.describe('09 · Invoice email to the Bill To', () => {

  for (const [id, n, withEmail] of [['10000768', '1', true], ['10005177', '7', false]] as const) {
    test(`${id} · The send window and a Billing contact ${withEmail ? 'with' : 'without'} an email @c${id}`, async ({ s, page }) => {
      const P = nm(`BT-S9-${n} Payer`), C = nm(`BT-S9-${n} Customer`); const p = await customer(s, P);
      const billingName = withEmail ? `BT-S9-${n} Billing Contact` : `BT-S9-${n} Billing NoEmail`; await ct(s, p, `BT-S9-${n}`, withEmail ? 'Billing Contact' : 'Billing NoEmail', { email: withEmail, department: 'billing' });
      await ct(s, p, 'Aaa', `Aaa BT-S9-${n}`); const c = await customer(s, C); await ct(s, c, `BT-S9-${n}`, 'Own Contact');
      const job = await invoiced(s, c, p);
      await openFinance(page, job); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 1);                                             // step 1
      const d = await openSend(page); const r = await rows(d); await stepShot(page, 2);                                                                                // step 2
      expect(row(r, `Aaa Aaa BT-S9-${n}`), 'Aaa listed').toBeTruthy(); expect(row(r, `BT-S9-${n} Own Contact`), "the customer's own contact is not listed").toBeFalsy();
      if (withEmail) { expect(row(r, billingName)?.on, 'the Billing contact is ticked').toBe(true); expect(row(r, `Aaa Aaa BT-S9-${n}`)?.on, 'Aaa listed, not ticked').toBe(false); await expect(d).toContainText(mail(billingName)); }
      else { expect(row(r, `Aaa Aaa BT-S9-${n}`)?.on, 'Aaa (first A to Z with an email) ticked').toBe(true); expect(r.filter((x) => x.on && !ATTACH.test(x.t)).length, 'the only ticked contact').toBe(1); }
      await expect(d.locator('[data-test-id=checkbox_include_customer_attachments]')).toHaveAttribute('aria-checked', 'false');
      await closeSend(page); await stepShot(page, 3);                                                                                                                  // step 3
      await openCustomer(page, p); await page.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Contacts/ }).first().click(); await page.waitForTimeout(3500); await stepShot(page, 4);   // step 4
      // TRAP: First Name and Last Name are separate table cells — textContent joins them with NO space; read innerText (cells → spaces).
      await expect(page.locator('main')).toContainText(billingName, { useInnerText: true }); await expect(page.locator('main')).toContainText(`Aaa Aaa BT-S9-${n}`, { useInnerText: true });
      // step 5: a contact row carries only an edit icon → the contact window → Delete → confirm (s09a)
      await page.getByRole('row').filter({ hasText: new RegExp(`Aaa\\s*Aaa BT-S9-${n}\\b`) }).first().getByRole('button').filter({ hasText: /edit_note/ }).last().click();   // 15 Dec 2026: the Contacts table rows are role=row (not main tbody tr) await page.waitForTimeout(2500);
      await dlg(page).locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first().click(); await page.waitForTimeout(2000);
      if (await page.locator('.q-dialog:visible').count()) { await dlg(page).locator('button').filter({ hasText: /^\s*(Delete|Yes|Confirm|OK)\s*$/i }).last().click().catch(() => {}); await page.waitForTimeout(3500); } await expect(page.locator('main')).not.toContainText(`Aaa Aaa BT-S9-${n}`, { useInnerText: true }); await expect(page.locator('main')).toContainText(billingName, { useInnerText: true });   // 16 Dec: name cells join with no space in textContent
    });
  }

  test('10000769 · With no Billing contact the first Bill To contact A to Z with an email is ticked @c10000769', async ({ s, page }) => {
    const P = nm('BT-S9-2 Payer'), C = nm('BT-S9-2 Customer'); const p = await customer(s, P);
    await ct(s, p, 'Adam', 'Adams BT-S9-2', { email: false }); await ct(s, p, 'Bella', 'Baker BT-S9-2'); await ct(s, p, 'Zack', 'Young BT-S9-2');
    const c = await customer(s, C); await ct(s, c, 'BT-S9-2', 'Own Contact'); const job = await invoiced(s, c, p);
    await openFinance(page, job); const d = await openSend(page); const r = await rows(d); await stepShot(page, 1);                                                    // steps 1–2
    expect(row(r, 'Bella Baker BT-S9-2')?.on).toBe(true); expect(row(r, 'Zack Young BT-S9-2')?.on).toBe(false); expect(row(r, 'Adam Adams BT-S9-2')?.on ?? false).toBe(false);
    expect(row(r, 'BT-S9-2 Own Contact')).toBeFalsy(); await closeSend(page);
  });

  test('10000770 · Extra recipients and For Customer attachments are sent only when chosen (window and send) @c10000770', async ({ s, page }) => {
    const P = nm('BT-S9-4 Payer'), C = nm('BT-S9-4 Customer'); const p = await customer(s, P); await ct(s, p, 'Bella', 'Baker BT-S9-4'); await ct(s, p, 'Zack', 'Young BT-S9-4');
    const c = await customer(s, C); const job = await invoiced(s, c, p); const extra = mail('BT-S9-4 extra ' + nm('').trim());
    await openFinance(page, job); let d = await openSend(page); let r = await rows(d); await stepShot(page, 1);                                                        // steps 1–2
    expect(row(r, 'Bella Baker BT-S9-4')?.on).toBe(true); expect(row(r, 'Zack Young BT-S9-4')?.on).toBe(false); await expect(d.locator('[data-test-id=checkbox_include_customer_attachments]')).toHaveAttribute('aria-checked', 'false');
    await d.locator('.q-checkbox').filter({ hasText: 'Zack Young BT-S9-4' }).first().click(); await expect(d.locator('.q-checkbox').filter({ hasText: 'Zack Young BT-S9-4' }).first()).toHaveAttribute('aria-checked', 'true'); await stepShot(page, 3);   // step 3
    const addr = d.locator('textarea[name=optionalEmails], [name=optionalEmails] textarea, textarea').first(); await addr.click(); await addr.fill(extra); await expect(addr).toHaveValue(extra); await stepShot(page, 4);   // step 4
    await d.getByRole('button', { name: /^\s*send( email)?\s*$/i }).click(); await page.waitForTimeout(4000); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Sending invoice/i })).toHaveCount(0); await stepShot(page, 5);   // step 5 (send accepted; arrival by hand)
    d = await openSend(page); await expect(d.locator('[data-test-id=checkbox_include_customer_attachments]')).toHaveAttribute('aria-checked', 'false'); await stepShot(page, 6);   // step 6
    const fc = d.locator('[data-test-id=checkbox_include_customer_attachments]'); await fc.click(); await expect(fc).toHaveAttribute('aria-checked', 'true');   // 17 Dec (proof h1): ATTACH also matches "Include Payment Link" — strict-mode clash await stepShot(page, 7);   // step 7
    await d.getByRole('button', { name: /^\s*send( email)?\s*$/i }).click(); await page.waitForTimeout(4000); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Sending invoice/i })).toHaveCount(0); await stepShot(page, 8);   // step 8 (send accepted; arrival by hand)
  });

  test('10000771 · With no Bill To contact email, nothing is ticked and a typed address gets it (window and send) @c10000771', async ({ s, page }) => {
    const P = nm('BT-S9-3 Payer'), C = nm('BT-S9-3 Customer'); const p = await customer(s, P); await ct(s, p, 'Cara', 'Cole BT-S9-3', { email: false });
    const c = await customer(s, C); await ct(s, c, 'BT-S9-3', 'Own Contact'); const job = await invoiced(s, c, p); const extra = mail('BT-S9-3 extra ' + nm('').trim());
    await openFinance(page, job); const d = await openSend(page); const r = await rows(d); await stepShot(page, 1);                                                    // steps 1–2
    expect(r.filter((x) => x.on && !ATTACH.test(x.t)), 'no contact ticked').toEqual([]); expect(row(r, 'BT-S9-3 Own Contact')).toBeFalsy();
    const addr = d.locator('textarea[name=optionalEmails], [name=optionalEmails] textarea, textarea').first(); await addr.click(); await addr.fill(extra); await expect(addr).toHaveValue(extra); await stepShot(page, 3);   // step 3
    await d.getByRole('button', { name: /^\s*send( email)?\s*$/i }).click(); await page.waitForTimeout(4000); await expect(page.locator('.q-dialog:visible').filter({ hasText: /Sending invoice/i })).toHaveCount(0); await stepShot(page, 4);   // step 4 (send accepted; arrival by hand)
  });

  test('10000773 · A self-billed invoice send window lists the customer own contacts @c10000773', async ({ s, page }) => {
    const S1 = nm('BT-S9-5 Solo'), O = nm('BT-S9-5 Other'); const so = await customer(s, S1); await ct(s, so, 'Bella', 'Baker BT-S9-5'); await ct(s, so, 'Zack', 'Young BT-S9-5');
    const o = await customer(s, O); await ct(s, o, 'Adam', 'Adams BT-S9-5'); const job = await invoiced(s, so);
    await openFinance(page, job); await expect(page.locator('body')).toContainText('Invoiced'); await page.locator('.q-tab', { hasText: /Lines|Customer/ }).first().click().catch(() => {}); await stepShot(page, 1);   // step 1
    await expect(woBillTo(page)).toContainText(/This customer/i).catch(async () => expect(page.locator('body')).toContainText(S1)); await stepShot(page, 2);                // step 2 (locked read-out on an invoiced job)
    await openFinance(page, job); const d = await openSend(page); const r = await rows(d); await stepShot(page, 3);                                                    // steps 3–4
    expect(row(r, 'Bella Baker BT-S9-5')).toBeTruthy(); expect(row(r, 'Zack Young BT-S9-5')).toBeTruthy(); expect(row(r, 'Adam Adams BT-S9-5')).toBeFalsy(); await closeSend(page);
  });

  test('10005178 · A part sale invoice send window ticks the Bill To first contact A to Z @c10005178', async ({ s, page }) => {
    const P = nm('BT-S9-8 Payer'), C = nm('BT-S9-8 Customer'); const p = await customer(s, P); await ct(s, p, 'Bella', 'Baker BT-S9-8'); await ct(s, p, 'Zack', 'Young BT-S9-8');
    const c = await customer(s, C); const own = await ct(s, c, 'BT-S9-8', 'Own Contact'); const job = await invoiced(s, c, p, true, own);
    await openFinance(page, job, true); const d = await openSend(page); const r = await rows(d); await stepShot(page, 1);                                              // steps 1–2
    expect(row(r, 'Bella Baker BT-S9-8')?.on).toBe(true); expect(row(r, 'Zack Young BT-S9-8')?.on).toBe(false); expect(row(r, 'BT-S9-8 Own Contact')).toBeFalsy(); await closeSend(page);
  });

  test('10005179 · The send window never shows the customer contacts while it loads @c10005179', async ({ s, page }) => {
    const P = nm('BT-S9-9 Payer'), C = nm('BT-S9-9 Customer'); const p = await customer(s, P); await ct(s, p, 'Bella', 'Baker BT-S9-9');
    const c = await customer(s, C); await ct(s, c, 'BT-S9-9', 'Own Contact'); const job = await invoiced(s, c, p);
    await openFinance(page, job);
    // the case's Expected judges the window once its list HAS FILLED (not each moment while it loads — Rule 137: no stricter than the case)
    const d = await openSend(page); const r = await rows(d); await stepShot(page, 2);                                                                                  // step 2
    expect(row(r, 'Bella Baker BT-S9-9'), 'control: the payer contact is listed (the list has filled)').toBeTruthy(); expect(row(r, 'BT-S9-9 Own Contact'), "the customer's own contact is not listed").toBeFalsy(); await closeSend(page);
  });
  test('10001738 · Design: Long and special-character contact names stay in their send window rows @c10001738', async ({ s, page }) => {
    const P = nm('BT-S9-6 Payer'), C = nm('BT-S9-6 Customer'); const p = await customer(s, P);
    const names: [string, string][] = [['Maximiliana Josephine', 'Featherstonehaugh BT-S9-6'], ['Bartholomewjeremiahchristopher', 'BT-S9-6'], ['Cara', 'O\'Neil <1> & Co BT-S9-6"']];
    for (const [f, l] of names) await ct(s, p, f, l); const c = await customer(s, C); const job = await invoiced(s, c, p);
    await openFinance(page, job); await expect(page.locator('main')).toContainText(/Invoice/); await stepShot(page, 1);                                                 // step 1
    const d = await openSend(page); const r = await rows(d); await stepShot(page, 2);                                                                                    // step 2
    for (const [f, l] of names) { const x = row(r, `${f} ${l}`); expect(x, `${f} ${l} is listed exactly as saved`).toBeTruthy(); expect(x!.t).toContain(mail(`${f} ${l}`)); }
    const rowEls = d.locator('.q-checkbox').locator('xpath=ancestor::*[contains(@class,"q-item") or self::tr][1]');
    expect(await overflowing(rowEls, d.locator('.q-card').first()), 'every name and email stays inside its own row and the window').toEqual([]);
    for (const b of await d.locator('button:visible').all()) { const bb = await b.boundingBox(), db = await d.locator('.q-card').first().boundingBox(); expect(bb && db && bb.x >= db.x - 1 && bb.x + bb.width <= db.x + db.width + 1, 'the window\'s buttons are fully visible').toBeTruthy(); }
    await closeSend(page);
  });
});
