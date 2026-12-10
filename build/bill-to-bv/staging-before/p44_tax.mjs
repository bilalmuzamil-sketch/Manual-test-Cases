// 10 Dec 2026 — READ ONLY: REL-12 Original's Taxes in Edit Customer (pencil icon beside the name); window closed WITHOUT saving.
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p44'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const OUTR = {};
console.log('LOCATION', await K.ensureLoc());
await step('tax', async () => { await page.goto('https://app.staging.shopview.com/customers/588d4ae6-5701-4678-ad76-368422e6562c/work-orders'); await page.waitForTimeout(6000);
  const card = page.locator('main').locator('text=Test-SV-12289 BT-REL-').first().locator('xpath=ancestor::div[1]/..');
  const ic = card.locator('i, button, .q-icon').filter({ hasText: /edit_note|edit/ }).first(); console.log('ICON', await ic.count()); await ic.click(); await page.waitForTimeout(3500);
  const d = page.locator('.q-dialog:visible').last(); const txt = T(await d.innerText().catch(() => '')); OUTR.dialog = txt.slice(0, 3000); const m = txt.match(/Tax[^]{0,250}/); OUTR.taxBit = m ? m[0] : null; console.log('TAX', OUTR.taxBit);
  await dump('rel12-original-edit', true); const c = d.getByText(/^\s*Cancel\s*$/).first(); if (await c.count()) await c.click(); else await page.keyboard.press('Escape'); await page.waitForTimeout(1500);
  console.log('DIALOG CLOSED', !(await page.locator('.q-dialog:visible').count())); fs.writeFileSync('records-p44.json', JSON.stringify(OUTR, null, 1)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
