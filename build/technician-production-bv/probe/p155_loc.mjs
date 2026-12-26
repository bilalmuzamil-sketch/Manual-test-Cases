// Look only: the report opened on screen at the signed-in location; what it asks for and what it shows.
import { open } from './common.mjs'; const k = await open('p155', '/reports/technician-production'), { page, step, log, done } = k; page.on('request', r => { if (/technician-pay/.test(r.url())) log('ASK', r.method(), r.url().replace(/^https:\/\/[^/]+/, '').slice(0, 330), (r.postData() || '').slice(0, 200)); });
await step('see', async () => { await page.reload(); await page.waitForTimeout(9000); const t = (await page.locator('.q-page-container').innerText()).replace(/\s+/g, ' '); log('PAGE', t.slice(0, 700)); await k.shot('loc'); });
await done();
