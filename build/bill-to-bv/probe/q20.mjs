// Read only: the ShopHub switcher at the top left (is AccountingHub reachable on qb1?).
import { start } from './lib.mjs';
const OUT = 'q20'; const { page, dump, step, go, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
await step('hub', async () => { await page.locator('header').getByText(/ShopHub/).first().click({ force: true }); await page.waitForTimeout(1500); console.log('HUB MENU', T((await page.locator('.q-menu:visible').allInnerTexts()).join('|'))); await dump('hub-menu');
  const a = page.locator('.q-menu:visible').getByText('AccountingHub', { exact: true }).first(); console.log('A N', await a.count()); if (await a.count()) { await a.click({ force: true }); await page.waitForTimeout(4000); console.log('ACC URL', page.url()); const t = await dump('accountinghub', true); console.log('ACC', T(t).slice(0, 600)); } });
await r.browser.close();
