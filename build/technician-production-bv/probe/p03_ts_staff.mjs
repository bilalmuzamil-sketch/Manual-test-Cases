// Set-up screens, looks only: Timesheet Activities (list + record edit window, closed without saving), Settings > Staff (list, add window, row menu), profile menu.
import { start, T } from '../../ship-to-bv/probe/lib.mjs';
const k = await start('p03', '/workorders'), { page, dump, step, log, done } = k, shot = n => page.screenshot({ path: `${k.OUT}/${n}.png` });
await page.setViewportSize({ width: 1700, height: 1000 });
const hdr = page.locator('header, .q-header'), pop = async () => (await page.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).map(T).map(s => s.slice(0, 1500));
const fields = () => page.locator('.q-dialog:visible .q-field__label, .q-dialog:visible .q-checkbox, .q-dialog:visible .q-toggle, .q-dialog:visible button').evaluateAll(a => a.map(x => x.className.split(' ')[0].slice(0, 12) + ':' + (x.innerText || x.getAttribute('aria-label') || '').replace(/\s+/g, ' ').slice(0, 40)));
await step('ts', async () => { await hdr.getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(1200); await page.getByText('Timesheet Activities', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(5000); log('URL', page.url().slice(20)); log('HEAD', (await page.locator('th:visible').allInnerTexts()).map(T)); log('ROW', T(await page.locator('tbody tr:visible').first().innerText())); await dump('ts');
  log('ROWBTN', await page.locator('tbody tr:visible').first().locator('button, a, .q-icon').evaluateAll(a => a.map(x => (x.innerText || '') + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')))); });
await step('tsedit', async () => { const c = page.locator('tbody tr:visible').first(); await c.locator('td').nth(1).click(); await page.waitForTimeout(1500); log('EDIT', await pop()); log('FIELDS', await fields()); await shot('ts-edit'); await page.keyboard.press('Escape'); });
await step('profile', async () => { await hdr.getByText('AS', { exact: true }).first().click(); await page.waitForTimeout(900); log('PROFILE', await pop()); await page.keyboard.press('Escape'); });
await step('settings', async () => { log('HDR', await hdr.locator('button, a').evaluateAll(a => a.map(x => (x.innerText || '').replace(/\s+/g, ' ').slice(0, 20) + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.getAttribute('data-test-id') || '')))); });
await done();
