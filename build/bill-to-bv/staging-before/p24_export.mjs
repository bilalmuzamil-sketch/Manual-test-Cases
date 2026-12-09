// QA lead 9 Dec 2026: "You must do everything yourself" — press Export once on the QB Unexported row of BT-REL-11's invoice (S2-43583), then read the row back.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p24'; const K = await start(OUT, '/reports'); const { page, T, dump, step, go, mclick, location, r } = K; const R = {};
const openRow = async () => { await go('/reports'); await mclick(page.locator('.nav-left-section').getByText('QB Unexported', { exact: true }).first()); await page.waitForTimeout(7000);
  return page.locator('main tbody tr').filter({ hasText: 'S2-43583' }); };
await step('export', async () => { const row = await openRow(); R.before = (await row.allInnerTexts()).map(T); console.log('BEFORE', JSON.stringify(R.before)); await dump('before', true);
  if (!(await row.count())) { console.log('NO ROW'); return; }
  await row.first().locator('button').filter({ hasText: /^Export$/ }).first().click(); await page.waitForTimeout(3000); console.log('AFTER CLICK', T((await page.locator('.q-dialog:visible, .q-notification').allInnerTexts()).join('|')).slice(0, 400)); await dump('after-click', true);
  const ok = page.locator('.q-dialog:visible button').filter({ hasText: /^(Export|Ok|Confirm|Yes)$/i }); if (await ok.count()) { await ok.last().click(); await page.waitForTimeout(4000); console.log('CONFIRMED', T((await page.locator('.q-notification').allInnerTexts()).join('|'))); }
  await page.waitForTimeout(15000); const row2 = await openRow(); R.after = (await row2.allInnerTexts()).map(T); console.log('AFTER', JSON.stringify(R.after)); await dump('after', true); });
fs.writeFileSync('records-p24.json', JSON.stringify(R, null, 1)); console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
