import * as S from './seedlib.mjs'; import fs from 'fs';
const SF='state.json'; const ST=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(ST,null,1));
const coll=r=>r.body?.data?.collection||r.body?.data||[];
await S.sess(); const key='10005786'; ST[key]=ST[key]||{};
if(!ST[key].tester){ const r=await S.role(`ST-S-${key} Role`,['customersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],{sfd:true}); ST[key].role={id:r.id,name:`ST-S-${key} Role`,codes:['customersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'],seeFinancialData:true}; ST[key].tester=await S.tester(`ST-S-${key}`,'Tester',r.id); save(); }
const R=ST[key].records=ST[key].records||{}; const name=`ST-S-${key} Customer`;
if(!R.company_id){ const body={name, notes:'ZZAUTOTEST Ship To staging before pictures 2026-12-22', credit_term:'Net 30', address_1:'786 ZZAUTOTEST Avenue SE', city:'Calgary', state_or_province:'Alberta', postal_code:'T2G 0P6', country_code:'CA', telephone:'4035550786', shop_supplies_charge:0, max_shop_supplies_charge:0, min_shop_supplies_charge:0};
  const b=S.must(await S.call('POST','/api/customers/create',body),'cust'); R.company_id=b?.data?.id||b?.data?.company_id; R.customer=name; S.log({op:'customer',name,company_id:R.company_id,body}); save(); }
if(!R.contact_id){ const ct=S.must(await S.call('POST','/api/contacts/create',{company_id:R.company_id, first_name:'ST-S-'+key, last_name:'Contact'}),'contact'); R.contact_id=ct?.data?.id||ct?.data?.contact_id||ct?.data?.customer_id; R.contact=`ST-S-${key} Contact`; save(); }
if(!R.vehicle_id){ const vb=S.must(await S.call('POST','/api/vehicles/create',{company_id:R.company_id, customer_id:R.contact_id, unit:`ST-S-${key} Unit`}),'veh'); R.vehicle_id=vb?.data?.id||vb?.data?.vehicle_id; R.asset=`ST-S-${key} Unit`; save(); }
R.wos=R.wos||{};
if(!R.wos.A){ const b=S.must(await S.call('POST','/api/work-orders/create',{company_id:R.company_id, vehicle_id:R.vehicle_id, customer_id:R.contact_id, workplace_id:S.HD, start_date:new Date().toISOString().slice(0,10), is_vehicle_here:true, type:'service'}),'wo'); const id=b?.data?.work_order_id||b?.data?.id; const v=await S.woView(id); R.wos.A={id, number:v?.work_order?.display_number}; S.log({op:'workorder',key,id,number:R.wos.A.number}); save(); }
const W=R.wos.A;
if(!W.line_id){ const r=await S.call('POST','/api/work-orders/lines/create',{work_order_id:W.id, line_name:'ST-S-10005786 Part line', description:'ZZAUTOTEST part only, no labor', status:'authorized', time_estimate:0, tech_time:0, labour_type_id:'a2296198-4fdd-4e99-8829-a3bef455939a', fixed_price:0, is_diagnosis:false, is_authorized_to_repair:true, is_parts_required_are_authorized:true, is_warranty:false});
  console.log('lines/create',r.status,JSON.stringify(r.body).slice(0,300)); if(r.status<300){ W.line_id=r.body?.data?.line_id; W.line='ST-S-10005786 Part line'; S.log({op:'line',key,line_id:W.line_id,how:'lines/create fixed_price 0'}); save(); } }
if(W.line_id && !W.prid){ W.prid=await S.partReq(W.id, W.line_id, {desc:'ST-S-10005786 Part', pn:'ST-S-10005786-P', qty:1, cost:60, sell:100}); W.part='ST-S-10005786-P "ST-S-10005786 Part", quantity 1, sell $100.00'; save(); }
const v=await S.woView(W.id); const w=v.work_order; W.status=w.status; W.sub_total=w.sub_total; W.total=w.total_cost; W.tax=w.total_tax_cost; W.taxName=w.tax?.name;
console.log(JSON.stringify({status:w.status, sub:w.sub_total, parts:w.total_parts_cost, labor:w.total_labour_cost, ss:w.shop_supplies_cost, tax:w.total_tax_cost, taxName:w.tax?.name, total:w.total_cost}));
save();
