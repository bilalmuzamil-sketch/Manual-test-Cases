// QA lead 14 Dec 2026: "invoiced work order can be put back on approved by deleting the payment from customer -> payment for that invoice".
// Probe on staging (ZZAUTOTEST): invoice -> pay in full -> reverse (delete) the payment -> work order status? invoice kept, not void?
// then: add a line (S4-E8), change labor and invoice again (S3-13: two non-void invoices?).
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a', CANNED='ce1f2549-24a9-485c-a849-267f8918d66e';
const OUT='/home/user/Manual-test-Cases/build/technician-production/staging-records-2026-12-14/probe3-out.json'; const log=[];
const { sessCookie:S } = await login('admin'); await changeLocation(S, WP);
const A=async(m,p,b)=>{const r=await api(S,m,p,b); log.push({m,p,status:r.status,body:typeof r.body==='string'?r.body.slice(0,300):JSON.stringify(r.body).slice(0,600)}); return r;};
const custs=(await A('GET','/api/customers?limit=40')).body?.data?.collection||[];
let T=null; for(const c of custs.slice(3)){const co=(await A('GET','/api/customers/view/'+c.id)).body?.data?.company; if(!co?.contacts?.length) continue; const veh=(await A('GET',`/api/vehicles?company_id=${c.id}`)).body?.data?.collection||[]; if(veh.length){T={c,contact:co.contacts[0],veh:veh[0]};break;}}
const today=new Date().toISOString().slice(0,10);
const view=async wo=>{const v=(await A('GET','/api/work-orders/view/'+wo)).body?.data?.work_order;return {number:v?.display_number||v?.number,status:v?.status,inv:v?.is_invoice_created};};
const invs=async wo=>{const L=(await A('GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=100')).body?.data?.collection||[];return L.filter(i=>i.work_order_id===wo).map(i=>({n:i.invoice_display_number,status:i.status,total:i.total??i.amount,id:i.id||i.invoice_id}));};
const o={customer:T?.c?.name};
const wo=(await A('POST','/api/work-orders/create',{company_id:T.c.id,vehicle_id:T.veh.id,workplace_id:WP,start_date:today,is_vehicle_here:true,customer_id:T.contact.id})).body?.data?.work_order_id; o.wo=wo;
const line=(await A('POST',`/api/work-orders/${wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'})).body?.data?.line_id;
await A('POST','/api/work-orders/change-mileage',{work_order_id:wo,mileage:'123456'});
await A('POST','/api/work-orders/lines/change-story',{line_id:line,tech_story:'ZZAUTOTEST probe3',work_order_id:wo});
await A('POST','/api/work-orders/lines/change-status',{line_id:line,status:'complete'});
await A('POST','/api/work-orders/change-status',{id:wo,status:'complete'});
const inv=await A('POST','/api/invoices/create',{work_order_id:wo}); o.inv=[inv.status, inv.body?.data];
o.afterInvoice=await view(wo);
const acct=inv.body?.data?.customer_account_id; o.acct=acct;
const un=await A('GET',`/api/customer-account/list-unpaid-transaction?accountId=${acct}&openOnly=true`);
const rows=un.body?.data?.response?.collection||un.body?.response?.collection||[];
const row=rows.find(x=>x.reference_id===(inv.body?.data?.invoice_id))||rows.find(x=>String(x.invoice_display_number||'').includes(String(o.afterInvoice.number)));
o.row=row&&{id:row.id,balance:row.balance,n:row.invoice_display_number};
if(row){const amt=Number(row.balance);
 const pay=await A('POST','/api/customer-account/create-customer-payment',{account_id:acct,payment_date:today+' 12:00:00',payment_method:'CASH',reference_number:'ZZPROBE3',description:'ZZAUTOTEST probe3 payment',transactions:[{...row,transaction_payment_amount:amt}],primary_id:row.id,new_credit:0,new_deposit:0,applied_credits:[],applied_deposits:[],ibs_batch_id:null,payment_amount:amt});
 o.pay=[pay.status,JSON.stringify(pay.body).slice(0,300)];
 o.afterPay=await view(wo);
 let pid=pay.body?.data?.payment_id||pay.body?.data?.id;
 if(!pid){const pl=await A('GET',`/api/customer-payment/list?accountId=${acct}`); const c=pl.body?.data?.collection||pl.body?.data||[]; o.paylist=JSON.stringify(c).slice(0,500); const p=(Array.isArray(c)?c:[]).find(x=>(x.reference_number||'')==='ZZPROBE3'); pid=p?.id;}
 o.pid=pid;
 const rev=await A('POST','/api/customer-account/reverse-customer-payment',{id:pid}); o.rev=[rev.status,JSON.stringify(rev.body).slice(0,300)];
 o.afterReverse=await view(wo); o.invoicesAfterReverse=await invs(wo);
 // S4-E8: can a line be added now?
 const r4=await A('POST',`/api/work-orders/${wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'}); o.addLine=[r4.status,JSON.stringify(r4.body).slice(0,200)];
 o.afterAdd=await view(wo);
}
fs.writeFileSync(OUT,JSON.stringify({o,log},null,1)); console.log(JSON.stringify(o,null,1));
