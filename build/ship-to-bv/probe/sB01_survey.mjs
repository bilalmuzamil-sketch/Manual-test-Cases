// Staging, look only: build, ids for making my records, Settings menu, Invoice tab's "Legacy invoice layout", QuickBooks page of this location.
import { sb } from './sB00_lib.mjs'; const k = await sb('sB01'), { step, log, page, build, ids, settings, body, shot, done, dump, btns, T } = k;
await step('build', async () => { log('BUILD', await build()); log(await ids()); });
await step('settings', async () => { await settings(); log('SETTINGS', page.url().replace(/https:\/\/[^/]+/, ''), (await body()).slice(0, 900)); await dump('settings'); });
await done();
