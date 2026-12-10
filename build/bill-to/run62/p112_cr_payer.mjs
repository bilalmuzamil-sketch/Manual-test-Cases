// p112_cr_payer.mjs — 10 Dec 2026, 296757 evidence: BT-S10-8 Payer's Invoices tab with the credit CM12289-4401 (-$40.00, Unapplied) for S12289-20071. Picture appended to ev/296757.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap } = u; u.resume('296757');
await u.custPage(S['BT-S10-8 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Invoices/ }).first().click(); await p.waitForTimeout(5000);
const cr = p.locator('main tbody tr:visible').filter({ hasText: 'CM12289-4401' }).first(); const inv = p.locator('main tbody tr:visible').filter({ hasText: 'Invoice S12289-20071' }).first();
await snap('payer-invoices', [{ loc: inv, text: 'Invoice S12289-20071, $300.00, Customer BT-S10-8 Branch' }, { loc: cr, kind: 'bad', text: 'Credit CM12289-4401, -$40.00, Unapplied, held on the payer\'s account' }], 'BT-S10-8 Payer - Invoices tab: the $40.00 credit sits on the payer');
process.exit(0);
