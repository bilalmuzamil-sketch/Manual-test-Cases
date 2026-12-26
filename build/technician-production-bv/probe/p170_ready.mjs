// Look only, before handing the run over: the Invoiced tab at Location D with untouched filters, the way the tests open it.
import { open, T } from './common.mjs'; const k = await open('p170', '/workorders'), { page, step, log, done } = k;
await step('invoiced', async () => { await k.report('Technician Production'); await page.getByText('Invoiced', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(5000); await page.locator('thead tr:visible button, thead tr:visible .q-icon').first().click(); await page.waitForTimeout(2500); log('INVOICED', JSON.stringify((await page.locator('tbody tr:visible').allInnerTexts()).map(T))); await k.shot('invoiced'); log('BUILD', (await page.content()).match(/v\d+\.\d+\.\d+-[0-9a-f]{7}/)?.[0]); });
await done();
