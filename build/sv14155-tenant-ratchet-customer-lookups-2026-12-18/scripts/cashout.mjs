// cash out a credit from the Invoices tab. args: creditIdPrefix tag
import {start,EV,custTab} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,, pre, tag]=process.argv; const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await custTab(s,'invoices'); const id=await p.evaluate(pre=>[...document.querySelectorAll('[data-test-id^="button_cash_out_credit_"]')].map(e=>e.getAttribute('data-test-id').replace('button_cash_out_credit_','')).find(x=>x.startsWith(pre)),pre); console.log('credit',id);
await shotWithRects(p,EV+`/${tag}-cash-00-row.png`,{btn:{sel:`[data-test-id="button_cash_out_credit_${id}"]`}},2);
await p.click(`[data-test-id="button_cash_out_credit_${id}"]`); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1500);
console.log('ids',(await s.ids()).filter(x=>/cash|method|amount|confirm|reason|memo|select|input/.test(x)&&!/nav|clock|search|vehicle|customer_po/.test(x)).join(' | '));
console.log('text',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,500));
const sel=await p.$('.q-dialog [data-test-id*="payment_method"]'); if(sel){ await sel.click(); await p.waitForTimeout(1000); const opts=(await p.locator('.q-menu .q-item').allInnerTexts()).map(x=>x.trim()); const i=opts.indexOf('Cash'); console.log('opts',opts.join('/'),'cash idx',i); if(i>=0){ await p.locator('.q-menu .q-item').nth(i).click(); await p.waitForTimeout(700);} }
const amt=await p.inputValue('[data-test-id="input_credit_memo_amount"]'); console.log('amount prefilled',amt); if(!amt) await p.fill('[data-test-id="input_credit_memo_amount"]','20'); await p.fill('[data-test-id="input_credit_memo_reason"]','ZZAUTOTEST SV-14155 cash-out'); await p.waitForTimeout(600);
await shotWithRects(p,EV+`/${tag}-cash-01-dialog.png`,{dlg:{sel:'.q-dialog .q-card'}},2);
const btn=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/cash out|confirm|refund|save/i}).last(); console.log('btn',await btn.count(),await btn.innerText().catch(()=>''));
if(process.env.GO&&await btn.count()){ await btn.click(); await p.waitForTimeout(3000); const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){console.log('second confirm'); await again.first().click(); await p.waitForTimeout(3000);} await p.waitForTimeout(3000);}
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
