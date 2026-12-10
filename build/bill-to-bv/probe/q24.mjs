// 10 Dec 2026 — qb1 (QA site, throwaway test data, Rule 107): do C10005914's own SETUP ("BT-S7-33 Payer" on "BT-S7-33 Term", credit limit $500.00)
// through Edit Customer, then open Credit Terms -> "BT-S7-33 Term" -> Move Customers, pick "Credit Hold", press "Move 1 Customer" to read the
// next window, and CANCEL it (nobody is moved). If anything was moved, the payer is put back on the term and this prints RESTORED.
import { start } from './lib.mjs';
const OUT = 'q24'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 1500);
const items = async () => JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T));
const esc = async () => { for (let i = 0; i < 3; i++) { await page.keyboard.press('Escape').catch(() => {}); await page.waitForTimeout(400); } };
const D = () => page.locator('.q-dialog:visible').last();
const openCustomer = async name => { await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800);
  await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(3500); await page.locator('main tbody tr', { hasText: name }).first().locator('td').first().click({ force: true }); await page.waitForTimeout(4500); };
const card = async () => T(await page.locator('main').innerText()).slice(0, 400);
const setTerm = async (term, limit) => { await openCustomer('BT-S7-33 Payer'); console.log('CARD BEFORE', await card());
  await page.locator('main').getByText('edit_note', { exact: true }).first().click({ force: true }); await page.waitForTimeout(3000);
  const f = D().locator('.q-field').filter({ hasText: /Credit term/i }).first(); await f.click(); await page.waitForTimeout(1200); console.log('TERM OPTIONS', await items());
  await page.locator('.q-menu:visible .q-item').filter({ hasText: new RegExp('^\\s*' + term + '\\s*$') }).first().click(); await page.waitForTimeout(1000);
  const lim = D().locator('.q-field').filter({ hasText: /Credit limit/i }).locator('input').first(); if (await lim.count()) { await lim.fill(String(limit)); }
  await dump('edit-customer-filled'); await D().locator('button').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(3500); console.log('CARD AFTER', await card()); };
// setup already done in the first run (payer on BT-S7-33 Term, $500.00)
await step('move', async () => { await go('/administration/credit-terms'); await page.waitForTimeout(2500); const row = page.locator('main tr', { hasText: 'BT-S7-33 Term' }).first(); console.log('ROW', T(await row.innerText()));
  await row.locator('button').last().click({ force: true }); await page.waitForTimeout(1000); await page.locator('.q-menu:visible').getByText('Move Customers', { exact: true }).first().click({ force: true }); await page.waitForTimeout(2500);
  console.log('WINDOW', await pop()); await dump('move-customers-window');
  await D().locator('.q-field').filter({ hasText: /Move To/i }).first().click(); await page.waitForTimeout(1200); console.log('MOVE TO OPTIONS', await items());
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Credit Hold\s*$/ }).first().click(); await page.waitForTimeout(1500); console.log('PICKED', await pop()); await dump('move-customers-picked');
  const mv = D().locator('button').filter({ hasText: /Move 1 Customer/i }).first(); console.log('MOVE BTN', await mv.count());
  if (await mv.count()) { await mv.click(); await page.waitForTimeout(2500); console.log('NEXT WINDOW', await pop()); await dump('after-move-1-customer');
    const c = page.locator('.q-dialog:visible button').filter({ hasText: /^\s*Cancel\s*$/i }); console.log('CANCEL N', await c.count()); if (await c.count()) { await c.last().click(); await page.waitForTimeout(1500); } await esc(); }
  await go('/administration/credit-terms'); await page.waitForTimeout(2500); console.log('ROW AFTER', T(await page.locator('main tr', { hasText: 'BT-S7-33 Term' }).first().innerText())); });
await step('verify', async () => { await openCustomer('BT-S7-33 Payer'); const c = await card(); console.log('PAYER NOW', c); if (!/BT-S7-33 Term/.test(c)) { await setTerm('BT-S7-33 Term', 500); console.log('RESTORED'); } });
await r.browser?.close?.(); process.exit(0);
