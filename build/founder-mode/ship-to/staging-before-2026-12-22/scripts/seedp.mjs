import * as S from './seedlibp.mjs';
import fs from 'fs';
const HD=S.HD, SF='/tmp/claude-0/s/009377708766/scratchpad/st/state.json';
const ST=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF,'utf8')):{};
const save=()=>fs.writeFileSync(SF,JSON.stringify(ST,null,1));
const coll=r=>r.body?.data?.collection||r.body?.data||[];
await S.sess();
const today=new Date().toISOString().slice(0,10);
// canned line $100
let canned=null; for(let p=1;p<=3&&!canned;p++){ const c=coll(await S.call('GET',`/api/work-orders/canned-lines?limit=100&page=${p}`)); canned=c.find(x=>x.workplace_id===HD && x.canned_line_name==='Wheels off Driving Force'); }
console.log('canned', canned?.id, canned?.fixed_line_total);
async function cust(key, {addr=true, unit=null}={}){
  ST[key]=ST[key]||{}; const R=ST[key].records=ST[key].records||{};
  const name=`ST-S-${key} Customer`;
  if(!R.company_id){
    const ex=coll(await S.call('GET',`/api/customers?search=${encodeURIComponent(name)}&limit=20`)).find(c=>(c.name||'').trim()===name);
    if(ex) R.company_id=ex.id; else {
      const body={name, notes:'ZZAUTOTEST Ship To staging before pictures 2026-12-22', credit_term:'Net 30'};
      if(addr) Object.assign(body,{address_1:`${key.slice(-3)} ZZAUTOTEST Avenue SE`, city:'Calgary', state_or_province:'Alberta', postal_code:'T2G 0P6', country_code:'CA', telephone:'4035550'+key.slice(-3)});
      const b=S.must(await S.call('POST','/api/customers/create',body),'customer '+name); R.company_id=b?.data?.id||b?.data?.company_id; S.log({op:'customer',name,company_id:R.company_id,body});
    }
    R.customer=name; save();
  }
  if(!R.contact_id){ const ct=S.must(await S.call('POST','/api/contacts/create',{company_id:R.company_id, first_name:'ST-S-'+key, last_name:'Contact'}),'contact'); R.contact_id=ct?.data?.id||ct?.data?.contact_id||ct?.data?.customer_id; R.contact=`ST-S-${key} Contact`; S.log({op:'contact',key,contact_id:R.contact_id}); save(); }
  if(!R.vehicle_id){ const u=unit||`ST-S-${key} Unit`; const vb=S.must(await S.call('POST','/api/vehicles/create',{company_id:R.company_id, customer_id:R.contact_id, unit:u}),'vehicle'); R.vehicle_id=vb?.data?.id||vb?.data?.vehicle_id; R.asset=u; S.log({op:'vehicle',key,unit:u,id:R.vehicle_id,raw:vb?.data}); save(); }
  return R;
}
async function wo(key, slot){
  const R=ST[key].records; R.wos=R.wos||{}; if(R.wos[slot]?.id) return R.wos[slot];
  const b=S.must(await S.call('POST','/api/work-orders/create',{company_id:R.company_id, vehicle_id:R.vehicle_id, customer_id:R.contact_id, workplace_id:HD, start_date:today, is_vehicle_here:true, type:'service'}),'wo');
  const id=b?.data?.work_order_id||b?.data?.id; const v=await S.woView(id); const number=v?.work_order?.display_number||v?.work_order?.number;
  R.wos[slot]={id,number}; S.log({op:'workorder',key,slot,id,number}); save(); return R.wos[slot];
}
async function lineCanned(key, slot){
  const W=ST[key].records.wos[slot]; if(W.line_id) return W.line_id;
  const b=S.must(await S.call('POST',`/api/work-orders/${W.id}/lines/create-from-canned-line`,{canned_line_id:canned.id, status:'authorized'}),'line'); W.line_id=b?.data?.line_id; W.line=canned.canned_line_name; S.log({op:'line',key,slot,line_id:W.line_id,canned:canned.canned_line_name}); save(); return W.line_id;
}
async function invoice(key, slot){
  const W=ST[key].records.wos[slot]; if(W.invoice_id) return W;
  const r1=await S.call('POST','/api/work-orders/lines/change-story',{line_id:W.line_id, tech_story:'ZZAUTOTEST Ship To staging before pictures', work_order_id:W.id}); 
  const r2=await S.call('POST','/api/work-orders/lines/change-status',{line_id:W.line_id, status:'complete'});
  const st=[]; for(const s of ['approved','in_progress','complete']){ const r=await S.call('POST','/api/work-orders/change-status',{id:W.id,status:s}); st.push(s+':'+r.status+(r.status>=300?' '+JSON.stringify(r.body).slice(0,200):'')); }
  const r3=await S.call('POST','/api/invoices/create',{work_order_id:W.id});
  S.log({op:'invoice',key,slot,story:r1.status,lineComplete:r2.status+(r2.status>=300?' '+JSON.stringify(r2.body).slice(0,200):''),statuses:st,invoice:r3.status,resp:JSON.stringify(r3.body).slice(0,400)});
  if(r3.status<300){ W.invoice_id=r3.body?.data?.invoice_id; }
  const v=await S.woView(W.id); W.status=v?.work_order?.status; W.sub_total=v?.work_order?.sub_total; W.total=v?.work_order?.total_cost??v?.work_order?.total; save(); console.log(key,slot,JSON.stringify({st,lc:r2.status,inv:r3.status,status:W.status,sub:W.sub_total,total:W.total})); return W;
}
const RIGHTS={
 '10005785':[['customersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit','settingsApp'],true],
 '10005786':[['customersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],true],
 '10005787':[['customersView','workOrdersCreateAndEdit'],false],
 '10005788':[['customersView','customersCreateAndEdit'],false],
 '10005789':[['customersView','reportsPageAccess','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],true],
 '10005790':[['customersView','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],true],
 '10005797':[['customersView','customersCreateAndEdit'],false],
 '10005776':[['customersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit','accountingView','accountingSalesView'],true],
 '10005772':[['customersView','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],true],
};
const only=process.argv[2];
for(const [key,[codes,sfd]] of Object.entries(RIGHTS)){
  if(only && only!==key) continue;
  ST[key]=ST[key]||{};
  if(!ST[key].tester){ const r=await S.role(`ST-S-${key} Role`, codes, {sfd}); const t=await S.tester(`ST-S-${key}`,'Tester', r.id); ST[key].role={id:r.id,name:`ST-S-${key} Role`,codes,seeFinancialData:sfd}; ST[key].tester=t; save(); console.log('tester',key,t.email,t.user_id); }
  await cust(key,{});
  if(['10005785','10005790','10005776','10005772'].includes(key)){ await wo(key,'A'); await lineCanned(key,'A'); await invoice(key,'A'); }
  if(key==='10005789'){ for(const s of ['A','B']){ await wo(key,s); await lineCanned(key,s); await invoice(key,s); } }
  if(key==='10005787'){ await wo(key,'A'); await lineCanned(key,'A'); }
}
save(); console.log('done');
