// Reports -> QB Unexported: find the Payment Reverse row; step=look|retry
import {start,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const step=process.argv[2]||'look'; const RID='5d1fb285-e220-496e-bd94-b3396fdba5e2'; const s=await start('/tmp/qa14155',{width:1700,height:1000},2); const p=s.page;
await p.goto('https://app.staging.shopview.com/reports',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000);
await p.getByText('QB Unexported',{exact:true}).first().click(); await p.waitForTimeout(7000); console.log('url',p.url());
const ids=(await s.ids()).filter(x=>x.includes(RID.slice(0,8))||/retry/i.test(x)); console.log('ids',ids.slice(0,12).join(' | '));
const rowTxt=await p.evaluate(()=>{ const r=[...document.querySelectorAll('tr')].find(x=>/Payment Reverse/.test(x.innerText)&&/1-Parth/.test(x.innerText)); return r?r.innerText.replace(/\s+/g,' '):null;}); console.log('row',rowTxt);
const rsel=`tr:has-text("Payment Reverse"):has-text("1-Parth-customer")`;
const spec={row:{text:'This transaction has been deposited',closest:'tr'}}; const rb=ids.find(x=>/button_export_unexported_item_/.test(x)&&x.includes(RID.slice(0,8))); if(rb) spec.retry={sel:`[data-test-id="${rb.split('«')[0]}"]`};
await shotWithRects(p,EV+`/qb-${step}.png`,spec,2);
if(step==='retry'){ if(!rb){ const b=p.locator(rsel).first().locator('button, [role=button]'); console.log('row buttons',await b.allInnerTexts()); }
  else { await p.click(spec.retry.sel); await p.waitForTimeout(3000); if(await p.$('.q-dialog .q-card')){ console.log('dialog',(await p.$eval('.q-dialog .q-card',e=>e.innerText)).replace(/\s+/g,' ').slice(0,300)); const c=p.locator('.q-dialog .q-card button:not([disabled])').filter({hasText:/retry|confirm|yes/i}).last(); if(await c.count()) await c.click(); await p.waitForTimeout(3000); const again=p.locator('.q-dialog .q-card button').filter({hasText:/are you sure/i}); if(await again.count()){console.log('second confirm'); await again.first().click();} }
   await p.waitForTimeout(8000); const toast=await p.$$eval('.q-notification',els=>els.map(e=>e.innerText.replace(/\s+/g,' '))).catch(()=>[]); console.log('toast',JSON.stringify(toast));
   await shotWithRects(p,EV+'/qb-retry-toast.png',{toast:{sel:'.q-notification'}},2);
   await p.reload({waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000); console.log('row after',await p.evaluate(()=>{ const r=[...document.querySelectorAll('tr')].find(x=>/Payment Reverse/.test(x.innerText)&&/1-Parth/.test(x.innerText)); return r?r.innerText.replace(/\s+/g,' '):'gone';})); await shotWithRects(p,EV+'/qb-after-retry.png',{first:{sel:'tbody tr'}},2); } }
console.log(s.log.filter(x=>!/sentry|envelope|touch|restrictions/.test(x)).join('\n')); await s.close();
