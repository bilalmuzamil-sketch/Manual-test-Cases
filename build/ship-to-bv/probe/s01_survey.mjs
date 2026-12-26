// Staging, look only: build, locations (name, country, time zone, tax), own user. BR=staging.
import { start } from './lib.mjs'; const k = await start('s01', '/customers'), { page, log, step, done, api } = k;
await step('look', async () => { log('BUILD', (await page.content()).match(/v\d+\.\d+\.\d+-[0-9a-f]{7}/)?.[0]); const w = await api('GET', 'workplaces?limit=100'), c = w.d.collection || w.d; for (const x of c) log(x.name, '|', x.id, '|', x.timezone, '|', JSON.stringify(x).match(/"country[^,]*,/g)?.join(' '), '|', JSON.stringify(x).match(/"[^"]*tax[^"]*":[^,}]*/g)?.join(' ')); const t = await api('GET', 'taxes'); log('TAXES', JSON.stringify((t.d.collection || t.d).map(x => [x.name, x.rates?.map(r => r.percentage), x.is_default])).slice(0, 1500)); });
await done();
