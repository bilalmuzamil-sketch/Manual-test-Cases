// Read only: "Add Deposit" window on an estimate's Finance tab (closed without saving); customer Work Orders tab Status options.
import { start } from './lib.mjs';
const OUT = 'q21'; const { page, dump, step, go, r } = await start(OUT, '/workorders');
const T = s => (s || '').replace(/\s+/g, ' ').trim();
await step('deposit', async () => { await go('/workorders/071381d6-e63b-49a1-818e-3b9c3d2942aa/finance'); await page.waitForTimeout(2500); await page.locator('main button:visible').filter({ hasText: /^add deposit$/i }).first().click({ force: true }); await page.waitForTimeout(2500);
  console.log('DEP', T((await page.locator('.q-dialog:visible').allInnerTexts()).join('|')).slice(0, 700)); console.log('DEP LABELS', JSON.stringify(await page.locator('.q-dialog:visible .q-field__label').allInnerTexts())); await dump('add-deposit'); for (let i = 0; i < 3; i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(400); } });
await step('status', async () => { await go('/customers/f51d990c-2cbf-41fe-bd97-317696504074/work-orders'); await page.waitForTimeout(2500); await page.locator('main').getByText(/^Status$/).first().click({ force: true }); await page.waitForTimeout(1500); console.log('STATUS OPTS', T((await page.locator('.q-menu:visible').allInnerTexts()).join('|'))); await dump('status-options'); });
await r.browser.close();
