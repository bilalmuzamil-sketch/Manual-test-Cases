// Item 3: a part with no sell price through add / move / category change / save canned line / receive / split
import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const E=PROD?'prod':'stg', WP=PROD?'555206ea-2a33-4ca1-a29a-5431b0f7648c':'b3c8c820-f815-4cf1-8938-10956c5ee71a', COMP=PROD?'ac451dff-502d-4852-9587-49fa0e73369e':'9a07fe86-a669-4559-8e0d-6ed30df2e8f3';
const s=await boot(WP); const p=s.page; const A=s.A; const L=(...a)=>console.log(...a); const out=[];
const errs=[]; p.on('response',async r=>{ if(/\/api\//.test(r.url())&&r.status()>=400&&!/sentry/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,160)}catch(e){} errs.push(r.status()+' '+r.request().method()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+b);} });
const veh=((await A('GET','/api/vehicles?company_id='+COMP)).j.data.collection)[0];
const wo=(await A('POST','/api/work-orders/create',{company_id:COMP,vehicle_id:veh.id,workplace_id:WP,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true})); let W=wo.j.data?.id||wo.j.data?.work_order_id||wo.j.id; L('wo',wo.status,W,JSON.stringify(wo.j).slice(0,100));
const lt=(await A('GET','/api/labour-types')).j.data; const lab=(lt.collection||lt)[0];
for(const n of ['ZZAUTOTEST TP item3 line A','ZZAUTOTEST TP item3 line B']){ const r=await A('POST','/api/work-orders/lines/create',{work_order_id:W,line_name:n,status:'authorized',labour_type_id:lab.id||lab.value,labour_rate:100,tech_time:1,time_estimate:1,is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true}); L('line',r.status,JSON.stringify(r.j).slice(0,120)); }
const lines=async w=>(await A('GET','/api/work-orders/lines/'+w)).j.data.collection;
let ls=await lines(W); const LA=ls.find(x=>/line A/.test(x.line_name)).line_id, LB=ls.find(x=>/line B/.test(x.line_name)).line_id; const WON=ls[0].work_order_display_number; L('WO',WON);
const PN='ZZ3N'+String(Date.now()).slice(-6);
const reqs=async w=>(await A('GET',`/api/work-orders/${w}/parts/list-requests-by-line?search=`)).j.data.collection.flatMap(l=>l.part_requests.map(x=>({...x,_line:l.line_id||l.id})));
const screenRow=async w=>{ await p.goto(BASE+'/workorders/'+w+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="line_title"]',{timeout:90000}); await p.waitForTimeout(2500); return p.evaluate(pn=>{const tr=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(pn)); return tr?tr.innerText.replace(/\s+/g,' ').trim():'(part row not on this work order)';},PN); };
const R=async(step,w)=>{ const pr=(await reqs(w)).find(x=>x.part_number===PN); const tot=(await lines(w)).reduce((a,x)=>a+Number(x.total_cost||0),0); const row=await screenRow(w);
  const rec={step,cost:pr?.cost,sell:pr?.sell_price,cat:pr?.part_category_name||pr?.part_category_id,status:pr?.status,line:pr?(pr._line===LA?'A':pr._line===LB?'B':pr._line):'-',woLinesTotal:tot.toFixed(2),screen:row,errors:errs.splice(0).join(' || ')}; out.push(rec); L(JSON.stringify(rec)); return pr; };
// 1 add on screen: quick Add Part row, no cost, no sell price
await p.goto(BASE+'/workorders/'+W+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_add_part"]',{timeout:90000}); await p.waitForTimeout(2000);
await p.locator('[data-test-id="button_add_part"]').first().click(); await p.waitForTimeout(1500);
const ids=await p.$$eval('[data-test-id*="inline_part"]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id'))); L('inline ids',ids.join(','));
const fill=async(id,v)=>{ const el=p.locator(`[data-test-id="${id}"]`).first(); if(!(await el.count())) return L('missing',id); const inp=(await el.evaluate(e=>e.tagName))==='INPUT'?el:el.locator('input').first(); await inp.click(); await inp.fill(v); await p.waitForTimeout(500); };
{ const sel=p.locator('[data-test-id="select_inline_part_number"]'); await sel.click(); await p.keyboard.type(PN); await p.waitForTimeout(1500); await p.keyboard.press('Enter'); await p.waitForTimeout(1000); }
const di=ids.find(x=>/description/.test(x)); if(di) await fill(di,'ZZAUTOTEST TP item3 no price'); await fill('input_inline_part_quantity','1');
await p.screenshot({path:EV+`/${E}-item3-before-add.png`}); L('row before save',(await p.evaluate(()=>document.querySelector('[data-test-id="inline_part_row"]')?.innerText.replace(/\s+/g,' '))),'| save disabled',await p.locator('[data-test-id="button_save_inline_part"]').isDisabled());
await p.locator('[data-test-id="button_save_inline_part"]').click(); await p.waitForTimeout(4000); L('add toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
let pr=await R('1 added (no cost, no sell price)',W);
// 2 move to line B
const mv=await A('POST','/api/work-orders/part-request/move-to-line',{part_request_id:pr.id,target_line_id:LB}); L('move',mv.status,JSON.stringify(mv.j).slice(0,120)); pr=await R('2 moved to line B',W);
// 3 change category
const cats=(await A('GET','/api/inventory/categories')).j.data.collection; const cat=cats.find(c=>!/uncateg/i.test(c.label)&&!/zz/i.test(c.label))||cats[1];
const cc=await A('POST','/api/work-orders/part/change-request',{id:pr.id,part_category_id:cat.value}); L('category ->',cat.label,cc.status,JSON.stringify(cc.j).slice(0,140)); pr=await R('3 category changed to '+cat.label,W);
// 4 save line B as canned line, on screen
await p.goto(BASE+'/workorders/'+W+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector(`[data-test-id="line_number_${LB}"]`,{timeout:90000}); await p.waitForTimeout(2000);
const cnet=[]; const h=async r=>{ if(/canned/i.test(r.url())&&r.request().method()!=='GET'){ let b=''; try{b=(await r.text()).slice(0,200)}catch(e){} cnet.push(r.status()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.request().postData()||'').slice(0,300)+' -> '+b);} }; p.on('response',h);
await p.locator(`[data-test-id="line_number_${LB}"]`).click(); await p.waitForTimeout(1500);
const sc=p.locator('.q-menu .q-item').filter({hasText:/save as canned line/i}).first(); L('canned menu item',await sc.count());
if(await sc.count()){ await sc.click(); await p.waitForTimeout(2500); L('canned dialog',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,300))));
  const nm=p.locator('.q-dialog input[type=text]').first(); if(await nm.count()){ await nm.fill('ZZAUTOTEST TP item3 canned '+PN); }
  const sb=p.locator('.q-dialog button').filter({hasText:/save|create/i}).last(); if(await sb.count()){ await sb.click(); await p.waitForTimeout(3500); }
  L('canned toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | '))); }
p.off('response',h); L('canned writes',cnet.join('\n'));
const cr=((await A('GET','/api/work-orders/canned-lines?search='+PN)).j.data?.collection||[])[0]; L('canned line',cr?.id,'parts',cr?.total_parts);
let ctext='(not opened)'; if(cr){ await p.goto(BASE+'/administration/canned-lines/'+cr.id,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000); ctext=await p.evaluate(pn=>{const t=(document.querySelector('.q-dialog')||document.querySelector('main')||document.body).innerText.replace(/\s+/g,' '); const i=t.indexOf(pn); return i<0?('PN not on page: '+t.slice(0,200)):t.slice(Math.max(0,i-40),i+160);},PN); await p.screenshot({path:EV+`/${E}-item3-canned.png`}); }
out.push({step:'4 saved as canned line',canned:cr?('parts='+cr.total_parts+' | screen: '+ctext):'not found',errors:errs.splice(0).join(' || ')}); L(JSON.stringify(out[out.length-1]));
// 5 order and receive with no cost, on screen
const ven=((await A('GET','/api/parts-catalogue/vendors?limit=5')).j.data?.collection||[])[0]; const vv=await A('POST','/api/work-orders/part/change-request',{id:pr.id,vendor_id:ven.id}); L('vendor',ven.name,vv.status);
const o=await A('POST','/api/work-orders/part/perform-request-status-action',{part_request_id:pr.id,action:'order'}); const PO=o.j.data?.orderId; L('order',o.status,PO); pr=await R('5a ordered',W);
await p.goto(BASE+`/order/${PO}?receive=1&workOrderId=${W}`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
const rids=await p.$$eval('[data-test-id]',e=>e.filter(x=>x.offsetParent).map(x=>x.getAttribute('data-test-id')).filter(x=>/input_(invoice|cost|qty)_|button_receive_po_/.test(x))); L('receive ids',rids.join(','));
const inv=rids.find(x=>x.startsWith('input_invoice_')); if(inv){ const el=p.locator(`[data-test-id="${inv}"]`); const i=(await el.evaluate(e=>e.tagName))==='INPUT'?el:el.locator('input'); await i.fill('ZZ3INV'+PN.slice(-6)); }
const cost=rids.find(x=>x.startsWith('input_cost_')); if(cost) L('receive cost box shows',await p.locator(`[data-test-id="${cost}"]`).evaluate(e=>(e.tagName==='INPUT'?e:e.querySelector('input')).value));
const rb=rids.find(x=>x.startsWith('button_receive_po_')); if(rb){ await p.click(`[data-test-id="${rb}"]`); await p.waitForTimeout(5000); }
L('receive toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
pr=await R('5b received with no cost',W);
// 6 split line B to a new work order
const sp=await A('POST','/api/work-orders/split',{work_order_id:W,ids:[LB]}); const W2=sp.j.data?.id; L('split',sp.status,W2); pr=await R('6 after split (new work order)',W2||W);
fs.writeFileSync(EV+`/${E}-item3.json`,JSON.stringify({W,W2,WON,PN,out},null,1));
await p.screenshot({path:EV+`/${E}-item3-final.png`}); await s.close();
