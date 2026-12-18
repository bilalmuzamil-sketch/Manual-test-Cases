// IBS Payments tab: reverse the payment of batch $AMT
import {start,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const amt=process.env.AMT||'$83.99'; const go=process.argv[2]==='go'; const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/reports/batch-transactions',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
await p.click('[data-test-id="tab_payments"]'); await p.waitForTimeout(5000);
console.log('ids',(await s.ids()).filter(x=>/payment|remove|reverse|delete/.test(x)&&!/nav|tab_/.test(x)).slice(0,20).join(' | '));
console.log((await p.locator('main').innerText()).replace(/\s+/g,' ').slice(0,700));
if(go){ const id='button_remove_payment_'+process.env.PID; console.log('btn',id);
 await shotWithRects(p,EV+'/ibs-08-payments-row.png',{btn:{sel:`[data-test-id="${id}"]`},row:{sel:'[data-test-id="row_payment_'+process.env.PID+'"]'}},2);
 await p.click(`[data-test-id="${id}"]`); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1200);
 console.log('dialog',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,500));
 const r=await p.$('.q-dialog textarea, .q-dialog input[type="text"]'); if(r){ await r.fill('ZZAUTOTEST SV-14155 IBS reverse check'); await p.waitForTimeout(500);} 
 await shotWithRects(p,EV+'/ibs-09-reverse-dialog.png',{dlg:{sel:'.q-dialog .q-card'}},2);
 const b=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/^\s*(reverse|yes|confirm|remove|delete)\s*$/i}).last(); console.log('confirm',await b.innerText()); await b.click(); await p.waitForTimeout(3000);
 const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){console.log('second confirm'); await again.first().click(); await p.waitForTimeout(3000);} await p.waitForTimeout(3000);
 console.log('after',(await p.locator('main').innerText()).replace(/\s+/g,' ').slice(0,500)); }
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
