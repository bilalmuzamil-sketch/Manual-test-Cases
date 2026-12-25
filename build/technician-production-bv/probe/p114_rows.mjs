// C10006378, look only: which calls does the report make, and with how many rows does every location over all years answer? No export is clicked.
import { open, T } from './common.mjs'; const k = await open('p114', '/workorders'), { page, step, log, done } = k; const U = new Set(); page.on('request', r => { if (/technician-pay|technician-production/.test(r.url()) && /api/.test(r.url())) U.add(r.method() + ' ' + r.url().split('/api/')[1]); });
await step('open', async () => { await k.hdr.getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(2500); await page.getByText('Technician Production', { exact: true }).filter({ visible: true }).first().click(); await page.waitForTimeout(5000); log('CALLS', [...U].map(u => u.slice(0, 600))); });
await done();
