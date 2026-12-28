// Read only: the two organization-wide switches and the No Charge categories on the site.
import { v43 } from './v43lib.mjs'; const k = await v43('v43-00'), { page, log, done, step, build, shot, settings, tab, body, api, m } = k; await build();
await step('wo', async () => { await settings('Settings'); await tab('Work Orders'); log('ids', await page.locator('[data-test-id*=internal]').evaluateAll(a => a.map(x => x.dataset.testId + '=' + (x.getAttribute('aria-checked') ?? x.querySelector('[aria-checked]')?.getAttribute('aria-checked'))))); await shot('wo'); });
await step('inv', async () => { await tab('Invoice'); log('legacy', await page.locator('.q-toggle:visible').evaluateAll(a => a.map(x => (x.dataset.testId || x.closest('[data-test-id]')?.dataset.testId) + '=' + x.getAttribute('aria-checked')))); await shot('inv'); });
await step('cat', async () => { await settings('Internal Work Orders'); log(await body(1200)); await shot('cat'); });
await done();
