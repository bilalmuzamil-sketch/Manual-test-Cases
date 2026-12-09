// Read only: where the user menu's "Customer Portal" goes; the Reverse window (opened, then cancelled — nothing reversed).
import { start } from './lib.mjs';
const OUT = 'q11'; const { page, dump, step, go, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
await step('portal', async () => { await page.locator('header').getByText(/Fort Worth Fleet Center/).last().click({ force: true }); await page.waitForTimeout(1200);
  const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/ }).first(); console.log('HREF', await it.getAttribute('href'), await it.evaluate(e => e.closest('a')?.href || null));
  const [np] = await Promise.all([page.context().waitForEvent('page', { timeout: 15000 }).catch(() => null), it.click({ force: true })]);
  if (np) { await np.waitForLoadState('domcontentloaded').catch(() => {}); await np.waitForTimeout(6000); console.log('PORTAL URL', np.url()); await np.screenshot({ path: OUT + '/portal.png' }); console.log('PORTAL TXT', T(await np.locator('body').innerText().catch(() => '')).slice(0, 400)); } else console.log('NO NEW TAB', page.url()); });
await step('reverse', async () => { await go('/workorders/1c29140b-3bff-4dc3-a30f-41e83d6815ec/finance'); await page.waitForTimeout(2500); await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).last().click({ force: true }); await page.waitForTimeout(1000);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Reverse/ }).first().click({ force: true }); await page.waitForTimeout(2500); const t = T((await page.locator('.q-dialog:visible').allInnerTexts()).join(' | ')); console.log('REVERSE DLG', t.slice(0, 600)); await dump('reverse-window');
  const c = page.locator('.q-dialog:visible button').filter({ hasText: /^(cancel|close)$/i }); console.log('CANCEL', await c.count()); if (await c.count()) await c.last().click({ force: true }); else await page.keyboard.press('Escape'); await page.waitForTimeout(1500); await go('/workorders/1c29140b-3bff-4dc3-a30f-41e83d6815ec/finance'); console.log('STILL', T(await page.locator('main').innerText()).slice(0, 200)); });
await r.browser.close();
