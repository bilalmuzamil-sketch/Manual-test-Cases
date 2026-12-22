import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
const lst=(await s.A('GET','/api/pricing-rules/list?')).j.data.collection; const def=lst.find(m=>m.is_default); fs.writeFileSync(EV+'/prod-item6-default-matrix-before.json',JSON.stringify(def,null,1)); L('default before',JSON.stringify(def));
await p.goto(BASE+'/administration/pricing',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
await p.click(`[data-test-id="button_edit_matrix_${def.id}"]`); await p.waitForTimeout(3000);
L('dialog',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,600))));
L('ids',(await p.$$eval('.q-dialog [data-test-id]',e=>e.map(x=>x.getAttribute('data-test-id')))).join(' '));
await p.screenshot({path:EV+'/prod-item6-default-edit.png'});
await s.close();
