// First look at the Technician Production report on sv13755: menu, title, tabs, chips, columns, export, row, line details. Looks only.
import { start, T } from '../../ship-to-bv/probe/lib.mjs';
const k = await start('p01', '/workorders'), { page, dump, step, log, done } = k, shot = n => page.screenshot({ path: `${k.OUT}/${n}.png` });
await page.setViewportSize({ width: 1700, height: 1000 });
log('BUILD', await page.evaluate(() => document.documentElement.outerHTML.match(/v\d+\.\d+\.\d+-[0-9a-f]{7}/)?.[0] || ''));
const pops = () => page.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts();
await step('menu', async () => { await page.locator('header, .q-header').getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(1500); log('MENU', (await pops()).map(T)); await shot('menu'); });
await step('open', async () => { await page.getByText('Technician Production', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(6000); log('URL', page.url().replace(/https:\/\/[^/]+/, '')); log('TAB TITLE', await page.title()); log('BODY', (await dump('open')).slice(0, 2500)); log('HEADERS', (await page.locator('th:visible').allInnerTexts()).map(T)); });
await step('info', async () => { const i = page.locator('main .q-icon:visible, .q-page .q-icon:visible'); log('ICONS', (await i.evaluateAll(a => a.slice(0, 30).map(x => x.textContent + '|' + (x.getAttribute('aria-label') || '') + '|' + (x.closest('button')?.getAttribute('aria-label') || '')))).join(' ; ')); const f = page.locator('.q-page .q-icon:visible').filter({ hasText: /^info/ }).first(); await f.hover(); await page.waitForTimeout(1200); log('TIP', (await page.locator('.q-tooltip:visible').allInnerTexts()).map(T)); await page.mouse.move(5, 900); });
const chips = await page.locator('.q-page .q-chip:visible, .q-page [data-test-id*=filter]:visible, .q-page button:visible').evaluateAll(a => a.map(x => [x.tagName, x.getAttribute('data-test-id'), x.getAttribute('aria-label'), x.innerText.replace(/\s+/g, ' ').slice(0, 60)])); log('BUTTONS', chips);
await done();
