// Read only: a payer's customer page and its "Pays for" counter.
import { start } from './lib.mjs';
const OUT = 'q09'; const { page, dump, step, go, r } = await start(OUT, '/customers');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
const pop = async () => T((await page.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 700);
await step('payer', async () => { await go('/customers'); await page.locator('main').getByText(/^search$/i).first().click({ force: true }).catch(() => {}); await page.waitForTimeout(800); await page.keyboard.type('All City Movers'); await page.waitForTimeout(3000); await dump('search', true);
  await page.locator('main').getByText('All City Movers', { exact: true }).first().click({ force: true }); await page.waitForTimeout(3500); console.log('PAYER URL', page.url()); const t = T(await dump('payer-page', true)); const i = t.toLowerCase().indexOf('pays for'); console.log('PAYS', i >= 0 ? t.slice(i - 100, i + 100) : 'none');
  const pf = page.locator('main').getByText(/^pays for$/i).first(); console.log('PF N', await pf.count()); if (await pf.count()) { await pf.hover({ force: true }); await page.waitForTimeout(1200); console.log('PF TIP', JSON.stringify(await page.locator('.q-tooltip:visible').allInnerTexts())); await pf.click({ force: true }); await page.waitForTimeout(2000); console.log('PF CLICK', await pop()); await dump('pays-for'); } });
await r.browser.close();
