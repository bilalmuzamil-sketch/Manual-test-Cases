// The "Create API Key" window: what it asks (nothing created).
import { start, T } from './lib.mjs'; const { page, step, log, done } = await start('w128', '/customers');
await step('k', async () => { await page.locator('header, .q-header').getByText('AS', { exact: true }).last().click(); await page.waitForTimeout(700); await page.locator('.q-menu:visible').getByText('Settings', { exact: true }).click(); await page.waitForTimeout(2000); await page.getByText('Open API', { exact: true }).last().click(); await page.waitForTimeout(2000); await page.getByText('Create API Key', { exact: true }).first().click(); await page.waitForTimeout(1500); log('KEY WINDOW', T(await page.locator('.q-dialog').last().innerText()).slice(0, 700)); });
await done();
