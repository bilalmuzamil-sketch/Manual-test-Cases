import * as S from './seedlib.mjs'; import fs from 'fs';
const ST=JSON.parse(fs.readFileSync('state.json','utf8')); await S.sess(); const R=ST['PR-S9-62'].records;
if(!R.D.paid){ const p=await S.pay(R.vendorId,'96201',16); console.log(JSON.stringify(p)); R.D.paid=p; fs.writeFileSync('state.json',JSON.stringify(ST,null,1)); }
const b=(await S.call('GET','/api/inventory/deliveries?limit=50&search=PR-S13-134-OLD')).body?.data; const l=b?.collection||b?.response?.collection||[];
console.log(JSON.stringify(l.map(z=>[z.invoice_number,z.work_order_display_number,z.order_id,z.invoice_date,z.date_received,z.total_price])));
const d=l.find(z=>z.work_order_display_number==='S2-48326'); if(d&&!ST.resaved){ const r=await S.call('POST','/api/inventory/deliveries/change',{delivery_id:d.id,invoice_number:d.invoice_number,vendor_id:d.vendor_id,tax:Number(d.tax||0),invoice_date:d.invoice_date.slice(0,10),note:d.note}); S.log({op:'resave',id:d.id,status:r.status}); console.log('resave',r.status); ST.resaved=new Date().toISOString(); fs.writeFileSync('state.json',JSON.stringify(ST,null,1)); }
const u=(await S.call('GET','/api/parts-catalogue/vendor/'+R.vendorId)).body?.data?.vendor; console.log(u?.vendor_account_id);
