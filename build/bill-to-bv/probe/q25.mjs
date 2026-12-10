// 10 Dec 2026 — qb1, C10001739's steps 1-7 on its own test payer: Edit Customer -> Delete -> Confirmation "Delete" -> (the window that stops it)
// "Remove As Default Bill To" -> read the "Remove as default Bill To" window -> Cancel -> Cancel. GUARD: Delete is pressed only if the card
// shows the payer pays for other customers (otherwise the app would really delete it). Nothing is removed or deleted.
import { start } from './lib.mjs';
const OUT = 'q25'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 1800);
const NAME = 'BT-S12-10NorthernPlainsHeavyTruckandTrailerRepairServicesWest';
const btn = (re) => page.locator('.q-dialog:visible button').filter({ hasText: re }).last();
await step('remove-default', async () => { await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800);
  await page.locator('main input:visible').first().fill(NAME); await page.waitForTimeout(3500); await page.locator('main tbody tr', { hasText: NAME }).first().locator('td').first().click({ force: true }); await page.waitForTimeout(4500);
  const card = T(await page.locator('main').innerText()); console.log('CARD', card.slice(0, 500)); const m = card.match(/Pays for\s*(\d+)/i); console.log('PAYS FOR', m ? m[1] : null);
  if (!m || +m[1] < 1) { console.log('GUARD STOP: payer pays for nobody, Delete NOT pressed'); return; }
  await page.locator('main').getByText('edit_note', { exact: true }).first().click({ force: true }); await page.waitForTimeout(3000);
  const ed = page.locator('.q-dialog:visible').filter({ hasText: 'Edit Customer' }); await page.locator('.q-dialog:visible .q-inner-loading').first().waitFor({ state: 'hidden', timeout: 40000 }).catch(() => {});
  await ed.locator('button').filter({ hasText: /^\s*delete\s*$/i }).first().click(); await page.waitForTimeout(2500);
  const conf = page.locator('.q-dialog:visible').filter({ hasText: /Confirmation|Are you sure/ }).filter({ hasNotText: 'Edit Customer' }).last(); console.log('CONFIRMATION', T(await conf.innerText())); await dump('confirmation');
  await conf.locator('button').filter({ hasText: /^\s*delete\s*$/i }).last().click(); await page.waitForTimeout(3500);
  console.log('STOP WINDOW', T((await page.locator('.q-dialog:visible').allInnerTexts()).filter(x => !/Edit Customer/.test(x)).join(' | '))); await dump('delete-customer-window', false);
  const rm = btn(/Remove As Default Bill To/i); console.log('REMOVE BTN', await rm.count()); if (await rm.count()) { await rm.click(); await page.waitForTimeout(2500); console.log('REMOVE WINDOW', T((await page.locator('.q-dialog:visible').allInnerTexts()).filter(x => /Remove as default/i.test(x) && !/Edit Customer/.test(x)).join(' | '))); await dump('remove-default-window');
    await page.locator('.q-dialog:visible').filter({ hasText: /Remove as default Bill To/i }).last().locator('button').filter({ hasText: /^\s*Cancel\s*$/i }).last().click(); await page.waitForTimeout(1500); }
  for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { const c = page.locator('.q-dialog:visible button').filter({ hasText: /^\s*Cancel\s*$/i }); if (await c.count()) await c.last().click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(1200); }
  await go('/customers'); await page.locator('main').getByText(/^\s*Search\s*$/).first().click(); await page.waitForTimeout(800); await page.locator('main input:visible').first().fill('BT-S12-10'); await page.waitForTimeout(3500);
  console.log('AFTER', JSON.stringify((await page.locator('main tbody tr').allInnerTexts()).map(x => T(x).slice(0, 60)))); });
await r.browser?.close?.(); process.exit(0);
