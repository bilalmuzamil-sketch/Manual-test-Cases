// Which build is the QA site on right now?
import { open } from './common.mjs'; const k = await open('p126', '/workorders'), { page, step, log, done } = k;
await step('build', async () => { const h = await page.content(); log('MARK', [...new Set(h.match(/v?\d+\.\d+\.\d+-[0-9a-f]{7,10}/g) || [])].join(' ')); await page.locator('body').innerText().then(t => log('BODY', (t.match(/v\d+\.\d+\.\d+\S*/g) || []).join(' '))); log('JS', await page.evaluate(() => [...document.scripts].map(s => s.src).filter(Boolean).slice(0, 4).join(' '))); });
await done();
