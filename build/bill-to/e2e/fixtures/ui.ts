// ui.ts — Bill To e2e screen helpers, each one taken from the hand-run steps that passed on the QA site (run62/btui.mjs and s01a/s01b.mjs).
import type { Page, Locator } from 'playwright/test';
import { APP } from './boot.js';
import { call } from './api.js';
import type { Session } from './boot.js';
export const norm = (t: string | null | undefined) => (t || '').replace(/\s+/g, ' ').trim();
export async function openCustomer(page: Page, id: string) { await page.goto(`${APP}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(3500); }
/** Open a work order / part sale page; a job with no lines pops a "New Line" window — closed. */
export async function openJob(page: Page, id: string, partSale = false) {
  await page.goto(`${APP}${partSale ? '/parts/part-sale' : '/workorders'}/${id}`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000);
  for (let i = 0; i < 2; i++) { const d = page.locator('.q-dialog:visible'); if (await d.count()) { await d.locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await page.waitForTimeout(600); } }
}
export const dlg = (page: Page) => page.locator('.q-dialog:visible').last();
export const menuItems = (page: Page) => page.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => (e as HTMLElement).innerText.replace(/\s+/g, ' ').trim()));
export const bitLine = (page: Page) => page.locator('text=Bill Invoices To').first();
export const changeLink = (page: Page) => page.getByText('Change', { exact: true }).first();
export const paysFor = (page: Page) => page.locator('text=/Pays for/').first();
export const counters = (page: Page) => page.locator('text=/^\\s*(Contacts|Assets)\\s*$/');
export const mainText = async (page: Page) => norm(await page.locator('main').innerText().catch(() => ''));
/** The work order / part sale Customer card's "Bill To" field. */
export const woBillTo = (page: Page) => page.locator('label').filter({ hasText: /^\s*Bill To/ }).first();
/** Pick an option in a q-select field (label text), typing first when asked; read back that the field shows it (fails loudly otherwise). */
export async function pick(page: Page, scope: Locator, label: string | RegExp, typed: string | null, option: string | RegExp) {
  const f = scope.locator('label').filter({ hasText: label }).first();
  for (let k = 0; k < 2; k++) {
    await f.click(); await page.waitForTimeout(2000);
    if (typed) { const inp = f.locator('input').first(); if (await inp.count()) { await inp.fill(typed); await page.waitForTimeout(2200); } }
    await page.locator('.q-menu:visible .q-item').filter({ hasText: option }).first().click(); await page.waitForTimeout(1200);
    if (typeof option === 'string' ? (await f.innerText()).includes(option) : option.test(await f.innerText())) return;
  }
  throw new Error(`could not pick ${option} in ${label}: the field reads ${norm(await f.innerText())}`);
}
/** The organization's Counter Sale customer (is_system_default = 1; it may have been renamed). BT_COUNTER_SALE (a name) skips the search. */
export async function counterSale(s: Session): Promise<{ id: string; name: string }> {
  const want = process.env.BT_COUNTER_SALE;
  for (let pg = 1; pg <= 80; pg++) {
    const r = await call(s, `/api/customers?${want ? 'search=' + encodeURIComponent(want) + '&' : ''}pagination%5BrowsPerPage%5D=100&pagination%5Bpage%5D=${pg}`);
    const rows: any[] = r.j?.data?.collection || []; const hit = rows.find((c) => Number(c.is_system_default) === 1 || (want && c.name === want));
    if (hit) return { id: hit.id, name: hit.name }; if (rows.length < 100) break;
  }
  throw new Error('no Counter Sale customer (is_system_default) found — set BT_COUNTER_SALE to its name');
}
/** After "Create Invoice" the app opens "New Customer Payment": choose "Charge Account" (the invoice goes on the payer's account, unpaid)
 *  when offered, otherwise close it. 296727's steps name "Charge Account"; closing it is what the hand runs did elsewhere. */
export async function settleAfterCreateInvoice(page: Page) {
  for (let i = 0; i < 3; i++) {
    const d = page.locator('.q-dialog:visible'); if (!(await d.count())) break;
    const charge = d.last().locator('button', { hasText: /Charge Account/i }).first();
    if (await charge.count()) { await charge.click(); await page.waitForTimeout(3000); continue; }
    await d.last().locator('i, button').filter({ hasText: /^close$/i }).first().click().catch(() => {}); await page.waitForTimeout(1200);
  }
}
