// Probe on staging (disposable, ZZAUTOTEST): can the server put a work order into the three states today's UI forbids?
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a', CANNED='ce1f2549-24a9-485c-a849-267f8918d66e';
const LOG='/tmp/claude-0/s/009377708766/scratchpad/stg/probe-log.json'; const log=[];
const { sessCookie:S } = await login('admin'); await changeLocation(S, WP);
const A=async(m,p,b)=>{const r=await api(S,m,p,b); log.push({m,p,b,status:r.status,body:typeof r.body==='string'?r.body.slice(0,300):JSON.stringify(r.body).slice(0,500)}); return r;};
const custs=(await A('GET','/api/customers?limit=40')).body?.data?.collection||[];
let T=null; for(const c of custs.slice(3)){const co=(await A('GET','/api/customers/view/'+c.id)).body?.data?.company; if(!co?.contacts?.length) continue; const veh=(await A('GET',`/api/vehicles?company_id=${c.id}`)).body?.data?.collection||[]; if(veh.length){T={c,contact:co.contacts[0],veh:veh[0]};break;}}
await A('POST','/api/work-orders/delete',{work_order_id:'62e7c076-b2fd-4266-9799-a841d3939a57'});
const today=new Date().toISOString().slice(0,10);
async function makeInvoiced(tag){
  const wo=(await A('POST','/api/work-orders/create',{company_id:T.c.id,vehicle_id:T.veh.id,workplace_id:WP,start_date:today,is_vehicle_here:true,customer_id:T.contact.id})).body?.data?.work_order_id;
  const line=(await A('POST',`/api/work-orders/${wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'})).body?.data?.line_id;
  await A('POST','/api/work-orders/change-mileage',{work_order_id:wo,mileage:'123456'});
  await A('POST','/api/work-orders/lines/change-story',{line_id:line,tech_story:'ZZAUTOTEST probe '+tag,work_order_id:wo});
  await A('POST','/api/work-orders/lines/change-status',{line_id:line,status:'complete'});
  await A('POST','/api/work-orders/change-status',{id:wo,status:'complete'});
  const inv=await A('POST','/api/invoices/create',{work_order_id:wo});
  return {wo,line,inv:inv.body?.data?.invoice_id||inv.body?.data?.id,invStatus:inv.status};
}
const view=async wo=>{const v=(await A('GET','/api/work-orders/view/'+wo)).body?.data?.work_order;return {number:v?.number,status:v?.status,inv:v?.is_invoice_created};};
const out={};
const w1=await makeInvoiced('reopen'); out.w1={...w1,after_invoice:await view(w1.wo)};
for(const st of ['authorized','estimate','in_progress']){ const r=await A('POST','/api/work-orders/change-status',{id:w1.wo,status:st}); out.w1['reopen_'+st]=[r.status,JSON.stringify(r.body).slice(0,200)]; if(r.status<300) break; }
const r2=await A('POST','/api/work-orders/lines/change-status',{line_id:w1.line,status:'authorized'}); out.w1.line_uncomplete=[r2.status,JSON.stringify(r2.body).slice(0,200)];
out.w1.after_reopen=await view(w1.wo);
const r3=await A('POST','/api/invoices/create',{work_order_id:w1.wo}); out.w1.second_invoice=[r3.status,JSON.stringify(r3.body).slice(0,200)];
const r4=await A('POST',`/api/work-orders/${w1.wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'}); out.w1.add_line_after_invoice=[r4.status,JSON.stringify(r4.body).slice(0,200)];
const r5=await A('POST','/api/work-orders/lines/create',{work_order_id:w1.wo,canned_line_id:CANNED,status:'authorized'}); out.w1.add_line2=[r5.status,JSON.stringify(r5.body).slice(0,200)];
out.w1.final=await view(w1.wo);
const inv=(await A('GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=50')).body?.data?.collection||[];
out.w1.invoices=inv.filter(i=>i.work_order_id===w1.wo).map(i=>[i.invoice_display_number,i.status]);
fs.writeFileSync(LOG,JSON.stringify({out,log},null,1)); console.log(JSON.stringify(out,null,1));
