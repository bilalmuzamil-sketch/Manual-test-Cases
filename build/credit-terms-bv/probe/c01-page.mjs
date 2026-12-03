// Credit Terms page: menu route, tabs, columns, every row's menu, the New Credit Term window. Nothing saved.
import { start } from './lib.mjs';
const OUT = 'c01'; const { page, dump, step, go, dlg, r } = await start(OUT, '/administration/settings');
await step('settings', async () => { await dump('settings-landing', true); });
await step('menu', async () => { await page.getByText('Credit Terms', { exact: true }).first().click(); await page.waitForTimeout(2500); await dump('credit-terms-active', true); });
await step('headers', async () => { const h = await page.locator('main th, main [role=columnheader]').allInnerTexts(); console.log('HEADERS', JSON.stringify(h)); });
await step('rows', async () => { const rows = page.locator('main tbody tr'); const n = await rows.count(); console.log('ROWS', n);
  for (let i = 0; i < n; i++) { const cells = await rows.nth(i).locator('td').allInnerTexts(); console.log('ROW', i, JSON.stringify(cells)); } });
await step('rowmenus', async () => { const rows = page.locator('main tbody tr'); const n = await rows.count();
  for (let i = 0; i < n; i++) { const b = rows.nth(i).locator('button').last(); await b.click(); await page.waitForTimeout(700);
    const items = await page.locator('.q-menu:visible .q-item').allInnerTexts(); const dis = await page.locator('.q-menu:visible .q-item.disabled, .q-menu:visible .q-item[aria-disabled=true]').allInnerTexts();
    console.log('MENU', i, JSON.stringify(items), 'DISABLED', JSON.stringify(dis)); await page.keyboard.press('Escape'); await page.waitForTimeout(400); } });
await step('topmenu', async () => { await page.getByRole('button', { name: 'More actions' }).first().click(); await dump('top-more-actions'); await page.keyboard.press('Escape'); });
await step('new', async () => { await page.getByRole('button', { name: 'New Credit Term' }).click(); await dump('new-credit-term');
  const lab = await dlg().locator('label, .q-field__label, .q-radio__label, button').allInnerTexts(); console.log('NEWDLG', JSON.stringify(lab)); });
await step('new-day', async () => { const t = await dlg().innerText(); console.log('NEWTEXT', JSON.stringify(t)); await page.keyboard.press('Escape'); await page.waitForTimeout(600); await dump('after-escape'); });
await step('inactive', async () => { await page.locator('main').getByText('Inactive', { exact: true }).first().click(); await page.waitForTimeout(2000); await dump('inactive-tab', true); });
await r.browser.close();
