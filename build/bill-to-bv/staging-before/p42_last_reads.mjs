// 10 Dec 2026 — READ ONLY: the last before-values not yet re-seen on screen: REG-13 asset Maintenance tab (schedule "3sta",
// service "300k", due Jun 9, 2027) and REL-12 Original's Taxes in Edit Customer (window closed WITHOUT saving).
import { start } from './lib.mjs';
import fs from 'fs';
const OUT = 'p42'; const K = await start(OUT); const { page, T, dump, step, location, r } = K; const OUTR = {}; const save = () => fs.writeFileSync('records-p42.json', JSON.stringify(OUTR, null, 1));
console.log('LOCATION', await K.ensureLoc());
await step('maint', async () => { await page.goto('https://app.staging.shopview.com/customers/vehicle/ed16a655-8339-4c6f-936e-4a2bf89e89f3/work-orders?companyId=5a442c9d-84c6-4db5-b153-0b1e1d0e89b2'); await page.waitForTimeout(5000);
  const tb = page.locator('main .q-tab', { hasText: /Maintenance/ }).first(); console.log('TABS', JSON.stringify((await page.locator('main .q-tab').allInnerTexts()).map(T)));
  if (await tb.count()) { await tb.click(); await page.waitForTimeout(5000); } OUTR.maint = T(await page.locator('main').last().innerText()).slice(0, 3000); console.log('MAINT', OUTR.maint.slice(0, 1200)); await dump('reg13-asset-maintenance', true); save(); });
await step('tax', async () => { await page.goto('https://app.staging.shopview.com/customers/588d4ae6-5701-4678-ad76-368422e6562c/work-orders'); await page.waitForTimeout(5000);
  const b = page.getByRole('button', { name: /Edit Customer/i }).first(); if (!(await b.count())) { const t = page.getByText(/Edit Customer/).first(); await t.click(); } else await b.click(); await page.waitForTimeout(3500);
  const d = page.locator('.q-dialog:visible').last(); const txt = T(await d.innerText().catch(() => '')); const m = txt.match(/Tax[^]{0,200}/); OUTR.taxDialog = txt.slice(0, 2500); OUTR.taxBit = m ? m[0] : null; console.log('TAX', OUTR.taxBit);
  await dump('rel12-original-edit', true); await page.keyboard.press('Escape'); await page.waitForTimeout(1500); const c = d.getByText(/^\s*Cancel\s*$/).first(); if (await d.isVisible().catch(() => false) && await c.count()) await c.click(); save(); });
await step('design', async () => { await page.goto('https://app.staging.shopview.com/administration/settings'); await page.waitForTimeout(5000);
  const tb = page.locator('main .q-tab', { hasText: /^\s*Invoice\s*$/ }).first(); if (await tb.count()) { await tb.click(); await page.waitForTimeout(4000); }
  const t = T(await page.locator('main').last().innerText()); const m = t.match(/Legacy invoice layout[^]{0,160}/i); OUTR.design = t.slice(0, 2500);
  const tg = page.locator('main .q-toggle', { hasText: /Legacy invoice layout/i }).first(); OUTR.legacyToggle = (await tg.count()) ? await tg.getAttribute('aria-checked') : null;
  console.log('DESIGN', m ? m[0] : t.slice(0, 300), 'legacy aria-checked=', OUTR.legacyToggle); await dump('settings-invoice', true); save(); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
