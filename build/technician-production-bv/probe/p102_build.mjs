// Build number shown in the profile menu; Admin's location.
import { open, T } from './common.mjs'; const k = await open('p102', '/workorders'), { page, step, log, done } = k;
await step('b', async () => { log(await page.evaluate(() => document.querySelector('meta[name=app-version]')?.content)); }); await done();
