// reverse a customer payment from the Payments tab. arg: payment id prefix, shot prefix
import {start,EV,custTab} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,, pre, tag]=process.argv; const s=await start('/tmp/qa14155',{width:1600,height:1000},2); const p=s.page;
await custTab(s,'payments');
const id=await p.evaluate(pre=>{const e=[...document.querySelectorAll('[data-test-id^="button_remove_payment_"]')].map(x=>x.getAttribute('data-test-id').replace('button_remove_payment_','')).find(x=>x.startsWith(pre)); return e;},pre); console.log('payment',id);
await shotWithRects(p,EV+`/${tag}-rev-01-row.png`,{row:{sel:`[data-test-id="row_payment_${id}"]`},bin:{sel:`[data-test-id="button_remove_payment_${id}"]`}},2);
await p.click(`[data-test-id="button_remove_payment_${id}"]`); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1200);
const dl=(await s.ids()).filter(x=>/dialog|reason|confirm|cancel|input/.test(x)&&!/nav|clock/.test(x)); console.log('dlg',dl.join(' | '));
console.log('text',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,300));
const reason=await p.$('.q-dialog textarea, .q-dialog input[type="text"]'); if(reason){ await reason.fill('ZZAUTOTEST SV-14155 reverse check'); await p.waitForTimeout(500);}
await shotWithRects(p,EV+`/${tag}-rev-02-dialog.png`,{dlg:{sel:'.q-dialog .q-card'}},2);
const btn=p.locator('.q-dialog .q-card button').filter({hasText:/^\s*(reverse|yes|confirm|remove)\s*$/i}).last(); console.log('btn',await btn.count(), await btn.innerText().catch(()=>''));
await btn.click(); await p.waitForTimeout(3000);
const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){ console.log('second confirm'); await again.first().click(); await p.waitForTimeout(3000);} 
await p.waitForTimeout(3000); await custTab(s,'payments');
await shotWithRects(p,EV+`/${tag}-rev-03-after.png`,{row:{sel:`[data-test-id="row_payment_${id}"]`}},2);
console.log('after row text',(await p.$eval(`[data-test-id="row_payment_${id}"]`,e=>e.innerText).catch(()=>'gone')).replace(/\s+/g,' '));
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
