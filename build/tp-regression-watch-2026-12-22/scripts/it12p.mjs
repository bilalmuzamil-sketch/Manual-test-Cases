import fs from 'fs'; import {boot} from './a.mjs'; import {BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
const stg=JSON.parse(fs.readFileSync(EV+'/stg-item12-old-endpoints.json','utf8'))['/api/pricing-rules/change-matrix'];
let hit=0; await p.route('**/api/pricing-rules/change-matrix',async route=>{ hit++; await route.fulfill({status:stg.status,contentType:'application/json',body:JSON.stringify(stg.body)}); });
const before=(await s.A('GET','/api/pricing-rules/list?')).j.data.collection.find(m=>m.is_default);
await p.goto(BASE+'/administration/pricing',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
await p.click(`[data-test-id="button_edit_matrix_${before.id}"]`); await p.waitForTimeout(2500);
const d0=await p.evaluate(()=>document.querySelector('.q-dialog')?.innerText.replace(/\s+/g,' ')); await p.click('[data-test-id="button_save_close"]'); let toast=''; for(let i=0;i<20;i++){ await p.waitForTimeout(300); toast=await p.evaluate(()=>[...document.querySelectorAll('.q-notification, .q-notifications__list *, [role=alert]')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean).join(' | ')); if(toast) break; }
const d1=await p.evaluate(()=>document.querySelector('.q-dialog')?.innerText.replace(/\s+/g,' ')); L('dialog text changed:',d0!==d1, d0!==d1?('after: '+d1.slice(0,300)):'');
const dlg=await p.evaluate(()=>!!document.querySelector('.q-dialog'));
L('intercepted saves',hit,'| toast shown:',JSON.stringify(toast),'| edit window still open:',dlg);
await shotWithRects(p,EV+'/prod-item12-old-screen-message.png',{msg:{text:'Min cost is a required field'},dlg:{sel:'.q-dialog .q-card'}},2).catch(e=>L('shot',e.message));
await p.unroute('**/api/pricing-rules/change-matrix');
const after=(await s.A('GET','/api/pricing-rules/list?')).j.data.collection.find(m=>m.is_default); L('prod default matrix unchanged:',JSON.stringify(after)===JSON.stringify(before));
await s.close();
