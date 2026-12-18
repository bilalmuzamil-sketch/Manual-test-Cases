// check 1: Create Invoice -> payment window -> close X -> invoice removed
import {start,seeded,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('/tmp/qa14155',{width:1600,height:1000},2); const p=s.page; const w=seeded().find(x=>x.amt==95);
const wo=async()=>(await p.$eval('[data-test-id="badge_wo_status"]',e=>e.innerText).catch(()=>'?'));
await p.goto('https://app.staging.shopview.com/workorders/'+w.id+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
console.log('before',await wo());
await shotWithRects(p,EV+'/c1-01-before.png',{btn:{sel:'[data-test-id="button_create_invoice_header"]'},status:{sel:'[data-test-id="badge_wo_status"]'}},2);
await p.click('[data-test-id="button_create_invoice_header"]');
await p.waitForSelector('.q-dialog .q-card',{timeout:30000}); await p.waitForTimeout(2500);
const dlgIds=(await s.ids()).filter(x=>/dialog|close|payment|button_make|select_payment|input_payment/i.test(x)); console.log('dlg ids',dlgIds.join(' | '));
await shotWithRects(p,EV+'/c1-02-dialog.png',{dlg:{sel:'.q-dialog .q-card'}},2);
console.log('mid',await wo());
const close=await p.$('.q-dialog [data-test-id*="close"], .q-dialog button[aria-label*="lose"]'); console.log('close found',!!close);
if(close) await close.click(); await p.waitForTimeout(5000);
console.log('after',await wo()); await shotWithRects(p,EV+'/c1-03-after.png',{status:{sel:'[data-test-id="badge_wo_status"]'},btn:{sel:'[data-test-id="button_create_invoice_header"]'}},2);
console.log(s.log.filter(x=>!/sentry|envelope|touch/.test(x)).join('\n')); await s.close();
