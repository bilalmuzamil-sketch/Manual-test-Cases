// customer payment on screen. env: INV="S2-46074,..." CREDITS="2dbae410" (tick in table) METHOD=Cash EXTRA=15 (amount to credit) TAG=b DRY=1
import {start,EV,custTab,pickMethod,txIdByNumber} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const E=process.env; const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await custTab(s,'invoices');
for(const n of E.INV.split(',')){ const id=await txIdByNumber(s,n); console.log('tick',n,id); await p.click(`[data-test-id="checkbox_transaction_${id}"]`); await p.waitForTimeout(500); }
for(const pre of (E.CREDITS||'').split(',').filter(Boolean)){ const id=await p.evaluate(pre=>[...document.querySelectorAll('[data-test-id^="checkbox_transaction_"]')].map(e=>e.getAttribute('data-test-id').replace('checkbox_transaction_','')).find(x=>x.startsWith(pre)),pre); console.log('tick credit',id); await p.click(`[data-test-id="checkbox_transaction_${id}"]`); await p.waitForTimeout(500); }
await shotWithRects(p,EV+`/${E.TAG}-pay-00-ticked.png`,{tbl:{sel:'[data-test-id="button_new_payment"]'}},2);
await p.click('[data-test-id="button_new_payment"]'); await p.waitForSelector('[data-test-id="button_make_payment"]',{timeout:20000}); await p.waitForTimeout(2000);
const rows=await p.$$eval('.q-dialog [data-test-id^="checkbox_select_transaction_"], .q-dialog [data-test-id^="checkbox_payment_source"], .q-dialog [role="checkbox"]',els=>els.map(e=>[e.getAttribute('data-test-id'),e.getAttribute('aria-checked'),(e.closest('tr,.q-item,div')?.innerText||'').replace(/\s+/g,' ').slice(0,80)]));
console.log('dialog checks',JSON.stringify(rows,null,0));
console.log('sources',(await p.$eval('[data-test-id="card_payment_sources"]',e=>e.innerText).catch(()=>'none')).replace(/\s+/g,' ').slice(0,300));
console.log('dialog text',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,700));
if(E.UNTICK) for(const t of E.UNTICK.split(',')){ const el=await p.$(`.q-dialog [data-test-id^="${t}"]`); if(el){ await el.click(); await p.waitForTimeout(700); console.log('untick',t);} }
if(E.TICK) for(const t of E.TICK.split(',')){ const el=await p.$(`.q-dialog [data-test-id^="${t}"]`); if(el){ await el.click(); await p.waitForTimeout(700); console.log('tick',t);} }
if(E.EXTRA){ await p.fill('[data-test-id="input_manually_entered_credit"]',E.EXTRA); await p.waitForTimeout(800); }
await pickMethod(s,E.METHOD||'Cash');
console.log('amount',await p.$eval('[data-test-id="text_payment_amount"]',e=>e.innerText).catch(()=>'?'));
await shotWithRects(p,EV+`/${E.TAG}-pay-01-dialog.png`,{dlg:{sel:'.q-dialog .q-card'},amt:{sel:'[data-test-id="text_payment_amount"]'}},2);
if(!E.DRY){ await p.click('[data-test-id="button_make_payment"]'); await p.waitForTimeout(6000); }
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
