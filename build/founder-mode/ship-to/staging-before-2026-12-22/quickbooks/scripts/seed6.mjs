import * as S from './seedlibp.mjs'; import fs from 'fs';
const LG='de7760ad-f2b7-4199-99cc-03c5ca7555d6', GST='819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b';
const SF='records-raw.json'; const ST=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(ST,null,1));
const codes=['customersView','workOrdersView','workOrdersCreateAndEdit','workOrderLinesCreateAndEdit','woPickParts','catalogInventoryView','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'];
const k='QB-6', nm='ST-QB-6'; const R=ST[k]=ST[k]||{}; await S.sess('admin',LG,'America/Detroit');
const a={address_1:'600 ZZAUTOTEST Street',city:'San Pablo',state_or_province:'California',postal_code:'94806',country_code:'US',telephone:'5105550106',tax_id:GST};
if(!R.role){ const r=await S.role(`${nm} Role`,codes,{sfd:true}); R.role={id:r.id,name:`${nm} Role`,codes}; save(); }
if(!R.tester){ R.tester=await S.tester(nm,'Tester',R.role.id,{wp:LG}); save(); }
if(!R.company_id){ const body={name:`${nm} Customer`,notes:'ZZAUTOTEST Ship To QuickBooks before pictures 2026-12-22',credit_term:'Net 30',shop_supplies_charge:0,max_shop_supplies_charge:0,min_shop_supplies_charge:0,...a}; const b=S.must(await S.call('POST','/api/customers/create',body),'cust'); R.company_id=b.data.id||b.data.company_id; R.customer=body.name; R.address=a; S.log({op:'customer',body,id:R.company_id}); save(); }
if(!R.contact_id){ const ct=S.must(await S.call('POST','/api/contacts/create',{company_id:R.company_id,first_name:nm,last_name:'Contact'}),'contact'); R.contact_id=ct.data.id||ct.data.contact_id||ct.data.customer_id; save(); }
if(!R.vehicle_id){ const vb=S.must(await S.call('POST','/api/vehicles/create',{company_id:R.company_id,customer_id:R.contact_id,unit:`${nm} Unit`}),'veh'); R.vehicle_id=vb.data.id||vb.data.vehicle_id; save(); }
if(!R.part_id){ const p=await S.invPart({desc:`${nm} Part`,pn:`${nm}-P`,cost:60,sell:100,qty:20}); R.part_id=p.id||p.raw?.part_id||(await S.call('GET','/api/inventory/parts?search='+nm+'-P&limit=5')).body.data.collection.find(x=>JSON.stringify(x).includes(nm+'-P'))?.id; R.part=`${nm}-P "${nm} Part"`; save(); }
const c=(await S.call('GET','/api/customers/'+R.company_id)).body?.data; console.log(JSON.stringify({role:R.role,t:R.tester,c:R.company_id,ct:R.contact_id,v:R.vehicle_id,p:R.part_id,cust:JSON.stringify(c).slice(0,400)}));
