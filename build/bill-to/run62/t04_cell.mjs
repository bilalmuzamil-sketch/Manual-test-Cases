// t04_cell.mjs — 14 Dec 2026: how the New Tier page's "Work Order Matrix" cell is edited (HTML of the General Matrix row, then click its control).
import { ui } from './btui.mjs';
const u = await ui(); const p = u.p; u.test('newtier-cell');
await u.s.go('/administration/pricing/tiers/new'); await p.waitForTimeout(5000);
const row = p.locator('tr').filter({ hasText: 'General Matrix' }).first();
console.log((await row.evaluate(e => e.outerHTML)).slice(0, 2500));
const c = row.locator('td').nth(1).locator('button, .q-field, [role=button], .cursor-pointer, .q-select').first(); console.log('ctrl', await c.count());
if (await c.count()) { await c.click(); await p.waitForTimeout(1500); console.log('MENU', await u.menuItems()); console.log('DLG', (await p.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts()).join(' || ').slice(0, 1500)); await u.snap('opened'); }
process.exit(0);
