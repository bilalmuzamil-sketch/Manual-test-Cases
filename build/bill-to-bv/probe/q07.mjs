// Read only: WO customer card (Change Customer arrows, Bill To field, Authorizer), customer card edit icon + "Change" beside Bill Invoices To, payer's "Pays for", New Customer window, an invoiced WO's Finance tab (Reverse, email window). Nothing saved.
import { start, A } from './lib.mjs';
const OUT = 'q07'; const { page, dump, step, go, dlg, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const btns = async (sc = 'main') => JSON.stringify([...new Set((await page.locator(`${sc} button:visible, ${sc} [role=button]:visible`).allInnerTexts()).map(T).filter(Boolean))].slice(0, 40));
const tips = async () => JSON.stringify(await page.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts());
const pop = async () => T((await page.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 700);
const close = async () => { for (let i = 0; i < 3; i++) { await page.keyboard.press('Escape').catch(() => {}); await page.waitForTimeout(400); } const c = page.locator('.q-dialog:visible button').filter({ hasText: /^(close|Cancel|CANCEL|Close)$/ }); if (await c.count()) await c.first().click().catch(() => {}); await page.waitForTimeout(400); };
const icon = n => page.locator('main i:visible').filter({ hasText: new RegExp('^' + n + '$') });
await step('wo-card', async () => { await go('/workorders/071381d6-e63b-49a1-818e-3b9c3d2942aa/lines'); await page.waitForTimeout(2000);
  const sw = page.locator('button[aria-label="Change Customer"]').first(); await sw.hover({ force: true }); await page.waitForTimeout(1200); console.log('SWAP TIP', await tips());
  const bt = page.locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /^Bill To$/ }) }).first(); console.log('BT FIELD N', await bt.count());
  const btv = (await bt.count()) ? bt : page.locator('main').getByText(/^This Customer$/).first(); await btv.hover({ force: true }); await page.waitForTimeout(1500); console.log('BT TIP', await tips()); await dump('billto-hover', true);
  await btv.click({ force: true }); await page.waitForTimeout(2000); console.log('BT CLICK', await pop()); await dump('billto-click'); await close();
  const au = page.locator('.q-field').filter({ has: page.locator('.q-field__label', { hasText: /^Authorizer$/ }) }).first(); console.log('AU N', await au.count()); if (await au.count()) { await au.click({ force: true }); await page.waitForTimeout(1500); console.log('AU CLICK', await pop()); await dump('authorizer-click'); await close(); }
  await sw.click({ force: true }); await page.waitForTimeout(2000); console.log('SWAP CLICK', await pop()); console.log('SWAP BTN', await btns('.q-dialog:visible')); await dump('change-customer'); await close(); });
await step('custcard', async () => { await go('/customers/f51d990c-2cbf-41fe-bd97-317696504074/work-orders'); await page.waitForTimeout(1500);
  const ed = page.locator('i:visible').filter({ hasText: /^edit_note$/ }).first(); console.log('EDIT ARIA', await page.locator('button:has(i:text-is("edit_note"))').first().getAttribute('aria-label').catch(()=>null)); await ed.hover({ force: true }); await page.waitForTimeout(1200); console.log('EDIT TIP', await tips());
  
  await page.locator('main').getByText('All City Movers', { exact: true }).first().click({ force: true }); await page.waitForTimeout(3500); console.log('PAYER URL', page.url()); const t = await dump('payer-page', true); const i = t.indexOf('Pays'); console.log('PAYS', i >= 0 ? T(t.slice(i - 40, i + 120)) : 'none');
  const pf = page.locator('main').getByText(/^Pays for$/).first(); if (await pf.count()) { await pf.click(); await page.waitForTimeout(2000); console.log('PAYSFOR CLICK', await pop(), page.url()); await dump('pays-for-click'); await close(); } });
await step('newcust', async () => { await go('/customers'); const b = page.locator('button:visible').filter({ hasText: /New Customer/ }).first(); console.log('NC N', await b.count()); await b.click({ force: true }); await page.waitForTimeout(2500); console.log('NC DLG', await pop()); console.log('NC LABELS', JSON.stringify(await page.locator('.q-dialog:visible .q-field__label').allInnerTexts())); await dump('new-customer');
  const f = page.locator('.q-dialog:visible .q-field').filter({ hasText: /Bill Invoices To/ }).first(); if (await f.count()) { await f.click(); await page.waitForTimeout(1500); console.log('NC BIT OPTS', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).slice(0, 6).map(T))); await page.keyboard.press('Escape'); } await close(); });
if (0) await step('invoiced-wo', async () => { await go('/customers/f51d990c-2cbf-41fe-bd97-317696504074/work-orders'); await page.locator('main').getByText('S12289-19850').first().click(); await page.waitForTimeout(3500); console.log('IWO', page.url());
  await page.locator('.q-tab').filter({ hasText: /Finance/ }).first().click(); await page.waitForTimeout(3000); await dump('invoiced-finance', true); console.log('IFIN BTN', await btns());
  const em = page.locator('main button:visible').filter({ hasText: /^email$/ }).first(); if (await em.count()) { await em.click(); await page.waitForTimeout(2500); console.log('EMAIL DLG', await pop()); await dump('email'); await close(); } });
await r.browser.close();
