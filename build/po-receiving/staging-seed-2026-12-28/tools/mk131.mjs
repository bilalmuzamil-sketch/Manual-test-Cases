// one work order with an older PO (received in full) and a newer PO (not received), for PR-F6-1-31
import * as S from './seedlib.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/rec131.json'; const r=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{}; const save=()=>fs.writeFileSync(F,JSON.stringify(r,null,1));
await S.sess(); const K='PR-F6-1-31';
r.vendor??=(await S.vendor(K+' Vendor')).id; save();
if(!r.wo){ const w=await S.workOrder(K+' Customer'); r.wo=w.id; r.number=w.number; save(); }
r.line??=await S.line(r.wo); save();
if(!r.pr1){ r.pr1=await S.partReq(r.wo,r.line,{desc:K+' Belt',pn:K+'-BELT',qty:1,cost:30,sell:45,vendorId:r.vendor}); save(); }
if(!r.o1){ r.o1=await S.orderReq(r.pr1); save(); }
const L=async()=>(await S.findOrders(r.number)).map(o=>({id:o.id,number:o.order_number||o.number||o.display_number,status:o.status||o.order_status,created:o.created_at||o.date}));
let l=await L(); console.log('after first order',r.number,JSON.stringify(r.o1).slice(0,300),JSON.stringify(l));
if(!r.rec1){ r.po1=r.o1?.order_id||r.o1?.orderId||l[0]?.id; save(); r.rec1=await S.receive(r.po1,K+'-INV1')||true; save(); }
if(!r.pr2){ r.pr2=await S.partReq(r.wo,r.line,{desc:K+' Filter',pn:K+'-FILTER',qty:1,cost:20,sell:30,vendorId:r.vendor}); save(); }
if(!r.o2){ r.o2=await S.orderReq(r.pr2); save(); }
l=await L(); console.log('after second order',JSON.stringify(r.o2).slice(0,300),JSON.stringify(l));
for(const id of new Set([r.po1,r.o2?.order_id||r.o2?.orderId,...l.map(x=>x.id)].filter(Boolean))){ const o=await S.orderView(id); console.log(id,o?.order_number||o?.number,o?.status,JSON.stringify((o?.items||[]).map(i=>[i.description,i.quantity_ordered??i.quantity,i.quantity_received,i.quantity_remaining,i.price]))); }
