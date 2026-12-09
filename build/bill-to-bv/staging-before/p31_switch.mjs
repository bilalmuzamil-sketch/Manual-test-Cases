// Read only except the shared Admin's current location, which is switched to "QB Location" through the screen and back to 9919 at the end.
// Lists QB Location's work orders and its QB Unexported rows (to find already-sent invoices to match in CAN Staging).
import { boot2 } from '/home/user/Manual-test-Cases/build/testing-tools/staging-boot2.mjs';
import fs from 'fs';
const r = await boot2('admin', { route: '/workorders' }); const page = r.page; const T = s => (s || '').replace(/\s+/g, ' ').trim(); fs.mkdirSync('p31', { recursive: true });
const hdr = async () => T(await page.locator('header').innerText()).slice(-60);
const switchTo = async name => { await page.locator('header').getByText(/ - \d+|Location|Center/).last().click({ force: true }); await page.waitForTimeout(1500);
  const cl = page.locator('.q-menu:visible').getByText(/Change Location/i).first(); console.log('MENU', T((await page.locator('.q-menu:visible').allInnerTexts()).join('|')).slice(0, 300));
  const cur = page.locator('.q-menu:visible').getByText(/^(Staging Heavy Duty - 9919|QB Location)$/).first(); console.log('CUR N', await cur.count()); await cur.click({ force: true }).catch(e => console.log('CUR CLICK', e.message.slice(0, 80))); await page.waitForTimeout(2500);
  console.log('AFTER CUR', T((await page.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts()).join('|')).slice(0, 600));

  console.log('DLG', T((await page.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts()).join('|')).slice(0, 400));
  const opt = page.locator('.q-menu:visible .q-item').filter({ hasText: new RegExp('^\\s*(check)?\\s*' + name.replace(/[-]/g, '\\-') + '\\s*$') }).first(); console.log('OPT N', await opt.count()); if (await opt.count()) { await opt.click({ force: true }); await page.waitForTimeout(8000); }
  const ok = page.locator('.q-dialog:visible button').filter({ hasText: /^(Change|Switch|Confirm|Ok|Save)$/i }); if (await ok.count()) { await ok.first().click(); await page.waitForTimeout(6000); }
  console.log('NOW', await hdr()); };
await switchTo('QB Location');
if (/QB Location/.test(await hdr())) {
  await page.goto('https://app.staging.shopview.com/workorders?tab=work_orders', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
  const all = T(await page.locator('main').innerText()); fs.writeFileSync('p31/wo-list.txt', all.slice(0, 8000)); await page.screenshot({ path: 'p31/wo-list.png' });
  console.log('QBLOC NUMBERS', JSON.stringify([...new Set(all.match(/\b[SP][A-Z0-9]+-\d+\b/g) || [])].slice(0, 30)));
  await page.goto('https://app.staging.shopview.com/reports/unexported-items', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000); const u = T(await page.locator('main').innerText()); fs.writeFileSync('p31/unexported.txt', u.slice(0, 4000)); console.log('QBLOC UNEXPORTED', u.slice(0, 500));
}
await switchTo('Staging Heavy Duty - 9919');
await r.browser?.close?.(); process.exit(0);
