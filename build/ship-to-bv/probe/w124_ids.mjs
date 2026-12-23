// Does the browser's address bar carry the id of MY customer, asset, work order? Read only.
import { start } from './lib.mjs'; const { page, step, log, done } = await start('w124', '/customers'); const U = () => page.url().replace(/https:\/\/[^/]+/, '').replace(/[0-9a-f]{8}-[0-9a-f-]{27}/g, '<id>');
const go = async (q, w) => { await page.locator('[data-test-id="global_search_trigger"]').click(); await page.waitForTimeout(800); await page.keyboard.type(q, { delay: 25 }); await page.waitForTimeout(2800); await page.locator('.q-dialog:visible, .q-menu:visible').getByText(w || q).last().click(); await page.waitForTimeout(3000); };
for (const [n, q] of [['CUSTOMER PAGE', 'Test-SV-13430 Shop A'], ['ASSET PAGE', 'TEST-SV-13430-3'], ['WORK ORDER PAGE', 'S13430-20918']]) await step(n, async () => { await go(q); log(n, U(), page.url().match(/[0-9a-f]{8}-[0-9a-f-]{27}/g)); });
await done();
