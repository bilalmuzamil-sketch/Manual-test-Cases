// crrev.mjs — 10 Dec 2026: reverse the two credit-test invoices made from a parts-0 fixed line (S10-8 = S12289-20066 invoiced $0 / Paid,
// S11-6-1 = S12289-20067 invoiced $80 without its $20 part) so BT-S10-8 Payer / BT-S11-6 Payer carry no stray invoice. Those work orders are abandoned.
import { session, view, reverseInvoice } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seedcr.json'));
for (const k of ['S10-8', 'S11-6-1']) { const v = await view(a, S[k].id); const inv = v.invoice_id || v.invoice?.id || v.invoices?.[0]?.id;
  const st = inv ? await reverseInvoice(a, inv) : 'no-invoice-id'; const v2 = await view(a, S[k].id); console.log(k, v.display_number, 'inv', inv, '→', st, v2.status, v2.invoice_balance, Object.keys(v).filter((x) => /invoice/.test(x)).join(',')); }
process.exit(0);
