// VIEW ONLY: Settings menu, Taxes screen, New Tax and Edit Tax windows, and the settings tab that holds the document design.
import { start, T } from './lib.mjs';
const { page, dump, step, go, dlg, pop, vals, fld, log, done } = await start('w03', '/customers');
await step('menu', async () => { await page.locator('header, .q-header').getByText('AS', { exact: true }).first().click(); await page.waitForTimeout(900); log('USER MENU', await pop(500)); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(3000); log('SETTINGS', page.url(), (await dump('settings')).slice(150, 1800)); });
await step('taxes', async () => { await page.locator('body').getByText('Taxes', { exact: true }).first().click(); await page.waitForTimeout(2500); log('TAXES', page.url(), (await dump('taxes')).slice(150, 1800)); });
await step('new-tax', async () => { await page.locator('main button:visible').filter({ hasText: /tax/i }).first().click(); await page.waitForTimeout(1300); log('NEW TAX', await pop(900), await vals('.q-dialog')); await dump('new-tax'); await dlg().locator('button[aria-label*="lose"], button').filter({ hasText: /close/i }).first().click(); await page.waitForTimeout(700); });
await step('edit-tax', async () => { await page.locator('main tbody tr').first().locator('td').first().click(); await page.waitForTimeout(1500); log('EDIT TAX', await pop(900), await vals('.q-dialog')); await dump('edit-tax'); });
await done();
