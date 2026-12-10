// crchk.mjs — 10 Dec 2026: read BT-S11-6 Payer's Invoices and Payments tabs (rows as text) and picture them. Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap } = u; u.test('zz-crchk', true); const o = {};
await u.custPage(S[process.env.CUST || 'BT-S11-6 Payer'].id);
for (const t of ['Invoices', 'Payments']) { await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(4500); o[t] = await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())); await snap(t.toLowerCase(), [], t); }
console.log(JSON.stringify(o, null, 1)); await u.close?.(); process.exit(0);
