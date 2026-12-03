// Read-only: top-right menu (Settings), global search for a work order number, vendor page icons, invoice Reverse warning (closed, not confirmed), role rows, a part sale's tabs.
import { start, A } from './lib.mjs';
const OUT = 'c18'; const { page, dump, step, dlg, go, r } = await start(OUT, '/workorders');
await step('usermenu', async () => { await page.locator('header').getByText(/Service Cent|Fleet Center/).first().click(); await page.waitForTimeout(1000); console.log('USERMENU', JSON.stringify(await page.locator('.q-menu:visible').allInnerTexts())); await page.keyboard.press('Escape'); });
await step('search', async () => { await page.locator('header').getByText(/Search customers, work orders/).first().click(); await page.waitForTimeout(800); await page.keyboard.type('S36781-19486'); await page.waitForTimeout(3000); await dump('global-search');
  const hit = page.locator('.q-dialog:visible, .q-menu:visible').getByText('S36781-19486').first(); console.log('SEARCHHIT', await hit.count()); if (await hit.count()) { await hit.click(); await page.waitForTimeout(3000); console.log('SEARCHGO', page.url()); } else await page.keyboard.press('Escape'); });
await step('vendor', async () => { await go('/parts/vendors'); await page.locator('main').getByText('4 Star Truck Repair', { exact: true }).first().click(); await page.waitForTimeout(3000);
  console.log('VENDOR-EDIT-ICONS', JSON.stringify(await page.locator('main i').filter({ hasText: /^(edit|edit_note)$/ }).evaluateAll(es => es.map(e => (e.closest('[class*=card]') || e.parentElement).className.slice(0, 60) + ' | ' + (e.closest('button')?.getAttribute('aria-label') || ''))))); await page.screenshot({ path: 'c18/vendor-page.png' }); });
await step('reverse', async () => { await page.goto(A + '/workorders/59c0c7d7-0780-4d92-88e4-e7e8552f2b2b/finance', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4500);
  await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).nth(1).click(); await page.waitForTimeout(900); await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await page.waitForTimeout(1500);
  await dump('reverse-warning'); console.log('REVBTN', JSON.stringify(await dlg().locator('button').allInnerTexts()));
  const c = dlg().locator('button').filter({ hasText: /^(Cancel|close)$/i }).first(); await c.click(); await page.waitForTimeout(1000); console.log('DIALOGS-AFTER', await page.locator('.q-dialog:visible').count());
  await page.reload(); await page.waitForTimeout(4000); console.log('STILL-INVOICED', JSON.stringify((await page.locator('main').innerText()).match(/Invoice:\s*\S+/))); });
await step('roles', async () => { await go('/administration/roles-permissions'); const rows = page.locator('main tbody tr'); const n = await rows.count();
  for (let i = 0; i < n; i++) { const t = (await rows.nth(i).innerText()).split('\n').filter(Boolean); console.log('ROLE', JSON.stringify(t[0]), JSON.stringify(await rows.nth(i).locator('i').allInnerTexts())); } });
await step('partsale', async () => { await go('/parts/part-sales'); await page.locator('main tbody tr').first().locator('td').nth(1).click(); await page.waitForTimeout(3000); console.log('PSTABS', JSON.stringify(await page.locator('.q-tab').allInnerTexts()), page.url()); });
await r.browser.close();
