// rprep3.mjs — 10 Dec 2026, Bill To 296842 evidence: (1) Sales By Representative, Alan Davis expanded — S12289-20060 $210.00 labelled BT-TOT-6 Branch,
// S12289-20061 $95.50 labelled BT-TOT-6 Payer; (2) work order S12289-20060's own Sales Representative (Alan Davis — the report groups by it);
// (3) BT-TOT-6 Branch's customer card (Sales Representative now Yesenia Rodriguez). Replaces ev/296842. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed20.json')); const S10 = JSON.parse(fs.readFileSync('seed10.json')); const u = await ui(); const { p, snap } = u; u.test(296842);
await u.custPage(S10['BT-S10-1 Payer'].id); await u.s.go('/reports/sales-by-representative'); await p.waitForTimeout(9000);
const g = p.locator('tbody tr').filter({ hasText: 'Alan Davis' }).first(); const b = await g.boundingBox(); await p.mouse.click(b.x + 20, b.y + b.height / 2); await p.waitForTimeout(3000);
const r1 = p.locator('tbody tr').filter({ hasText: 'S12289-20060' }).first(), r2 = p.locator('tbody tr').filter({ hasText: 'S12289-20061' }).first();
await snap('report', [{ loc: g, text: 'Alan Davis (2) - $305.50' }, { loc: r1, text: 'S12289-20060 $210.00 - labelled BT-TOT-6 Branch (the work customer)' }, { loc: r2, text: 'S12289-20061 $95.50 - labelled BT-TOT-6 Payer' }], 'Sales By Representative - This month, Fort Worth Fleet Center, Alan Davis expanded');
await u.openJob(`/workorders/${S['TOT-6b-1'].id}`); await p.waitForTimeout(1500);
await snap('wo-rep', [{ loc: p.locator('main').getByText(/^\s*Alan Davis\s*$/).first(), text: 'Sales Representative - Alan Davis (saved on the work order)' }, { loc: p.locator('main').getByText(/^\s*Invoiced\s*$/).first(), text: 'Invoiced' }], 'Work order S12289-20060 (BT-TOT-6 Branch, billed to BT-TOT-6 Payer)');
await u.custPage(S['BT-TOT-6 Branch'].id);
await snap('branch-card', [{ loc: u.card().getByText(/Yesenia Rodriguez/).first(), text: 'Customer card now shows Yesenia Rodriguez' }], 'BT-TOT-6 Branch - customer page');
await u.close?.(); process.exit(0);
