// Set-up check for C10005595: does New Customer let a customer be saved with Country cleared on this site? Creates one record of MINE. Also the "Create API Key" window (cancelled).
import { start, T } from './lib.mjs'; const { page, step, log, done, dump } = await start('w127', '/customers');
page.on('request', q => { if (q.method() === 'POST' && /compan/.test(q.url())) log('SENT', (q.postData() || '').slice(0, 500)); }); page.on('response', r => { if (r.request().method() === 'POST' && /compan/.test(r.url())) log('GOT', r.status()); });
await step('new', async () => { await page.getByRole('button', { name: /New Customer/i }).first().click(); await page.waitForTimeout(2000); const d = page.locator('.q-dialog').last(); log('BOXES', await d.locator('input:visible').evaluateAll(e => e.map(x => [x.getAttribute('aria-label') || x.placeholder || x.closest('.q-field')?.innerText?.split('\n')[0], x.value]))); await dump('new'); });
await done();
