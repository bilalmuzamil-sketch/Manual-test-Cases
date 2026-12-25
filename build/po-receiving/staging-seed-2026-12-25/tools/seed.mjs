import * as S from './seedlib.mjs'; import fs from 'fs';
const ST=JSON.parse(fs.readFileSync('state.json','utf8')); const save=()=>fs.writeFileSync('state.json',JSON.stringify(ST,null,1));
await S.sess(); const g=await S.getSettings(); if(g.requireOrderingParts!==true) throw new Error('ordering setting is '+g.requireOrderingParts);
const wo=async(k,status,parts)=>{ const w=await S.workOrder(k+' Customer'); const l=await S.line(w.id,status); const out=[]; for(const p of parts) out.push({...p,prid:await S.partReq(w.id,l,p)}); return {workOrder:w.number,workOrderId:w.id,lineId:l,parts:out}; };
const V=async n=>(await S.vendor(n)).id;
const J={
 'PR-S15-S06':async()=>{ const id='b12cdc04-8502-409d-9405-598fb6964ed9', line='aee5f11e-8e28-43af-8a42-b86b9586df88'; const r=await S.call('POST','/api/work-orders/lines/change-status',{line_id:line,status:'authorized'}); S.log({op:'authorizePartSale',id,status:r.status,resp:JSON.stringify(r.body).slice(0,200)}); if(r.status>=300) throw new Error(r.status+JSON.stringify(r.body).slice(0,300)); const w=(await S.woView(id)).work_order; return {partSale:w.display_number,partSaleId:id,status:w.status}; },
 'PR-TP-D-05':async()=>{ const v=await V('PR-TP-D-05 Vendor'); return wo('PR-TP-D-05','authorized',[{desc:'PR-TP-D-05-A',pn:'PR-TP-D-05-A',qty:3,cost:25,sell:40,vendorId:v}]); },
 'PR-TP-D-06':async()=>{ const v=await V('PR-TP-D-06 Vendor'); return wo('PR-TP-D-06','authorization_required',[{desc:'PR-TP-D-06-REQ',pn:'PR-TP-D-06-REQ',qty:1},{desc:'PR-TP-D-06-QUO',pn:'PR-TP-D-06-QUO',qty:1,cost:25,sell:40,vendorId:v}]); },
 'PR-TP-D-07':async()=>wo('PR-TP-D-07','authorized',[{desc:'PR-TP-D-07-A',pn:'PR-TP-D-07-A',qty:1,cost:15,sell:25}]),
 'PR-TP-D-08':async()=>{ const v=await V('PR-TP-D-08 Vendor'); const codes=['vendorOrderManagementView','vendorOrderManagementCreateAndEdit','workOrdersView','woOrderParts'];
   const rb=await S.role('PR-TP-D-08 Role',codes,{sfd:true}); const b=await S.tester('PR-TP-D-08','Buyer',rb.id), c=await S.tester('PR-TP-D-08','Receiver',rb.id);
   const w=await wo('PR-TP-D-08','authorized',[{desc:'PR-TP-D-08-HOSE',pn:'PR-TP-D-08-HOSE',qty:4,cost:25,sell:40,vendorId:v}]);
   const o=await S.asUser(b.user_id,()=>S.orderReq(w.parts[0].prid)); w.order=o; const oid=o?.orderId||o?.order_id; await S.asUser(c.user_id,()=>S.receive(oid,'PR-TP-D-08-INV',{qty:{'PR-TP-D-08-HOSE':1},status:'ordered'})); return {...w,role:rb,buyer:b,receiver:c,orderId:oid}; },
 'PR-TP-D-11':async()=>{ const v=await V('PR-TP-D-11 Vendor'); const r=await S.role('PR-TP-D-11 Role',['vendorOrderManagementView','vendorOrderManagementCreateAndEdit','vendorOrderManagementDelete'],{sfd:true}); const t=await S.tester('PR-TP-D-11','Tester',r.id); ST['PR-TP-D-11']={tester:t};
   const po=await S.invPO(v,[{pn:'PR-TP-D-11 Belt',desc:'PR-TP-D-11 Belt',qty:2,cost:15}]); await S.receive(po.id,'PR-TP-D-11-INV',{qty:{'PR-TP-D-11 Belt':1},status:'ordered'}); return {orderId:po.id,vendorId:v,role:r}; },
 'PR-A2-27':async()=>{ const v=await V('PR-A2-27 Vendor'); const w=await wo('PR-A2-27','authorized',[{desc:'PR-A2-27 Filter',pn:'PR-A2-27-FL',qty:2,cost:20,sell:30,vendorId:v}]); const o=await S.orderReq(w.parts[0].prid); w.orderId=o?.orderId||o?.order_id; await S.receive(w.orderId,'PR-A2-27-INV',{status:'fulfilled'}); return {...w,vendorId:v}; },
};
const want=process.argv[2].split(',');
for(const k of want){ if(ST[k]?.records){ console.log(k,'already'); continue; } try{ const r=await J[k](); ST[k]={...(ST[k]||{}),records:r,at:new Date().toISOString()}; save(); console.log('OK',k,JSON.stringify(r).slice(0,420)); }catch(e){ console.log('FAIL',k,String(e).slice(0,500)); break; } }
