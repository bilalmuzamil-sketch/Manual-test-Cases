// crrep.mjs — 10 Dec 2026, Bill To 296757 instrument check (Rule 104): Sales By Customer for the BT-S10-8 pair, This month, Fort Worth.
// (1) the "Sales Type" options; (2) each customer chosen ALONE in the Customer filter (rp.mjs's chip held only the first name); (3) the Branch row
// expanded (which invoices / credits it counts). Pictures ev/zz-crrep/. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap, norm } = u; u.test('zz-crrep', true); const o = {};
await u.custPage(S['BT-S10-8 Branch'].id); await u.s.go('/reports/sales-by-customer'); await p.waitForTimeout(9000);
const chip = (re) => p.locator('main').getByText(re).first();
await chip(/Sales Type:/).click(); await p.waitForTimeout(1500); o.salesTypes = await u.menuItems(); await snap('sales-types', [], 'Sales Type options'); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
for (const name of ['BT-S10-8 Branch', 'BT-S10-8 Payer']) { await chip(/Customer:/).click(); await p.waitForTimeout(1500); const inp = p.locator('.q-menu:visible input').first(); if (await inp.count()) { await inp.fill(name); await p.waitForTimeout(2500); }
  o['opts ' + name] = (await u.menuItems()).slice(0, 8); await p.locator('.q-menu:visible').getByText(name, { exact: true }).first().click().catch((e) => { o['err ' + name] = String(e).slice(0, 100); }); await p.waitForTimeout(1500); await p.keyboard.press('Escape'); await p.waitForTimeout(4000);
  o['chip ' + name] = norm(await chip(/Customer:/).innerText().catch(() => '')); o['rows ' + name] = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
  const r = p.locator('main tbody tr:visible').filter({ hasText: name }).first(); if (await r.count()) { const b = await r.boundingBox(); await p.mouse.click(b.x + 20, b.y + b.height / 2); await p.waitForTimeout(3000); o['expanded ' + name] = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); }
  await snap(name.endsWith('Branch') ? 'branch' : 'payer', [], 'Sales By Customer - ' + name); }
fs.writeFileSync('crrep.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await u.close?.(); process.exit(0);
