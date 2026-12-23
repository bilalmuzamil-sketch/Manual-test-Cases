// US location (run with LOC='ZZAUTOTEST Ship To US'): which workplace id the screen uses. Read only.
import { start, T } from './lib.mjs'; const { page, step, go, log, done, api } = await start('w95', '/customers');
await step('who', async () => { const r = await api('GET', 'user/workplaces').catch(e => ({ s: 'ERR ' + e.message })); log('WP', r.s, JSON.stringify(r.d || '').slice(0, 200)); log('LS', await page.evaluate(() => Object.entries(localStorage).filter(([k, v]) => /workplace|location/i.test(k + v)).map(([k, v]) => k + '=' + v.slice(0, 160)))); });
await done();
