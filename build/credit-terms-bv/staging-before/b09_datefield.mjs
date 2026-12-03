// Read only (no invoice created): try typing Oct 5, 2026 in Invoice Date on the not-invoiced work order and read the field and the preview.
import { start, A } from './lib.mjs';
const OUT = 'b09'; const K = await start(OUT); const { r, page, T, dump, step, fld } = K;
await step('date', async () => { await page.goto(A + '/workorders/73365d3a-210e-47c3-bad3-b46a7e7db10d/finance'); await page.waitForTimeout(5000);
  const f = fld(page.locator('body'), /Invoice Date/i); const inp = f.locator('input'); console.log('FIELD count', await f.count(), 'value', await inp.inputValue(), 'readonly', await inp.getAttribute('readonly'), 'type', await inp.getAttribute('type'), 'mask', await inp.getAttribute('data-mask'));
  await inp.click(); await page.waitForTimeout(800); console.log('POPUP', JSON.stringify(T((await page.locator('.q-menu:visible, .q-date:visible, .q-dialog:visible').allInnerTexts()).join('|')).slice(0, 300)));
  await page.keyboard.press('Escape'); await inp.click({ clickCount: 3 }); await page.keyboard.press('Control+a'); await page.keyboard.type('10/05/2026', { delay: 80 }); await page.waitForTimeout(500); console.log('TYPED value', await inp.inputValue());
  await page.keyboard.press('Enter'); await page.waitForTimeout(1500); console.log('AFTER ENTER', await inp.inputValue()); await page.locator('main').getByText('Customer PO').first().click().catch(() => {}); await page.waitForTimeout(2500);
  console.log('AFTER BLUR', await inp.inputValue(), '| preview', JSON.stringify((T(await page.locator('main').innerText()).match(/Invoice Date: [^D]*Due date: \w+ \d+, \d{4}/) || [])[0]), '| hint', JSON.stringify(await page.locator('.q-field__messages, .q-notification').allInnerTexts()));
  await dump('date-typed', true); });
await r.browser?.close?.(); process.exit(0);
