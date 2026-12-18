// Create Invoice on screen, capture payment window, then close it. args: woNumber tag
import {start,seeded,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,, num, tag]=process.argv; const w=seeded().find(x=>x.number===num); const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/workorders/'+w.id+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
await p.click('[data-test-id="button_create_invoice_header"]'); await p.waitForSelector('.q-dialog .q-card',{timeout:30000}); await p.waitForTimeout(2500);
console.log('text',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,700));
await shotWithRects(p,EV+`/${tag}-inv-01-dialog.png`,{dlg:{sel:'.q-dialog .q-card'},src:{sel:'[data-test-id="card_payment_sources"]'},amt:{sel:'[data-test-id="text_payment_amount"]'}},2);
await p.click('[data-test-id="button_close_payment_dialog"]'); await p.waitForTimeout(5000);
console.log('status',await p.$eval('[data-test-id="badge_wo_status"]',e=>e.innerText).catch(()=>'?'));
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions|estimate/.test(x)).join('\n')); await s.close();
