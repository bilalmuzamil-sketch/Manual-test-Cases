// Where are Settings and its pages on the new version? The profile menu, then every entry of the Settings menu. Looks only.
import { open, T } from './common.mjs'; const k = await open('p180', '/workorders'), { page, step, log, done } = k;
await step('profile', async () => { await k.profile(); await page.waitForTimeout(800); log('MENU', (await page.locator('.q-menu:visible .q-item, .q-menu:visible button').allInnerTexts()).map(T)); await k.shot('menu'); });
await step('settings', async () => { const s = page.locator('.q-menu:visible').getByText(/settings/i).filter({ visible: true }); log('MATCH', (await s.allInnerTexts()).map(T)); await s.first().click(); await page.waitForTimeout(4000); log('AT', page.url().slice(28), T(await page.locator('body').innerText()).slice(0, 1500)); await k.shot('settings'); });
await done();
