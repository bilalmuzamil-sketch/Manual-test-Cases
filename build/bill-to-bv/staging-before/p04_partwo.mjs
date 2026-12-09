// Explore + make: customer BT-REL-3 Fleet, work order with a line and two inventory parts (Request part dialog).
import { start } from './lib.mjs';
import { P, recs, kit } from './common.mjs';
const OUT = 'p04'; const K = await start(OUT); const { page, T, dump, step, go, dlg, mclick, fld, okNotes, location, r } = K; const { REC, save } = recs(); const { customer, ensureAsset } = kit(K, REC, save);
console.log('LOCATION', await location());
const cu = await customer('rel3Customer', P + 'BT-REL-3 Fleet', '4035550303'); await ensureAsset(cu);
await step('wo', async () => { if (REC.rel3WO?.url) { await page.goto(REC.rel3WO.url); await page.waitForTimeout(4000); return; }
  await page.goto(cu); await page.waitForTimeout(3000); await mclick(page.getByRole('button', { name: /New Work Order/ }).first()); await page.waitForTimeout(2500); console.log('NEWWO LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents()));
  await mclick(fld(dlg(), /^Asset/i)); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(600); await dlg().locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(4000); await okNotes();
  REC.rel3WO = { url: page.url() }; save(); console.log('WO', page.url());
  const D = page.locator('.q-dialog:visible'); if (!(await D.filter({ hasText: 'New Line' }).count())) { await mclick(page.locator('main button:visible', { hasText: /^New Line$/ }).first()); await page.waitForTimeout(2000); }
  console.log('LINE LABELS', JSON.stringify(await D.locator('.q-field__label').allTextContents())); console.log('LINE BTNS', JSON.stringify((await D.locator('button:visible').allInnerTexts()).map(T)));
  await fld(D, /^Title/i).locator('input').first().fill(P + 'BT-REL-3 parts'); await page.keyboard.press('Tab'); await page.waitForTimeout(600);
  await mclick(D.getByText('Line Approved', { exact: true }).first()); await page.waitForTimeout(500); await dump('line-filled'); const bs = D.locator('button:visible'); const tx = (await bs.allInnerTexts()).map(T); await mclick(bs.nth(tx.indexOf('Save & Close'))); await page.waitForTimeout(3500); await dump('lines', true); });
await step('menu', async () => { const tbl = page.locator('[data-test-id=table_work_order_lines]'); console.log('TBL', await tbl.count()); const keb = tbl.locator('button:visible, i').filter({ hasText: /^more_vert$/ }); console.log('KEBABS', await keb.count());
  await mclick(keb.first()); await page.waitForTimeout(1200); console.log('MENU', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T))); await page.keyboard.press('Escape'); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
