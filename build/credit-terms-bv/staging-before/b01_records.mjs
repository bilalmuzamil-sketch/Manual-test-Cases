// Make ZZAUTOTEST customer A (Net 30, $750), a COD customer ($1,000) and vendor A (Net 45, $1,500) on staging; read the cards back.
import { start, A } from './lib.mjs';
import fs from 'fs';
const OUT = 'b01'; const S = start; const { r, page, T, dump, step, go, dlg, mclick, fld, pick, location } = await S(OUT);
console.log('LOCATION', await location(), '| marker', await page.locator('meta[name="app-version"]').getAttribute('content'));
const REC = fs.existsSync('records.json') ? JSON.parse(fs.readFileSync('records.json')) : {}; const save = () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1));
const cust = async (key, name, term, limit) => { if (!REC[key]) { await go('/customers'); await page.getByRole('button', { name: 'New Customer' }).first().click(); await page.waitForTimeout(2500);
  await fld(dlg(), /^Name/).locator('input').fill(name); await fld(dlg(), /^Phone/).locator('input').fill('4035550121'); await dlg().locator('button:visible', { hasText: /^Save$/ }).click(); await page.waitForTimeout(4000);
  REC[key] = { name, url: page.url() }; save(); console.log('MADE', key, page.url()); }
  if (REC[key].card) return; await go('/customers'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(3500);
  await page.locator('main').getByText(name, { exact: true }).first().click(); await page.waitForTimeout(3500); REC[key].url = page.url(); save(); console.log('OPENED', key, page.url());
  await mclick(page.locator('main button:visible, main i').filter({ hasText: /^edit_note$/ }).first()); await page.waitForTimeout(2500); console.log('EDITCUST LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents()));
  await mclick(fld(dlg(), /Credit Terms/i)); await page.waitForTimeout(1200); console.log('TERMS', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T))); await pick(term);
  const cl = fld(dlg(), /Credit Limit/i); console.log('LIMIT FIELD', await cl.count()); if (await cl.count()) { await cl.locator('input').fill(limit); await page.keyboard.press('Tab'); }
  await dump(key + '-edit-filled'); await dlg().locator('button:visible', { hasText: /^Save$/ }).click(); await page.waitForTimeout(4000); console.log('DIALOGS after save', await page.locator('.q-dialog:visible').count());
  await page.reload(); await page.waitForTimeout(3500); const t = await dump(key + '-card', true); const m = T(t).match(/Credit term .{0,25}Credit limit \S+/) || T(t).match(/Credit term.{0,40}/); REC[key].card = m && m[0]; save(); console.log('CARD', key, REC[key].card); };
await step('custA', () => cust('customerA', 'ZZAUTOTEST CT-R121 Customer A', 'Net 30', '750'));
await step('cod', () => cust('codCustomer', 'ZZAUTOTEST CT-R121 COD Customer', 'COD', '1000'));
await step('vendorA', async () => { if (REC.vendorA) return; await go('/parts/vendors'); await page.waitForTimeout(1500); console.log('VBTNS', JSON.stringify(await page.locator('main button:visible').allInnerTexts())); await mclick(page.locator('main button:visible').filter({ hasText: /^New Vendor$/ }).first()); await page.waitForTimeout(2500);
  console.log('NEWVEND LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents())); await fld(dlg(), /^Name/).locator('input').fill('ZZAUTOTEST CT-R121 Vendor A'); await fld(dlg(), /^Telephone/).locator('input').fill('4035550122');
  await mclick(fld(dlg(), /Credit Terms/i)); await page.waitForTimeout(1200); await pick('Net 45'); const cl = fld(dlg(), /Credit Limit/i); if (await cl.count()) { await cl.locator('input').fill('1500'); await page.keyboard.press('Tab'); }
  await dump('vendorA-filled'); await dlg().locator('button:visible', { hasText: /^Save & Close$/ }).click(); await page.waitForTimeout(4000); REC.vendorA = { name: 'ZZAUTOTEST CT-R121 Vendor A' }; save();
  await go('/parts/vendors'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill('ZZAUTOTEST CT-R121 Vendor A'); await page.waitForTimeout(2500);
  await page.locator('main').getByText('ZZAUTOTEST CT-R121 Vendor A', { exact: true }).first().click(); await page.waitForTimeout(3000); REC.vendorA.url = page.url(); const t = await dump('vendorA-card', true); REC.vendorA.card = (T(t).match(/Credit term.{0,60}/) || [])[0]; save(); console.log('VCARD', REC.vendorA.card); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
