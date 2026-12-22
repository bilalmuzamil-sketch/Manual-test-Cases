import {boot,obs,saveObs,st,saveSt} from './L.mjs';
const H=await boot(); const o=obs(); const S=st(); const p=H.p; const X='/tmp/claude-0/s/009377708766/scratchpad/qa13430/x';
if(!S.woB.discount){ let r=await H.call('POST','/work-orders/adjustments/add',{workOrderId:S.woB.id,kind:'discount',name:'ZZAUTOTEST discount larger than subtotal',calculationType:'flat',amount:500,scope:'whole_wo',taxable:false});
  if(r.status>=300) r=await H.call('POST','/work-orders/adjustments/add',{work_order_id:S.woB.id,kind:'discount',name:'ZZAUTOTEST discount larger than subtotal',calculation_type:'flat',amount:500,scope:'whole_wo',taxable:false});
  S.woB.discount={status:r.status,resp:JSON.stringify(r.body).slice(0,300)}; saveSt(S); o.seed.push({t:new Date().toISOString(),op:'discount',key:'woB',...S.woB.discount}); saveObs(o); console.log('discount',JSON.stringify(S.woB.discount)); }
await H.go(`/workorders/${S.woB.id}/finance`,7000); await p.screenshot({path:X+'/woB-finance.png',fullPage:true});
console.log('woB finance', (await p.evaluate(()=>document.querySelector('main')?.innerText||'')).replace(/\n+/g,' | ').slice(0,700));
await H.go(`/workorders/${S.woA.id}/lines`,7000);
await p.locator('[data-test-id=select_ship_to]').click(); await H.wait(1200);
await p.locator('[data-test-id=item_ship_to_add_address]').click(); await H.wait(2500);
const f=await p.evaluate(()=>{ const d=document.querySelector('.q-dialog'); if(!d) return null; return {title:(d.querySelector('.q-card__section, h1,h2,h3,.text-h6')||{}).innerText, inputs:[...d.querySelectorAll('input,textarea')].map(i=>({tid:i.getAttribute('data-test-id')||i.closest('[data-test-id]')?.getAttribute('data-test-id'),aria:i.getAttribute('aria-label'),label:i.closest('label')?.innerText.replace(/\s+/g,' ').trim().slice(0,60),type:i.type,val:i.value})), buttons:[...d.querySelectorAll('button')].map(b=>(b.getAttribute('data-test-id')||'')+' = '+b.innerText.replace(/\s+/g,' ').trim())}; });
await p.screenshot({path:X+'/addaddress.png'}); console.log(JSON.stringify(f,null,1).slice(0,3500));
await H.b.browser.close();
