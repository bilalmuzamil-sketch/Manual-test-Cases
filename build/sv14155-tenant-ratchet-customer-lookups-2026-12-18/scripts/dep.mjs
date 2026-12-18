// C1: New Deposit on an un-invoiced work order (Finance tab). args: woNumber amount tag
import {start,seeded,EV,pickMethod} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,, num, amt, tag]=process.argv; const w=seeded().find(x=>x.number===num);
const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/workorders/'+w.id+'/finance',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
await shotWithRects(p,EV+`/${tag}-dep-00-finance.png`,{btn:{sel:'[data-test-id="button_new_deposit"]'}},2);
await p.click('[data-test-id="button_new_deposit"]'); await p.waitForSelector('.q-dialog .q-card',{timeout:15000}); await p.waitForTimeout(1500);
console.log('dlg ids',(await s.ids()).filter(x=>/deposit|amount|method|confirm|make|input|select/.test(x)&&!/nav|clock|search/.test(x)).join(' | '));
console.log('text',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,500));
await p.fill('[data-test-id="input_create_deposit_amount"]',amt); await p.fill('[data-test-id="input_create_deposit_memo"]','ZZAUTOTEST SV-14155 deposit');
await p.locator('[data-test-id="select_create_deposit_payment_method"]').click(); await p.waitForTimeout(1000); const opts=(await p.locator('.q-menu .q-item').allInnerTexts()).map(x=>x.trim()); await p.locator('.q-menu .q-item').nth(opts.indexOf('Cash')).click(); await p.waitForTimeout(800);
await p.waitForTimeout(800); await shotWithRects(p,EV+`/${tag}-dep-01-dialog.png`,{dlg:{sel:'.q-dialog .q-card'}},2);
const btn=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/save|create|take|record|confirm|make|deposit/i}).last(); console.log('btn',await btn.count(),await btn.innerText().catch(()=>''));
if(process.env.GO && await btn.count()){ await btn.click(); await p.waitForTimeout(5000);} 
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
