import { sess, call, must, HD, switchUser, raw, curWp } from './svp.mjs';
import fs from 'fs';
import crypto from 'crypto';
export { sess, call, must, HD };
export const EXEMPT='0c47b1fb-38bb-4788-8719-6900c365e34c', GST='819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b';
export const LETH='f8a8b802-7780-4b16-bf10-343caeb616b2';
const LOGF=process.env.SEEDLOG||'/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22/quickbooks/SEED-LOG.jsonl';
export function log(o){ fs.appendFileSync(LOGF, JSON.stringify({t:new Date().toISOString(),...o})+'\n'); }
const coll = r => r?.body?.data?.collection || r?.body?.data?.response?.collection || [];
let _cat=null, _canned=null;
export async function category(){ if(_cat) return _cat; const c=coll(await call('GET','/api/inventory/categories')); _cat=(c.find(x=>x.label==='Uncategorized')||c.find(x=>/^HD-Filters/.test(x.label))||c[0]).value; return _cat; }
export async function cannedNoParts(){ if(_canned) return _canned; const c=coll(await call('GET','/api/work-orders/canned-lines?limit=200')); _canned=c.find(x=>Number(x.total_parts||0)===0 && /CVIP|Inspection|Diagnos|Labor/i.test(x.canned_line_name||x.name||''))||c.find(x=>Number(x.total_parts||0)===0); return _canned; }
export async function vendor(name, tax=EXEMPT){
  const r=coll(await call('GET',`/api/parts-catalogue/vendors?search=${encodeURIComponent(name)}&limit=50`));
  const hit=r.find(v=>(v.name||'').trim()===name); if(hit) return {id:hit.id,name,existed:true};
  const b=must(await call('POST','/api/parts-catalogue/add-vendor',{name, credit_term:'Net 30', credit_limit:0, tax_id:tax, country_code:'CA', notes:'ZZAUTOTEST seeded for Ship To staging before pictures', address_1:null,address_2:null,state_or_province:null,postal_code:null,city:null,telephone:null,email:null,website:null}),'add-vendor '+name);
  const id=b?.data?.id||b?.data?.vendor_id||b?.data?.vendorId; log({op:'vendor',name,id}); return {id,name,created:true,raw:b?.data};
}
export async function customer(name){
  const r=coll(await call('GET',`/api/customers?search=${encodeURIComponent(name)}&limit=20`));
  let hit=r.find(c=>(c.name||'').trim()===name);
  let company_id=hit?.id;
  if(!company_id){ const b=must(await call('POST','/api/customers/create',{name, notes:'ZZAUTOTEST', credit_term:'Net 30'}),'customer '+name); company_id=b?.data?.id||b?.data?.company_id; log({op:'customer',name,company_id}); }
  const unit='ZZAUTOTEST '+name.slice(0,30); const myVeh=async()=>coll(await call('GET',`/api/vehicles?search=${encodeURIComponent(unit)}&limit=50`)).filter(v=>(v.unit||'')===unit);
  let veh=await myVeh();
  if(!veh.length){
    const ct=must(await call('POST','/api/contacts/create',{company_id, first_name:'ZZAUTOTEST', last_name:name.slice(0,40)}),'contact '+name);
    const contact_id=ct?.data?.id||ct?.data?.contact_id||ct?.data?.customer_id;
    const vb=must(await call('POST','/api/vehicles/create',{company_id, customer_id:contact_id, unit:'ZZAUTOTEST '+name.slice(0,30)}),'vehicle '+name);
    log({op:'vehicle',name,contact_id,vehicle:vb?.data});
    veh=await myVeh(); if(!veh.length && vb?.data) veh=[{id:vb.data.id||vb.data.vehicle_id}];
  }
  return {company_id, vehicle_id:veh[0]?.id, name};
}
export async function workOrder(custName, {wp=HD}={}){
  const c=await customer(custName);
  const b=must(await call('POST','/api/work-orders/create',{company_id:c.company_id, vehicle_id:c.vehicle_id, workplace_id:wp, start_date:new Date().toISOString().slice(0,10), is_vehicle_here:true, type:'service'}),'wo '+custName);
  const id=b?.data?.work_order_id||b?.data?.id;
  const v=await call('GET','/api/work-orders/view/'+id); const w=v.body?.data?.work_order||v.body?.data||{};
  const number=w.display_number||w.number;
  log({op:'workorder',custName,id,number}); return {id, number, customer:c};
}
export async function line(woId, status='authorized'){
  const cl=await cannedNoParts();
  const b=must(await call('POST',`/api/work-orders/${woId}/lines/create-from-canned-line`,{canned_line_id:cl.id, status}),'line');
  const line_id=b?.data?.line_id; log({op:'line',woId,line_id,status,canned:cl.canned_line_name}); return line_id;
}
export async function partReq(wo, lineId, {desc, pn, qty=1, cost, sell, vendorId, source='vendor'}){
  const body={line:lineId, work_order:wo, description:desc, quantity:qty, part_source_type:source, part_category_id:await category()};
  if(pn!==undefined && pn!==null) body.part_number=pn; if(cost!==undefined) body.cost=cost; if(sell!==undefined) body.sell_price=sell;
  const b=must(await call('POST','/api/work-orders/part/make-request',body),'make-request '+desc);
  const prid=b?.data?.id||b?.data?.part_request_id||b?.data?.request_id;
  if(vendorId){ must(await call('POST','/api/work-orders/part/change-request',{id:prid, vendor_id:vendorId}),'assign vendor '+desc); }
  log({op:'partRequest',wo,lineId,desc,pn,qty,cost,sell,prid,vendorId}); return prid;
}
export async function orderReq(prid){ const b=must(await call('POST','/api/work-orders/part/perform-request-status-action',{part_request_id:prid, action:'order'}),'order '+prid); log({op:'order',prid,resp:b?.data}); return b?.data; }
export async function woView(id){ const v=await call('GET','/api/work-orders/view/'+id); return v.body?.data; }
export async function orderView(id){ const v=await call('GET','/api/inventory/orders/'+id); return v.body?.data?.order; }
export async function findOrders(search){ return coll(await call('GET',`/api/inventory/orders?search=${encodeURIComponent(search)}&limit=50`)); }
export async function invPO(vendorId, items, note='ZZAUTOTEST'){
  const b=must(await call('POST','/api/inventory/orders/create',{vendor_id:vendorId, note, items:items.map(i=>({id:crypto.randomUUID(), is_core:false, part_number:i.pn, quantity:i.qty, price:i.cost, description:i.desc, category:i.category||null, ...(i.part_id?{part_id:i.part_id}:{})}))}),'invPO');
  const id=b?.data?.id||b?.data?.order_id||b?.data?.orderId; log({op:'invPO',vendorId,items,id,resp:b?.data}); return {id, raw:b?.data};
}
const _bins={};
export async function defaultBin(){ const wp=curWp(); if(_bins[wp]) return _bins[wp]; let b=coll(await call('GET','/api/inventory/parts?search=P550848&limit=5')); if(!b.length||!(b[0].binLocations||[]).length) b=coll(await call('GET','/api/inventory/parts?limit=50')); const hit=b.find(x=>(x.binLocations||[]).length); _bins[wp]=((hit?.binLocations||[])[0]||{}).binLocationId||null; return _bins[wp]; }
export async function receive(orderId, invNo, {qty={}, status='fulfilled', date=null, onlyItems=null, tax=0}={}){
  const o=await orderView(orderId); const bin=await defaultBin(); const items=[]; let total=0;
  for(const it of o.items||[]){
    if(onlyItems && !onlyItems.includes(it.part_number) && !onlyItems.includes(it.description)) continue;
    const q = qty[it.part_number] ?? qty[it.description] ?? Number(it.quantity_remaining ?? it.quantity_ordered ?? 0);
    if(q<=0) continue; const price=Number(it.price||0); total+=q*price;
    items.push({order_item_id:it.order_item_id, part_number:it.part_number, quantity_received:q, price, price_decimal:String(it.price_decimal??price), sell_price:String(it.sell_price??price), core_charge:'0', category:it.category, description:it.description, binLocations: bin?[{binLocationId:bin, id:bin, isDefault:true, quantity:q}]:[]});
  }
  const body={id:orderId, invoice_number:invNo, note:'ZZAUTOTEST', total:Math.round(total*100)/100, tax, items:JSON.stringify(items), invoice_date:(date||new Date()).toISOString().replace(/\.\d+Z$/,'.000Z'), order_status:status};
  const r=await call('POST','/api/inventory/orders/accept',body); log({op:'receive',orderId,invNo,status:r.status,resp:JSON.stringify(r.body).slice(0,300)});
  if(r.status>=300) throw new Error('receive '+invNo+' -> '+r.status+' '+JSON.stringify(r.body).slice(0,400)); return r.body?.data;
}
export const ORG='d55bc308-e61a-438d-b5f1-c7a73c89d49f';
let _pmap=null;
export async function permMap(){ if(_pmap) return _pmap; const d=await call('GET','/api/roles/73f72525-3d67-436b-9c1d-12677cdf9883'); _pmap={}; for(const p of d.body.data.fe_permissions) _pmap[p.code]=p.id; return _pmap; }
export async function role(name, codes, {sfd=false, ap=false, logs=false, viewMode=null}={}){
  const r=await call('GET',`/api/organizations/${ORG}/roles?search=${encodeURIComponent(name)}`); const roles=r.body?.data?.collection||r.body?.data||[];
  const hit=roles.find(x=>x.name===name); if(hit) return {id:hit.id,name,existed:true};
  const pm=await permMap(); const ids=codes.map(c=>{ if(!pm[c]) throw new Error('no perm code '+c); return pm[c]; });
  const vm = viewMode ?? (codes.includes('workOrdersView')?'full':null);
  const b=must(await call('POST','/api/roles',{name, description:'ZZAUTOTEST Ship To staging before pictures', fePermissions:ids, organization:ORG, viewMode:vm, crossToggles:{seeFinancialData:sfd, seeApArData:ap, viewHistoryLogs:logs}, templateId:null}),'role '+name);
  const r2=await call('GET',`/api/organizations/${ORG}/roles?search=${encodeURIComponent(name)}`); const id=(r2.body?.data?.collection||r2.body?.data||[]).find(x=>x.name===name)?.id;
  log({op:'role',name,codes,sfd,id}); return {id,name,created:true};
}
export async function staffList(search){ const r=await call('GET',`/api/staff?limit=100&search=${encodeURIComponent(search)}`); return r.body?.data?.collection||[]; }
export async function tester(first, last, roleId, {wp=HD, extraWp=[]}={}){
  const email=(first+'-'+last).toLowerCase().replace(/[^a-z0-9]+/g,'.')+'.zzautotest@staging.shopview.local';
  let hit=(await staffList(first)).find(s=>s.email===email);
  if(!hit){ const b=must(await call('POST','/api/iam/create',{email, first_name:first, last_name:last, role_id:roleId, workplace_id:wp, departments:['277aefa7-f8ad-4a1e-9fc1-0c5eff1c979d'], clockable:false, billable:false}),'staff '+email); log({op:'staff',email,resp:b?.data}); hit=(await staffList(first)).find(s=>s.email===email); }
  return {user_id:hit?.id, staff_id:hit?.staff_id, email, name:first+' '+last, role:hit?.role_label};
}
export async function asUser(userId, fn){ const s=await switchUser(userId); if(s.status>=300) throw new Error('switch-user '+s.status); log({op:'switchUser',userId,status:s.status,rotated:s.rotated}); try{ return await fn(raw); } finally { await raw('POST','/api/exit-switch-user',{}); await sess(); } }
export async function partSale(custName){ const c=await customer(custName); const b=must(await call('POST','/api/part-sales',{company_id:c.company_id}),'part-sale '+custName); const id=b?.data?.id||b?.data?.work_order_id||b?.data?.part_sale_id; const v=await woView(id); const number=v?.work_order?.display_number||v?.work_order?.number; log({op:'partSale',custName,id,number}); return {id, number, customer:c}; }
export async function invPart({desc, pn, cost=null, sell=null, qty=0, min=0, max=0, vendorId=null}){
  const ex=coll(await call('GET',`/api/inventory/parts?search=${encodeURIComponent(pn)}&limit=10`)).find(p=>p.part_number===pn||p.partNumber===pn);
  if(ex) return {id:ex.id, existed:true};
  const bin=await defaultBin();
  const b=must(await call('POST','/api/inventory/parts/create',{partNumber:pn, description:desc, categoryId:await category(), vendorId, manufacturerId:null, quantity:qty, cost, sellPrice:sell, coreCharge:null, environmentalCharge:null, min, max, tags:[], bins: bin?[{id:bin, quantity:qty, isDefault:true}]:[], isFixedPrice:null, isTracked:true}),'invPart '+pn);
  const id=b?.data?.id||b?.data?.partId; log({op:'invPart',pn,desc,cost,sell,qty,min,id}); return {id, raw:b?.data};
}
export async function getSettings(){ return (await call('GET','/api/organizations/settings')).body?.data; }
export async function pay(vendorId, invNo){
  const v=await call('GET',`/api/parts-catalogue/vendor/${vendorId}`); const acc=v.body?.data?.vendor?.vendor_account_id;
  const u=await call('GET',`/api/parts-catalogue/vendor/transactions/list-unpaid-by-vendor-account?accountId=${acc}&pagination[page]=1&pagination[rowsPerPage]=100`);
  const rows=u.body?.data?.response?.collection||[]; const row=rows.find(x=>x.invoice_number===invNo && !x._used);
  if(!row) throw new Error('no unpaid row '+invNo); const amt=Number(row.balance);
  const pm=(await call('GET','/api/parts-catalogue/vendor/transactions/payment-methods')).body?.data?.collection||[];
  const today=new Date().toISOString().slice(0,10);
  const body={account_id:acc, primary_id:null, ibs_batch_id:null, payment_date:today, payment_method:pm[0]?.code||pm[0]?.id, reference_number:'ZZAUTOTEST-'+invNo, description:'ZZAUTOTEST seed payment', new_credit:0,new_deposit:0,payment_amount:amt, transactions:[{...row, transaction_payment_amount:amt, index:0}], applied_deposits:[], applied_credits:[]};
  const r=await call('POST','/api/parts-catalogue/vendor/payment/create',body); log({op:'pay',invNo,amt,status:r.status,resp:JSON.stringify(r.body).slice(0,200)}); if(r.status>=300) throw new Error('pay '+r.status+' '+JSON.stringify(r.body).slice(0,300)); return {amt, txn:row.id};
}
export async function deliveries(search){ return coll(await call('GET',`/api/inventory/deliveries?search=${encodeURIComponent(search)}&limit=50`)); }
// one vendor invoice number across several POs of one vendor (the multi-PO receive)
export async function receiveMulti(orderIds, vendorId, invNo, {date=null, onlyPn=null}={}){
  const v=await call('POST','/api/inventory/orders/receive-view',{orderIds, vendorIds:[vendorId]});
  const pos=(v.body?.data?.vendors||[]).flatMap(x=>x.purchaseOrders); const items=[]; let total=0;
  for(const po of pos) for(const it of po.items){ if(onlyPn && !onlyPn.includes(it.partNumber)) continue; const q=Number(it.quantityRemaining??it.quantity??0); if(q<=0) continue; const cost=Number(it.cost??it.price??0); total+=q*cost;
    items.push({id:it.orderItemId, order_id:po.id, order_number:po.orderNumber, part_number:it.partNumber, description:it.description, part_description:it.description, quantity_ordered:Number(it.quantity??q), quantity_received:q, quantity_remaining:q, cost, price:String(cost), price_decimal:String(cost), sell_price:Number(it.sellPrice??it.sell_price??cost), part_request_id:it.partRequestId??null, line_id:it.lineId??null, work_order_id:po.workOrderId??null, vendor_id:vendorId, is_core:false, remove:false, core_charge:null, status:'waiting_to_receive'}); }
  const d=(date||new Date()); const body={invoice_number:invNo, invoice_date:d.toISOString().slice(0,10), note:'ZZAUTOTEST', tax:0, total:Math.round(total*100)/100, vendor_id:vendorId, items};
  const r=await call('POST','/api/orders/receive-requested-parts',body); log({op:'receiveMulti',orderIds,invNo,status:r.status,resp:JSON.stringify(r.body).slice(0,300)});
  if(r.status>=300) throw new Error('receiveMulti '+invNo+' '+r.status+' '+JSON.stringify(r.body).slice(0,400)+' ITEMKEYS '+JSON.stringify(pos[0]?.items?.[0]||{}).slice(0,600)); return r.body?.data;
}
export async function psLine(psId){ const r=await call('GET',`/api/work-orders/lines/${psId}`); return (r.body?.data?.collection||[])[0]?.line_id; }
export async function partSale2(custName){ const c=await customer(custName); const r=must(await call('POST','/api/part-sales',{customer_id:null, company_id:c.company_id, contact_id:null, vehicle_id:null, mileage:null, engine_hours:null, licence_plate:null, vin:null}),'part-sale '+custName); const id=(r.data||[])[0]?.id||r.data?.id; const v=await woView(id); const number=v?.work_order?.display_number; const lineId=await psLine(id); log({op:'partSale',custName,id,number,lineId}); return {id, number, lineId}; }
const RO=['internalWorkOrdersFirstEnabledAt','internalWorkOrdersFirstClosedAt','internalWorkOrdersAvailable','hasInternalCustomers','quickbooksConnectedAnyLocation','accountingHubEnabled'];
export async function setSetting(key, value, why){ const s=await getSettings(); const before=s[key]; const body={...s}; for(const k of RO) delete body[k]; body[key]=value; const r=await call('POST','/api/organizations/settings/change',body); const after=(await getSettings())[key]; log({op:'setting',key,before,value,after,status:r.status,why}); if(r.status>=300||after!==value) throw new Error('setting '+key+' '+r.status+' '+JSON.stringify(r.body).slice(0,300)); return {key,before,after,status:r.status,at:new Date().toISOString(),why}; }
