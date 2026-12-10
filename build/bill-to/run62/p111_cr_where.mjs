// p111_cr_where.mjs — 10 Dec 2026, 296757: where does the $40.00 part-2 credit on S12289-20071 show? BT-S10-8 Payer and Branch pages: Invoices / Payments tabs. Read only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, norm } = u; const o = {};
for (const who of ['BT-S10-8 Payer', 'BT-S10-8 Branch']) { const id = S[who]?.id; if (!id) { o[who] = 'no id'; continue; } await u.custPage(id);
  for (const t of ['Invoices', 'Payments']) { await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click().catch(() => {}); await p.waitForTimeout(5000); o[who + ' ' + t] = (await p.locator('main tbody tr:visible').allInnerTexts()).map(norm).slice(0, 6); } }
console.log(JSON.stringify(o)); process.exit(0);
