// On BT-REL-3's work order: Request part dialog — add two inventory parts with typed sell prices.
import { start } from './lib.mjs';
import { P, recs, kit } from './common.mjs';
const OUT = 'p05'; const K = await start(OUT); const { page, T, dump, step, go, dlg, mclick, fld, okNotes, location, r } = K; const { REC, save } = recs();
console.log('LOCATION', await location());
await page.goto(REC.rel3WO.url); await page.waitForTimeout(5000);
const addPart = async (pn, price, desc, first) => { const tbl = page.locator('[data-test-id=table_work_order_lines]'); await mclick(tbl.locator('button:visible, i').filter({ hasText: /^more_vert$/ }).first()); await page.waitForTimeout(1200);
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Request part\s*$/ }).first().click(); await page.waitForTimeout(2500); const D = dlg();
  if (first) { console.log('PART LABELS', JSON.stringify(await D.locator('.q-field__label').allTextContents())); console.log('TESTIDS', JSON.stringify(await D.locator('[data-test-id]').evaluateAll(es => es.map(e => e.getAttribute('data-test-id'))))); await dump('part-dialog'); }
  const sp = D.locator('[data-test-id=select_part]'); await mclick(sp); await page.waitForTimeout(500); await page.keyboard.type(pn, { delay: 80 }); await page.waitForTimeout(3000);
  const items = (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T); console.log('PN OPTS', JSON.stringify(items.slice(0, 6)));
  await page.locator('.q-menu:visible .q-item').filter({ hasText: pn }).first().click(); await page.waitForTimeout(2500);
  if (first) { console.log('TESTIDS2', JSON.stringify(await D.locator('[data-test-id]').evaluateAll(es => es.map(e => e.getAttribute('data-test-id'))))); await dump('part-picked'); }
  const bq = D.locator('[data-test-id^=input_bin_quantity_] input, input[data-test-id^=input_bin_quantity_]').first(); if (await bq.count()) { await bq.fill('1'); await page.keyboard.press('Tab'); await page.waitForTimeout(800); } else console.log('NO BIN QTY');
  const ds = D.locator('[data-test-id=input_workorder_part_description] input, [data-test-id=input_workorder_part_description] textarea, input[data-test-id=input_workorder_part_description], textarea[data-test-id=input_workorder_part_description]').first();
  if (await ds.count()) { console.log('DESC EDITABLE?', await ds.isEditable(), JSON.stringify(await ds.inputValue())); if (desc && await ds.isEditable()) { await ds.fill(desc); await page.keyboard.press('Tab'); } }
  const sp2 = D.locator('[data-test-id=input_workorder_part_sell_price] input, input[data-test-id=input_workorder_part_sell_price]').first(); console.log('SELL', await sp2.count(), await sp2.count() && await sp2.inputValue()); if (await sp2.count()) { await sp2.fill(price); await page.keyboard.press('Tab'); await page.waitForTimeout(800); }
  await dump('part-filled-' + pn); await mclick(D.locator('[data-test-id=button_workorder_part_save]').first()); await page.waitForTimeout(4000); await okNotes(); };
await step('p1', () => addPart('1616-16-16', '260', P + 'BT-REL-3 Part One', true));
await step('p2', () => addPart('1616-20-20', '40', P + 'BT-REL-3 Part Two'));
await dump('lines-after', true);
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
