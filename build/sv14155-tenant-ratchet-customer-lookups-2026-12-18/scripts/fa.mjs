// A: cash payment on S2-46073, then reverse it from the Payments tab
import {start,EV,custTab,pickMethod,txIdByNumber} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('/tmp/qa14155',{width:1600,height:1000},2); const p=s.page; const step=process.argv[2]||'pay';
if(step==='pay'){
 await custTab(s,'invoices'); const id=await txIdByNumber(s,'S2-46073'); console.log('tx',id);
 await p.click(`[data-test-id="checkbox_transaction_${id}"]`); await p.waitForTimeout(800);
 await p.click('[data-test-id="button_new_payment"]'); await p.waitForSelector('[data-test-id="button_make_payment"]',{timeout:20000}); await p.waitForTimeout(1500);
 // untick any auto-added credit/deposit rows
 const auto=await p.$$eval('.q-dialog [data-test-id^="checkbox_select_transaction_"]',els=>els.map(e=>[e.getAttribute('data-test-id'),e.getAttribute('aria-checked')])); console.log('auto rows',JSON.stringify(auto));
 await pickMethod(s,'Cash');
 await shotWithRects(p,EV+'/a-01-pay-dialog.png',{dlg:{sel:'.q-dialog .q-card'},amt:{sel:'[data-test-id="text_payment_amount"]'},make:{sel:'[data-test-id="button_make_payment"]'}},2);
 await p.click('[data-test-id="button_make_payment"]'); await p.waitForTimeout(6000);
}
if(step==='rev'){
 await custTab(s,'payments'); console.log((await s.ids()).filter(x=>/payment|remove|reverse|row/.test(x)&&!/nav|clock/.test(x)).slice(0,30).join(' | '));
 await p.screenshot({path:EV+'/x-payments.png'});
}
console.log(s.log.filter(x=>!/sentry|envelope|touch/.test(x)).join('\n')); await s.close();
