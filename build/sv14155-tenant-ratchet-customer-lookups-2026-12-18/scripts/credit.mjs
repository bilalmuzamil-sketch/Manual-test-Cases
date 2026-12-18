// issue a store credit from the customer header. args: amount tag
import {start,EV,custTab} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,, amt, tag]=process.argv; const s=await start('/tmp/qa14155',{width:1600,height:1000},2); const p=s.page;
await custTab(s,'invoices'); await p.click('[data-test-id="button_issue_credit_customer"]'); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1200);
console.log('dlg',(await s.ids()).filter(x=>/credit_memo|confirm/.test(x)).join(' | '));
await p.click('[data-test-id="radio_credit_memo_outcome_hold"]'); await p.waitForTimeout(500); await p.fill('[data-test-id="input_credit_memo_amount"]',amt); await p.fill('[data-test-id="input_credit_memo_reason"]','ZZAUTOTEST SV-14155 store credit');
await p.waitForTimeout(600); await shotWithRects(p,EV+`/${tag}-credit-01-dialog.png`,{dlg:{sel:'.q-dialog .q-card'}},2);
await p.click('[data-test-id="button_confirm_dialog"]'); await p.waitForTimeout(5000);
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
