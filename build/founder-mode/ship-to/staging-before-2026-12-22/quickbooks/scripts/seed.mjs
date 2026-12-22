import * as S from './seedlibp.mjs'; import fs from 'fs';
const LG='de7760ad-f2b7-4199-99cc-03c5ca7555d6', GST='819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b';
const SF='records-raw.json'; export const ST=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(ST,null,1));
const today=new Date().toISOString().slice(0,10);
const WOR=['customersView','workOrdersView','workOrdersCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'], PSR=['customersView','partSalesView','partSalesCreateAndEdit','invoicingPaymentsView','invoicingPaymentsCreateAndEdit'];
const CA=n=>({address_1:`${n}00 ZZAUTOTEST Avenue SE`,city:'Calgary',state_or_province:'Alberta',postal_code:'T2G 0P6',country_code:'CA',telephone:'403555010'+n});
const US=n=>({address_1:`${n}00 ZZAUTOTEST Street`,city:'San Pablo',state_or_province:'California',postal_code:'94806',country_code:'US',telephone:'510555010'+n, tax_id:GST});
export const DEF={'QB-1':{loc:'HD',codes:WOR,a:CA(1)},'QB-2':{loc:'HD',codes:WOR,a:CA(2)},'QB-3':{loc:'LG',codes:PSR,a:US(3)},'QB-4':{loc:'HD',codes:WOR,a:CA(4)},'QB-5':{loc:'LG',codes:WOR,a:US(5)}};
const only=process.argv[2]?.split(',');
for(const [k,d] of Object.entries(DEF)){ if(only&&!only.includes(k)) continue; const R=ST[k]=ST[k]||{}; const wp=d.loc==='HD'?S.HD:LG; await S.sess('admin',wp,d.loc==='HD'?'America/Edmonton':'America/Detroit'); const nm='ST-'+k;
 if(!R.tester){ const r=await S.role(`${nm} Role`,d.codes,{sfd:true}); R.role={id:r.id,name:`${nm} Role`,codes:d.codes}; R.tester=await S.tester(nm,'Tester',r.id,{wp}); save(); }
 if(!R.company_id){ const body={name:`${nm} Customer`,notes:'ZZAUTOTEST Ship To QuickBooks before pictures 2026-12-22',credit_term:'Net 30',shop_supplies_charge:0,max_shop_supplies_charge:0,min_shop_supplies_charge:0,...d.a}; const b=S.must(await S.call('POST','/api/customers/create',body),'cust'); R.company_id=b.data.id||b.data.company_id; R.customer=body.name; R.address=d.a; S.log({op:'customer',body,id:R.company_id}); save(); }
 if(!R.contact_id){ const ct=S.must(await S.call('POST','/api/contacts/create',{company_id:R.company_id,first_name:nm,last_name:'Contact'}),'contact'); R.contact_id=ct.data.id||ct.data.contact_id||ct.data.customer_id; save(); }
 if(!R.vehicle_id){ const vb=S.must(await S.call('POST','/api/vehicles/create',{company_id:R.company_id,customer_id:R.contact_id,unit:`${nm} Unit`}),'veh'); R.vehicle_id=vb.data.id||vb.data.vehicle_id; save(); }
 if(!R.part_id){ const p=await S.invPart({desc:`${nm} Part`,pn:`${nm}-P`,cost:60,sell:100,qty:20}); R.part_id=p.id||p.raw?.part_id||(await S.call('GET','/api/inventory/parts?search='+nm+'-P&limit=5')).body.data.collection.find(x=>JSON.stringify(x).includes(nm+'-P'))?.id; R.part=`${nm}-P "${nm} Part"`; save(); }
 console.log(k,JSON.stringify({t:R.tester?.user_id,c:R.company_id,p:R.part_id}));
}
