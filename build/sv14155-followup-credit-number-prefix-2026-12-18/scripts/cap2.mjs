// production: New Payment on S1-2056 -> what the payment window calls the held deposit (dry: window closed without paying)
import {start,custTab,txIdByNumber} from '/home/user/Manual-test-Cases/build/sv14155-tenant-ratchet-customer-lookups-2026-12-18/scripts/lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const EV='/home/user/Manual-test-Cases/build/sv14155-followup-credit-number-prefix-2026-12-18/ev';
const s=await start('/tmp/qafu',{width:1600,height:1000},2); const p=s.page;
await custTab(s,'invoices'); const inv=await txIdByNumber(s,'S1-2056'); console.log('inv',inv);
await p.click(`[data-test-id="checkbox_transaction_${inv}"]`); await p.waitForTimeout(500);
await p.click('[data-test-id="button_new_payment"]'); await p.waitForSelector('[data-test-id="button_make_payment"]',{timeout:20000}); await p.waitForTimeout(2000);
console.log('dialog: '+(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,500));
await shotWithRects(p,EV+'/p6-payment-dialog-deposit.png',{dlg:{sel:'.q-dialog .q-card'},dep:{text:/^DEP1-5042$/},depRow:{text:/^DEP1-5042$/,closest:"tr"}},2);
await p.click('[data-test-id="button_close_payment_dialog"]').catch(()=>p.keyboard.press('Escape')); await p.waitForTimeout(1000);
await s.close();
