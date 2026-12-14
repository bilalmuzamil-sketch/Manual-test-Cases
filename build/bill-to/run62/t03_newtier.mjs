// t03_newtier.mjs — 14 Dec 2026, S7-R3 tier test: read the New Tier page on qb1 (Settings → Pricing → Tiers → New Tier): inputs, the matrix cell menu, the Customers tab.
import { ui } from './btui.mjs';
const u = await ui(); const p = u.p; u.test('newtier');
await u.s.go('/administration/pricing/tiers/new'); await p.waitForTimeout(5000);
const t = await p.locator('main, .q-page').first().innerText(); console.log(t.slice(1500, 4000));
console.log('INPUTS', await p.locator('input').evaluateAll(es => es.map(e => (e.getAttribute('aria-label')||'') + '|' + (e.placeholder||'') + '|' + e.value)));
await u.snap('page');
// open the General Matrix row's Work Order Matrix cell
const row = p.locator('tr').filter({ hasText: 'General Matrix' }).first(); const cell = row.locator('td').nth(1);
console.log('ROW', (await row.innerText()).replace(/\s+/g, ' ')); await cell.click(); await p.waitForTimeout(1500);
console.log('MENU', await u.menuItems()); await u.snap('cellmenu');
await p.keyboard.press('Escape'); const ct = p.locator('.q-tab').filter({ hasText: /^Customers/ }); if (await ct.count()) { await ct.first().click(); await p.waitForTimeout(2500); console.log('CUST TAB', (await p.locator('main, .q-page').first().innerText()).slice(0, 1200)); await u.snap('custtab'); }
process.exit(0);
