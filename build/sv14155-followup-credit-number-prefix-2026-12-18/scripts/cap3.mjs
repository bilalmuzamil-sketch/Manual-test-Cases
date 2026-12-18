import {start,custTab} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const EV='/home/user/Manual-test-Cases/build/sv14155-followup-credit-number-prefix-2026-12-18/ev'; const pid='4489d538-3bfa-4740-8da1-630f80fc267f';
const s=await start('/tmp/qafu',{width:1600,height:1000},2); const p=s.page;
await custTab(s,'invoices'); await p.click('[data-test-id="toggle_filter_open_invoices"]'); await p.waitForTimeout(3000);
await shotWithRects(p,EV+'/p1b-invoices-all.png',{num:{text:/^CM1-4419$/},row:{text:/^CM1-4419$/,closest:'tr'},toggle:{sel:'[data-test-id="toggle_filter_open_invoices"]'}},2);
await custTab(s,'payments'); await p.click(`[data-test-id="button_toggle_payment_expansion_${pid}"]`); await p.waitForTimeout(2500);
await shotWithRects(p,EV+'/p4b-payments-expanded.png',{num:{text:/^CM-4419$/},row:{text:/^CM-4419$/,closest:'tr'},prow:{sel:`[data-test-id="row_payment_${pid}"]`}},2);
await s.close();
