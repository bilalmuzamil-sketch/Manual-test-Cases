// IBS Batches: step=create (tick rows, ⋮ Create Batch)
import {start,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const step=process.argv[2]; const s=await start('/tmp/qa14155',{width:1600,height:1100},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/reports/batch-transactions',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
const tickRow=async(txt)=>{ const r=txt==='MUDCREDIT'? p.locator('tr',{hasText:'Mud V10-04 C7'}).filter({hasText:'Credit'}).first() : p.locator('tr',{hasText:txt}).first(); console.log('row',(await r.innerText()).replace(/\s+/g,' ')); await r.locator('.q-checkbox').first().click(); await p.waitForTimeout(500); };
const tab=async(name)=>{ await p.locator('.q-tab, a, div',{hasText:new RegExp('^'+name+'$')}).first().click(); await p.waitForTimeout(4000); };
if(step==='create'){
 for(const n of (process.env.ROWS||'INV-S2-46096,INV-S2-46097,INV-S2-46098').split(',')) await tickRow(n);
 await shotWithRects(p,EV+'/'+(process.env.SHOT||'ibs-01-ticked')+'.png',{r1:{text:'INV-S2-46098',closest:'tr'}},2);
 await p.locator('thead .q-btn, thead [class*="more"], thead i',{hasText:'more_vert'}).first().click(); await p.waitForTimeout(1000);
 console.log('menu',(await p.locator('.q-menu').allInnerTexts()).join('/').replace(/\s+/g,' '));
 await p.locator('.q-menu .q-item',{hasText:/create batch/i}).first().click(); await p.waitForTimeout(3000);
 if(await p.$('.q-dialog .q-card')){ console.log('dialog',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,300)); const b=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/create|confirm|yes/i}).last(); await b.click(); await p.waitForTimeout(3000); const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){console.log('second confirm'); await again.first().click(); await p.waitForTimeout(3000);} }
}
if(step==='sent'){ await tab('Sent'); console.log((await p.locator('main').innerText()).replace(/\s+/g,' ').slice(0,1500)); console.log((await s.ids()).filter(x=>/batch|remove|pay/.test(x)&&!/nav/.test(x)).slice(0,40).join(' | ')); await p.screenshot({path:EV+'/x-sent.png'}); }
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
