// Read only: Edit Customer for customer A and the COD customer (closed without saving), with screenshots.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'b14'; const K = await start(OUT); const { r, page, T, dump, step, dlg, mclick, fld } = K; const REC = JSON.parse(fs.readFileSync('records.json'));
for (const key of ['customerA', 'codCustomer', 'prepaidCustomer']) await step(key, async () => { await page.goto(REC[key].url); await page.waitForTimeout(3500); await mclick(page.locator('main button:visible, main i').filter({ hasText: /^edit_note$/ }).first()); await page.waitForTimeout(2500);
  console.log('READBACK', key, '| term', T((await fld(dlg(), /Credit Terms/i).innerText()).replace('Credit Terms', '').replace('arrow_drop_down', '')), '| limit', await fld(dlg(), /Credit Limit/i).locator('input').inputValue()); await dump(key + '-edit-customer');
  await dlg().locator('button').filter({ hasText: /^close$/ }).first().click(); await page.waitForTimeout(900); const c = page.locator('.q-dialog:visible button').filter({ hasText: /^Close$/ }); if (await c.count()) await c.first().click(); });
await r.browser?.close?.(); process.exit(0);
