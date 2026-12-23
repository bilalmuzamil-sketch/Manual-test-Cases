// What the site offers for a part on MY work order (f77d5eb8…): part request forms and statuses via the app's own requests.
import { start, T, TAG } from './lib.mjs'; import fs from 'fs';
const { page, dump, step, go, dlg, pop, vals, fld, log, done, OUT, api } = await start('w25', '/customers'); const id = fs.readFileSync(process.env.OUT + '/w23/wo.id', 'utf8');
await step('wo', async () => { const l = await api('GET', `work-orders/lines/${id}`); log('LINES', l.s, JSON.stringify(l.d).slice(0, 300)); await go('/workorders/' + id + '/parts', 3500); log((await dump('parts-tab')).slice(560, 1500)); log(await page.locator('button:visible').evaluateAll(e => e.map(x => (x.innerText || '').trim().slice(0, 30) + '|' + (x.getAttribute('data-test-id') || '')))); });
await step('lines', async () => { await page.locator('.q-tab, a').filter({ hasText: /^Lines/ }).first().click(); await page.waitForTimeout(2500); log(await page.locator('button:visible, [role=button]:visible').evaluateAll(e => e.map(x => (x.innerText || '').trim().slice(0, 30) + '|' + (x.getAttribute('data-test-id') || '')).slice(6))); await dump('lines'); });
await done();
