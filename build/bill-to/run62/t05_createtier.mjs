// t05_createtier.mjs — 14 Dec 2026, S7-R3 tier test data: create tier "BT-S7-3 Tier ZZAUTOTEST" on qb1 (Settings → Pricing → Tiers → New Tier → Create Tier),
// then read the tier page: how a matrix row's work-order rule is changed (row menu / click), and the Customers tab.
import { ui } from './btui.mjs';
const NAME = process.env.TNAME || 'BT-S7-3 Tier ZZAUTOTEST';
const u = await ui(); const p = u.p; u.test('createtier');
await u.s.go('/administration/pricing/tiers/new'); await p.waitForTimeout(5000);
await p.getByLabel('Tier name').fill(NAME); await u.snap('named');
await p.getByRole('button', { name: 'Create Tier' }).click(); await p.waitForTimeout(5000);
console.log('URL', p.url()); const t = await p.locator('main, .q-page').first().innerText(); console.log(t.slice(0, 1200)); await u.snap('created');
const row = p.locator('tr').filter({ hasText: 'General Matrix' }).first(); console.log((await row.evaluate(e => e.outerHTML)).slice(0, 1500));
await row.locator('td').nth(1).click(); await p.waitForTimeout(1500); console.log('AFTER CLICK', (await p.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts()).join(' || ').slice(0, 1500)); await u.snap('clicked');
process.exit(0);
