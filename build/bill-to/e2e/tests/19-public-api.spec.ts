// 19 · API - Public API Bill To on work orders and invoices — TMS run 62 section of the same name.
// One test per manual case, TMS case id FIRST. Every case PASSED on the QA site (qb1, 10 Dec 2026, run62/s19api.mjs) before it was automated
// (Rule 115). Source of every expected result: the Bill To PRD (Confluence 1003585538), Story 19 — quoted in the manual case.
// NEEDS the organisation's Public API key in BT_PUBLIC_API_KEY (Settings → API keys; the organisation must have the "openapi" feature). It is a
// secret: give it through the environment / CI secret store, never in a file. Without it these tests are SKIPPED with that reason.
// Requests go to https://<api host>/api/v1 with "Authorization: Bearer <key>" and an Idempotency-Key, as the documentation shows.
import { test, expect, stepShot } from '../fixtures/test.js';
import { customer, asset, workOrder, billTo, makeComplete, invoiceWO, authorizer, view, nm } from '../fixtures/api.js';
import { openJob, woBillTo } from '../fixtures/ui.js';
import { APIH, APP } from '../fixtures/boot.js';

const KEY = process.env.BT_PUBLIC_API_KEY || '';
async function api(s: any, method: string, path: string, body?: unknown) {
  const r = await s.ctx.request.fetch(`https://${APIH}/api/v1${path}`, { method, headers: { Authorization: 'Bearer ' + KEY, Accept: 'application/json', 'Content-Type': 'application/json', 'Idempotency-Key': 'zz-bt-' + Date.now() + Math.random() }, data: body === undefined ? undefined : JSON.stringify(body), ignoreHTTPSErrors: true });
  const t = await r.text(); let j: any; try { j = JSON.parse(t); } catch { j = t.slice(0, 300); } return { status: r.status(), j, d: j?.data ?? j };
}
const invoiced = async (s: any, cid: string, payer?: string) => { const w = await workOrder(s, cid, 'BT-S19 Unit'); if (payer) await billTo(s, w.id, payer); await makeComplete(s, w.id); await invoiceWO(s, w.id); return { id: w.id, invoice_id: (await view(s, w.id)).invoice_id as string }; };
const ids = (r: { d: any }) => (Array.isArray(r.d) ? r.d : []).map((x: any) => x.id);
const woIds = (r: { d: any }) => (Array.isArray(r.d) ? r.d : []).map((x: any) => x.work_order_id ?? x.id);

test.describe('19 · API - Public API Bill To on work orders and invoices', () => {
  test.skip(!KEY, 'set BT_PUBLIC_API_KEY (the organisation Public API key) to run the Public API tests');

  test('10000861 · Public API work orders and invoices add the Bill To and keep the customer fields @c10000861', async ({ s }) => {
    const B = await customer(s, nm('BT-S19-7 Branch')), P = await customer(s, nm('BT-S19-7 Payer')), So = await customer(s, nm('BT-S19-7 Solo'));
    const A = await invoiced(s, B, P); const Bj = await workOrder(s, So, 'BT-S19-7b Unit');
    let r = await api(s, 'GET', `/work-orders/${A.id}`); expect(r.status).toBe(200); expect(r.d.bill_to_company_id).toBe(P); expect(r.d.company_id).toBe(B);                  // step 1
    r = await api(s, 'GET', `/invoices/${A.invoice_id}`); expect(r.status).toBe(200); expect(r.d.bill_to_company_id).toBe(P); expect(r.d.bill_to?.name).toBe(nm('BT-S19-7 Payer')); expect(r.d.company_id).toBe(B);   // step 2
    r = await api(s, 'GET', `/work-orders/${Bj.id}`); expect(r.status).toBe(200); expect(r.d.bill_to_company_id).toBe(So); expect(r.d.company_id).toBe(So);                 // step 3
  });

  test('10000864 · Public API lists filter by Bill To and refuse a malformed id @c10000864', async ({ s }) => {
    const B = await customer(s, nm('BT-S19-8 Branch')), P = await customer(s, nm('BT-S19-8 Payer'));
    const A = await invoiced(s, B, P), Bb = await invoiced(s, B), C = await invoiced(s, P);
    let r = await api(s, 'GET', `/work-orders?bill_to_company_id=${P}&limit=100`); expect(r.status).toBe(200);                                   // step 1
    expect(ids(r)).toContain(A.id); expect(ids(r)).toContain(C.id); expect(ids(r)).not.toContain(Bb.id);
    r = await api(s, 'GET', `/invoices?bill_to_company_id=${P}&limit=100`); expect(r.status).toBe(200);                                         // step 2
    expect(woIds(r)).toContain(A.id); expect(woIds(r)).toContain(C.id); expect(woIds(r)).not.toContain(Bb.id);
    r = await api(s, 'GET', '/work-orders?bill_to_company_id=abc'); expect(r.status).toBe(400); expect(Array.isArray(r.j?.data)).toBeFalsy();   // step 3
    r = await api(s, 'GET', '/invoices?bill_to_company_id=abc'); expect(r.status).toBe(400); expect(Array.isArray(r.j?.data)).toBeFalsy();      // step 4
  });

  test('10000866 · The Public API per-customer invoice list stays by the customer the work was for @c10000866', async ({ s }) => {
    const B = await customer(s, nm('BT-S19-9 Branch')), P = await customer(s, nm('BT-S19-9 Payer'));
    const A = await invoiced(s, B, P), Bb = await invoiced(s, B), C = await invoiced(s, P);
    let r = await api(s, 'GET', `/customers/${B}/invoices?limit=100`); expect(r.status).toBe(200); expect(woIds(r)).toContain(A.id); expect(woIds(r)).toContain(Bb.id);   // step 1
    r = await api(s, 'GET', `/customers/${P}/invoices?limit=100`); expect(r.status).toBe(200); expect(woIds(r)).toContain(C.id); expect(woIds(r)).not.toContain(A.id);     // step 2
  });

  test('10000868 · The Public API changelog announces the Bill To addition @c10000868', async () => {
    // The Public API changelog is the document docs/api/v1/changelog.md in the ShopView code repository (read at the tested build's commit, L0800);
    // the in-app API Documentation page does not link it (re-checked 15 Dec 2026: no changelog on /api-docs or Settings → Open API). So this test reads
    // the document: BT_API_CHANGELOG = its path (in the shopview repo: docs/api/v1/changelog.md). Without it the test SKIPS and says so.
    const f = process.env.BT_API_CHANGELOG || ''; test.skip(!f, 'needs BT_API_CHANGELOG = path to docs/api/v1/changelog.md of the build under test');
    const fs = await import('node:fs'); const text = fs.readFileSync(f, 'utf8'); expect(text.length, 'positive control: the changelog was read').toBeGreaterThan(1000);
    // "Among the newest entries": the changelog is newest-first — look at its first 400 lines only.
    const head = text.split('\n').slice(0, 400).join('\n');
    expect(head, 'an entry announces the Bill To added to work orders and invoices').toMatch(/bill[ _-]?to/i);
    expect(head, 'and the optional Bill To filter on the work order and invoice lists').toMatch(/bill_to_company_id|Bill To filter|filter[^\n]{0,40}bill[ _-]?to/i);
  });

  test('10000871 · Public API cannot set a work order Bill To or read a customer saved default @c10000871', async ({ s }) => {
    const P = await customer(s, nm('BT-S19-11 Payer')), B = await customer(s, nm('BT-S19-11 Branch'), P), O = await customer(s, nm('BT-S19-11 Other'));
    const W = await workOrder(s, B, 'BT-S19-11 Unit'); expect((await view(s, W.id)).bill_to_company_id ?? P).toBe(P);
    let r = await api(s, 'PATCH', `/work-orders/${W.id}`, { bill_to_company_id: O });                                                           // step 1: refused, or accepted without changing it
    r = await api(s, 'GET', `/work-orders/${W.id}`); expect(r.d.bill_to_company_id, 'still the payer').toBe(P); expect(r.d.company_id).toBe(B);   // step 2
    r = await api(s, 'GET', `/customers/${B}`); expect(r.status).toBe(200); expect(r.d.name).toBe(nm('BT-S19-11 Branch'));                       // step 3
    const txt = JSON.stringify(r.j); expect(txt).not.toContain(P); expect(txt).not.toContain(nm('BT-S19-11 Payer'));
  });

  test('10005349 · A work order created through the Public API starts billed to the saved default @c10005349', async ({ s, page }) => {
    const P = await customer(s, nm('BT-S19-12 Payer')), B = await customer(s, nm('BT-S19-12 Branch'), P); const a = await asset(s, B, `BT-S19-12 Unit ${nm('').trim()}`);
    let r = await api(s, 'POST', '/work-orders', { location_id: process.env.BT_WORKPLACE_ID, company_id: B, vehicle_id: a.vehicle_id }); await stepShot(page, 1);       // step 1
    expect(r.status).toBeLessThan(300); const nid = r.d?.id; expect(nid).toBeTruthy();
    r = await api(s, 'GET', `/work-orders/${nid}`); expect(r.d.bill_to_company_id).toBe(P); expect(r.d.company_id).toBe(B); await stepShot(page, 2);                    // step 2
    await openJob(page, nid); await expect(page.locator('body')).toContainText(nm('BT-S19-12 Branch')); await stepShot(page, 3);                                         // step 3
    await expect(woBillTo(page)).toContainText(nm('BT-S19-12 Payer')); await stepShot(page, 4);                                                                           // step 4
  });

  test('10005350 · The Public API accepts a Bill To contact as authorizer and refuses others @c10005350', async ({ s }) => {
    const B = await customer(s, nm('BT-S19-13 Branch')), P = await customer(s, nm('BT-S19-13 Payer')), O = await customer(s, nm('BT-S19-13 Other'));
    const pc = await authorizer(s, P, 'BT-S19-13', 'Payer Contact'); const oc = await authorizer(s, O, 'BT-S19-13', 'Other Contact');
    const W = await workOrder(s, B, 'BT-S19-13 Unit'); await billTo(s, W.id, P);
    let r = await api(s, 'PATCH', `/work-orders/${W.id}`, { authorizer_contact_id: pc }); expect(r.status, 'accepted').toBeLessThan(300);       // step 1
    r = await api(s, 'GET', `/work-orders/${W.id}`); expect(r.d.authorizer_contact_id).toBe(pc);                                                 // step 2
    r = await api(s, 'PATCH', `/work-orders/${W.id}`, { authorizer_contact_id: oc }); expect(r.status, 'refused with an error').toBeGreaterThanOrEqual(400);   // step 3
    r = await api(s, 'GET', `/work-orders/${W.id}`); expect(r.d.authorizer_contact_id).toBe(pc);                                                 // step 4
  });
});
