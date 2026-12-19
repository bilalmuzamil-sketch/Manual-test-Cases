// restore.spec.ts — 19 Dec 2026, Bill To FINAL PASS: put back the starting state the FIRST Staging pass (16–17 Dec) used up, so the release-day
// checks can run again (Rule 107: test data on Staging may be changed and restored; Rule 157: unblock before asking). Run from build/bill-to/e2e:
//   TZ=America/Edmonton BT_APP=… BT_WORKPLACE="Staging Heavy Duty" BT_SSO=… npx playwright test --config ../stg/relday/relday.config.ts restore.spec.ts
// Each test records what it did to /tmp/claude-0/final-relday-pics/restore/<tag>/ (facts.json + pictures). Nothing here is a test case of its own.
//  r296847 — work order S2-43591 (invoiced in the first pass) → reverse its invoice so it is Complete and not invoiced again (the test's start state).
//  r396671 — work order S2-43599: the first pass changed its contact to "BT-REL-13 Contact 2" → change it back to "BT-REL-13 Contact 1" (same window).
//  p296851 — credit CM2-4817 (first pass, on S2-43575 for BT-REL-3) → READ ONLY: open it, picture it, list its menu, so a removal route can be judged.
//  p309188 — list work orders found by "BT-REL" with status, customer, total and balance, to find an unpaid invoice made before the release (16 Dec).
import { test } from '../../e2e/fixtures/test.js';
import { call, view, reverseInvoice } from '../../e2e/fixtures/api.js';
import { openCustomer, dlg, menuItems, norm } from '../../e2e/fixtures/ui.js';
import { openFinance } from '../../e2e/fixtures/pdf.js';
import fs from 'fs';
import type { Page } from 'playwright/test';

const OUT = (process.env.RD_OUT || '/tmp/claude-0/final-relday-pics/') + 'restore/';
const facts: Record<string, any> = {};
function F(tag: string, k: string, v: unknown) { (facts[tag] ||= {})[k] = v; fs.mkdirSync(OUT + tag, { recursive: true }); fs.writeFileSync(`${OUT}${tag}/facts.json`, JSON.stringify(facts[tag], null, 1)); console.log('FACT', tag, k, JSON.stringify(v).slice(0, 400)); }
async function shot(page: Page, tag: string, name: string) { fs.mkdirSync(OUT + tag, { recursive: true }); await page.screenshot({ path: `${OUT}${tag}/${name}.png`, timeout: 15000 }).catch(() => {}); }
async function woRows(s: any, q: string) { const r = await call(s, `/api/work-orders?search=${encodeURIComponent(q)}&pagination%5BrowsPerPage%5D=50`); return (r.j?.data?.work_orders || r.j?.data?.collection || []) as any[]; }
async function woId(s: any, num: string) { const rows = await woRows(s, num.split('-')[1]); return rows.find((w) => w.number === num || w.work_order_number === num)?.id; }
const changeBtn = (page: Page) => page.locator('[data-test-id=customer_card_change_action]').first();

test('r296847 · reverse the invoice of S2-43591 so it is Complete and not invoiced @restore', async ({ s, page }) => {
  const T = 'r296847'; const id = await woId(s, 'S2-43591'); F(T, 'id', id); if (!id) return;
  const v = await view(s, id); F(T, 'before', { status: v.status, invoiced: v.is_invoice_created, keys: Object.keys(v).filter((k) => /invoice/i.test(k)) });
  let inv = v.invoice_id || v.invoice?.id || (Array.isArray(v.invoices) ? v.invoices[0]?.id : null);
  if (!inv) { const r = await call(s, `/api/invoices?search=43591&pagination%5BrowsPerPage%5D=10`); const rows: any[] = r.j?.data?.invoices || r.j?.data?.collection || []; F(T, 'invoiceSearch', rows.map((x) => ({ id: x.id, number: x.number || x.invoice_number, status: x.status }))); inv = rows.find((x) => /43591/.test(String(x.number || x.invoice_number)))?.id; }
  F(T, 'invoiceId', inv || null); if (!inv) return;
  await reverseInvoice(s, inv); const v2 = await view(s, id); F(T, 'after', { status: v2.status, invoiced: v2.is_invoice_created });
  await openFinance(page, id); await page.waitForTimeout(2000); await shot(page, T, 'after-finance');
});

test('r396671 · set the contact of S2-43599 back to BT-REL-13 Contact 1 @restore', async ({ s, page }) => {
  const T = 'r396671'; const id = await woId(s, 'S2-43599'); F(T, 'id', id); if (!id) return;
  const v = await view(s, id); F(T, 'before', { contact: v.customer_name || v.contact_name, customer: v.company_name });
  await openFinance(page, id); await page.waitForTimeout(2000);
  await page.locator('text=Test-SV-12289 BT-REL-13 Solo').first().hover().catch(() => {}); await page.waitForTimeout(900);
  await changeBtn(page).click(); await page.waitForTimeout(2500); const d = dlg(page); await shot(page, T, 'change-window');
  const cf = d.locator('label').filter({ hasText: /Contact/ }).first(); await cf.click(); await page.waitForTimeout(2000);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-REL-13 Contact 1' }).first().click(); await page.waitForTimeout(1500);
  F(T, 'picked', norm(await cf.innerText().catch(() => ''))); await shot(page, T, 'contact-1-picked');
  await d.getByRole('button', { name: /update customer|save|confirm/i }).last().click(); await page.waitForTimeout(3000);
  for (let i = 0; i < 2; i++) { const c = page.locator('.q-dialog:visible').filter({ hasText: /Confirm|sure|Continue/i }); if (await c.count()) { await c.locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Update)\s*$/ }).last().click().catch(() => {}); await page.waitForTimeout(3000); } }
  const v2 = await view(s, id); F(T, 'after', { contact: v2.customer_name || v2.contact_name, customer: v2.company_name }); await shot(page, T, 'after');
});

test('p296851 · look at credit CM2-4817 and its menu (read only) @restore', async ({ s, page }) => {
  const T = 'p296851'; const r = await call(s, `/api/credit-memos/list?search=4817&pagination%5BrowsPerPage%5D=10`);
  const rows: any[] = r.j?.data?.credit_memos || r.j?.data?.collection || r.j?.data || []; F(T, 'list', (Array.isArray(rows) ? rows : []).map((x) => ({ id: x.id, number: x.number, status: x.status, amount: x.total || x.amount, customer: x.company_name })).slice(0, 5));
  const id = await woId(s, 'S2-43575'); F(T, 'wo', id); if (!id) return;
  await openFinance(page, id); await page.waitForTimeout(2500); await shot(page, T, 'finance');
  const row = page.locator('main').getByText(/CM2-4817/).first(); F(T, 'creditShown', await row.count());
  if (await row.count()) { await row.click().catch(() => {}); await page.waitForTimeout(3500); F(T, 'url', page.url()); await shot(page, T, 'credit-page');
    const more = page.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last(); if (await more.count()) { await more.click().catch(() => {}); await page.waitForTimeout(1500); F(T, 'menu', await menuItems(page)); await shot(page, T, 'credit-menu'); await page.keyboard.press('Escape'); } }
});

test('p309188 · list BT-REL work orders to find an unpaid invoice from before the release (read only) @restore', async ({ s }) => {
  const T = 'p309188'; const rows = await woRows(s, 'BT-REL');
  F(T, 'rows', rows.map((w) => ({ number: w.number || w.work_order_number, status: w.status, customer: w.company_name || w.customer?.name, total: w.total, balance: w.balance ?? w.amount_due, created: w.created_at, invoiced: w.is_invoice_created })));
});
