// IBS Sent tab. step=remove|pay|dry
import {start,EV,pickMethod} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const step=process.argv[2]; const B=process.env.B||'5b37f5bf-9b0f-4123-a602-b3f7ce2cb69e'; const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/reports/batch-transactions',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
const ts=await p.$('[data-test-id="tab_sent"]'); if(ts) await ts.click(); else await p.locator('.q-tab, a, div',{hasText:/^Sent$/}).first().click(); await p.waitForTimeout(4000);
const idx=await p.$$eval('[data-test-id^="checkbox_select_batch_"]',(els,B)=>els.findIndex(e=>e.getAttribute('data-test-id').endsWith(B)),B); console.log('batch idx',idx); await p.locator('[data-test-id="button_toggle_batch_expansion"]').nth(idx).click(); await p.waitForTimeout(2500);
console.log('ids',(await s.ids()).filter(x=>/remove|batch_tx|transaction/.test(x)&&!/nav/.test(x)).join(' | '));
console.log('expanded',(await p.locator('main').innerText()).replace(/\s+/g,' ').match(/\$247\.15.{0,600}/)?.[0]);
if(step==='remove'){
 const tx=process.env.TX; const bsel=`[data-test-id="button_remove_from_batch_${tx}"]`;
 await shotWithRects(p,EV+'/ibs-02-remove-before.png',{btn:{sel:bsel},row:{text:'INV-S2-46098',closest:'tr'}},2);
 await p.click(bsel); await p.waitForTimeout(2000);
 if(await p.$('.q-dialog .q-card')){ console.log('dialog',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,400)); await shotWithRects(p,EV+'/ibs-03-remove-dialog.png',{dlg:{sel:'.q-dialog .q-card'}},2); const b=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/remove|confirm|yes/i}).last(); await b.click(); await p.waitForTimeout(3000); const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){console.log('second confirm'); await again.first().click(); await p.waitForTimeout(3000);} }
 else console.log('no dialog; menu?',(await p.locator('.q-menu').allInnerTexts()).join('/'));
 await p.waitForTimeout(3000);
}
if(step==='pay'||step==='dry'){
 await p.click(`[data-test-id="checkbox_select_batch_${B}"]`); await p.waitForTimeout(600); await p.click('[data-test-id="button_batches_bulk_actions"]'); await p.waitForTimeout(1000);
 console.log('menu',(await p.locator('.q-menu').allInnerTexts()).join('/').replace(/\s+/g,' '));
 await p.locator('.q-menu .q-item',{hasText:/make payment/i}).first().click(); await p.waitForSelector('[data-test-id="button_make_payment"]',{timeout:20000}); await p.waitForTimeout(2000);
 console.log('dialog',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,900));
 console.log('checks',JSON.stringify(await p.$$eval('.q-dialog [data-test-id^="checkbox_"]',els=>els.map(e=>[e.getAttribute('data-test-id'),e.getAttribute('aria-checked')]))));
 if(process.env.TICK) for(const t of process.env.TICK.split(',')){ await p.click(`.q-dialog [data-test-id^="${t}"]`); await p.waitForTimeout(800); console.log('ticked',t); }
 await pickMethod(s,'Cash'); console.log('amount',await p.$eval('[data-test-id="text_payment_amount"]',e=>e.innerText).catch(()=>'?'));
 await shotWithRects(p,EV+'/ibs-05-pay-dialog.png',{dlg:{sel:'.q-dialog .q-card'},amt:{sel:'[data-test-id="text_payment_amount"]'}},2);
 if(step==='pay'){ await p.click('[data-test-id="button_make_payment"]'); await p.waitForTimeout(6000);} 
}
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
