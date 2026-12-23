// New maintenance schedule page: labels only.
import { start, T } from './lib.mjs'; const { page, dump, step, go, dlg, pop, vals, log, done } = await start('w65', '/customers');
await step('m', async () => { await go('/administration/maintenance-schedules', 2500); await page.locator('[data-test-id="button_maintenance_schedules_empty_new"]').click(); await page.waitForTimeout(3500); log((await dump('new')).slice(400, 2200)); log(await page.locator('button:visible').evaluateAll(e => e.map(x => (x.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 34) + '|' + (x.getAttribute('data-test-id') || '')).slice(2))); });
await done();
