// BT-REL-8 Solo: the 7-digit phone was stored as "(555) 010 - 1"; set it to 403-555-0101 in Edit Customer and read the card back.
import { start } from './lib.mjs';
import { recs } from './common.mjs';
const OUT = 'p19'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, fld, location, r } = K; const { REC, save } = recs();
console.log('LOCATION', await K.ensureLoc());
await step('phone', async () => { await page.goto(REC.rel8Customer.url); await page.waitForTimeout(4000); await mclick(page.locator('main button:visible, main i').filter({ hasText: /^edit_note$/ }).first()); await page.waitForTimeout(2500);
  const ph = fld(dlg(), /^Phone/).locator('input').first(); console.log('PHONE BEFORE', await ph.inputValue()); await ph.click(); await ph.press('Control+a'); await page.keyboard.press('Backspace'); await page.keyboard.type('4035550101', { delay: 60 }); await page.keyboard.press('Tab'); await page.waitForTimeout(800); console.log('PHONE TYPED', await ph.inputValue()); await dump('rel8-edit-filled');
  await dlg().locator('button:visible', { hasText: /^Save$/ }).click(); await page.waitForTimeout(4000); await page.reload(); await page.waitForTimeout(4000); const t = T(await dump('rel8-card', true)); REC.rel8Customer.phone = (t.match(/Phone (\(\d{3}\) \d{3} - \d{4})/) || [])[1]; save(); console.log('CARD PHONE', REC.rel8Customer.phone); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
