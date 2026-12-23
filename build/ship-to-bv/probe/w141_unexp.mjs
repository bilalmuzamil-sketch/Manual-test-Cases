// Read only: Reports → QB Unexported: which kinds of errors are listed (messages only, names left out), and the columns.
import { start, T } from './lib.mjs'; import fs from 'fs'; const { page, step, log, done, dump, OUT } = await start('w141', '/customers');
page.on('response', async r => { if (/unexported/i.test(r.url())) { const s = await r.text().catch(() => ''); fs.writeFileSync(OUT + '/unexp.json', s); log('REQ', r.request().method(), r.status(), r.url().replace(/https:\/\/[^/]+/, '').slice(0, 200), s.length); } });
await step('rep', async () => { await page.locator('header, .q-header').getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(2500); await page.getByText('QB Unexported', { exact: true }).last().click(); await page.waitForTimeout(6000); log('URL', page.url().replace(/.*shopview.com/, '')); log('HEAD', await page.locator('thead').allInnerTexts()); await dump('rep'); });
await done();
