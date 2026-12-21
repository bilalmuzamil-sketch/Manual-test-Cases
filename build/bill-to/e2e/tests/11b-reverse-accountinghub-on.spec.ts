// 11b · Reverse and invoice again — the AccountingHub-ON test (PRD v38 S11-R5b), case 10007759 (library only, not in run 62 — QA lead 21 Dec 2026).
// Its OWN FILE because it needs a fresh worker: every other Reverse test calls hideAccountingHub(), which stays on in the worker's shared browser
// (21 Dec 2026, r5c), and a worker option (test.use workplace) is only allowed at the top of a file, never in a describe group (r5d).
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, setCustomer, workOrder, billTo, fixedLine, completeLines, invoiceExact, deposit, payFull, view, call, EXEMPT, nm } from '../fixtures/api.js';
import { clickCreateInvoice, settleAfterCreateInvoice, openCustomer, dlg, woBillTo, norm, hideAccountingHub, reloadPage } from '../fixtures/ui.js';
import { openFinance, printPdf } from '../fixtures/pdf.js';
import { asUser, go, type RoleKey } from '../fixtures/roles.js';
import type { Page } from 'playwright/test';

test.use({ workplace: process.env.BT_WORKPLACE || 'Lethbridge' });

const PAID_SELF = 'This invoice has been paid, please delete payment before reversing.';
const PAID_BY = (p: string) => `This invoice has been paid by ${p}. Delete the payment before reversing.`;
const DEP_APPLIED = (p: string) => `This invoice has a deposit from ${p} applied. Reverse the payment that applied it before reversing.`;
const INV = "Invoiced. Reverse the invoice to change who's billed.";
async function cust(s: any, name: string, extra: Record<string, unknown> = {}) { const id = await customer(s, name, null, { shop_supplies_charge: 0, ...extra }); await setCustomer(s, id, name, { shop_supplies_charge: 0, ...extra }, EXEMPT); return id; }
/** seed11.mjs `J`: a $100 work order for `cid`, optionally billed to `payer`, a deposit taken BEFORE invoicing, invoiced, then part/full payment. */
async function job(s: any, cid: string, o: { payer?: string; dep?: number; part?: number; paid?: boolean; invoice?: boolean } = {}) {
  const w = await workOrder(s, cid, 'BT-S11 Unit'); if (o.payer) await billTo(s, w.id, o.payer); await fixedLine(s, w.id, '100.00');
  if (o.dep) { await call(s, '/api/work-orders/change-status', { id: w.id, status: 'approved' }); await deposit(s, w.id, o.dep); }
  if (o.invoice !== false) { await completeLines(s, w.id); await invoiceExact(s, w.id, '100.00'); if (o.part) await payFull(s, w.id, o.part); if (o.paid) await payFull(s, w.id); }
  return { id: w.id, number: (await view(s, w.id)).display_number };
}

test.describe('11b · Reverse with AccountingHub on', () => {
  // PRD v38 (20 Dec 2026) S11-R5b: on an Organization with AccountingHub live, AccountingHub's message shows instead of M6 or M7.
  // TRAPS: (1) NEVER call hideAccountingHub() here — every other Reverse test hides it to reach M6/M7; this one needs it ON.
  // (2) The message sits on the invoice menu's "Reverse" item (qb1, 14 Dec, L0842), so reverse() (which wants an item reading exactly
  // "Reverse") cannot be used. (3) Positive control: the app's own question to AccountingHub (/api/accounting-restrictions/…) must be
  // seen answering for this invoice, and the menu must offer a Reverse item at all, before "no M6/M7 window" means anything.
  // (4) 21 Dec 2026, run r5c-1: the browser is SHARED by every test in a worker and hideAccountingHub() stays on for all later tests, so after
  // 10000789/10000790 this test saw a bare "Reverse". It therefore runs in its OWN worker (test.use workplace → fresh sign-in, fresh browser)
  // and requires a 200 answer from AccountingHub about an invoice (a hidden browser answers 403 "hidden in this test browser").
  test('10007759 · AccountingHub live: Reverse on a paid invoice shows AccountingHub\'s message @c10007759', async ({ s, page }) => {
    test.setTimeout(600_000);   // 21 Dec 2026 r5e-2: 5 customers + 3 invoiced work orders overran 240 s on a slow Staging, at step 6 after every check had passed
    const MSG = 'This action is blocked because this transaction is linked to other accounting activity.';
    const asked: string[] = []; page.on('response', (r) => { if (/\/api\/accounting-restrictions\//.test(r.url())) asked.push(`${r.status()} ${r.url().split('/api/')[1]}`); });
    async function blockedReverse(J: { id: string }, banned: string) {
      await openFinance(page, J.id); const kb = page.locator('main i').filter({ hasText: /^more_vert$/ }); let txt = '';
      for (let i = 0; i < await kb.count() && !txt; i++) { await kb.nth(i).click(); await page.waitForTimeout(2500); const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Reverse/ });
        if (await it.count()) txt = norm(await it.first().innerText()); else await page.keyboard.press('Escape'); }
      expect(txt, 'the invoice menu offers a Reverse item (positive control)').toMatch(/Reverse/);
      return txt;
    }
    async function afterClick(J: { id: string }, banned: string, n: number) {
      await page.locator('.q-menu:visible .q-item').filter({ hasText: /Reverse/ }).first().click({ force: true }).catch(() => {}); await page.waitForTimeout(2500);
      await expect(page.locator('body'), 'no M6/M7 Warning window').not.toContainText(banned);
      await page.keyboard.press('Escape'); expect((await view(s, J.id)).status).toMatch(/invoiced/i);
    }
    const B1 = nm('BT-S11-20 Branch'), P1 = nm('BT-S11-20 Payer'), B2 = nm('BT-S11-21 Branch'), P2 = nm('BT-S11-21 Payer'), SELF = nm('BT-S11-22 Self');
    const b1 = await cust(s, B1), p1 = await cust(s, P1), b2 = await cust(s, B2), p2 = await cust(s, P2), me = await cust(s, SELF);
    const J1 = await job(s, b1, { payer: p1, part: 40 }), J2 = await job(s, b2, { payer: p2, dep: 20 }), J3 = await job(s, me, { part: 40 });
    await openFinance(page, J1.id); expect(Number((await view(s, J1.id)).invoice_balance)).toBe(60); await stepShot(page, 1);                                            // step 1
    let t = await blockedReverse(J1, PAID_BY(P1)); await stepShot(page, 2); expect(t).toContain(MSG); await afterClick(J1, PAID_BY(P1), 2);                         // step 2
    await openFinance(page, J2.id); await expect(page.locator('main')).toContainText('20.00'); await stepShot(page, 3);                                                  // step 3
    t = await blockedReverse(J2, DEP_APPLIED(P2)); await stepShot(page, 4); expect(t).toContain(MSG); await afterClick(J2, DEP_APPLIED(P2), 4);                       // step 4
    await openFinance(page, J3.id); expect(Number((await view(s, J3.id)).invoice_balance)).toBe(60); await stepShot(page, 5);                                            // step 5
    t = await blockedReverse(J3, PAID_SELF); await stepShot(page, 6); expect(t).toContain(MSG); await afterClick(J3, PAID_SELF, 6);                                   // step 6
    expect(asked.some((a) => /^200 accounting-restrictions\/invoice\//.test(a)), `AccountingHub answered for an invoice (not hidden): ${asked.join(' | ')}`).toBeTruthy();
    console.log('S11R5B', JSON.stringify({ jobs: [J1.number, J2.number, J3.number], asked }));
  });
});
