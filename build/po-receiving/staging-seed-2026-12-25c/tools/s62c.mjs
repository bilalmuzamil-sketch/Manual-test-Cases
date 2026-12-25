import * as S from './seedlib.mjs'; import fs from 'fs';
const F='state.json'; const ST=JSON.parse(fs.readFileSync(F,'utf8')); const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1)); await S.sess(); const R=ST['PR-S9-62'].records;
const list=async n=>{const b=(await S.call('GET','/api/inventory/deliveries?limit=50&search='+encodeURIComponent(n))).body?.data; return b?.collection||b?.response?.collection||[];};
const chg=async(d,o)=>{ const body={delivery_id:d.id,invoice_number:d.invoice_number,vendor_id:d.vendor_id,tax:Number(d.tax||0),invoice_date:(d.invoice_date||'').slice(0,10),note:d.note,...o}; const r=await S.call('POST','/api/inventory/deliveries/change',body); S.log({op:'changeDelivery',body,status:r.status}); console.log('change',body.invoice_number,d.work_order_display_number,body.invoice_date,r.status,JSON.stringify(r.body).slice(0,200)); if(r.status>=300) throw new Error('stop'); };
const show=l=>console.log(JSON.stringify(l.map(z=>[z.invoice_number,z.work_order_display_number,z.invoice_date.slice(0,10),z.total_price,z.date_received,z.id])));
let l=(await list('96201')).filter(z=>z.vendor_id===R.vendorId);
if(l.length===1&&l[0].invoice_number==='96201') await chg(l[0],{invoice_number:'96201-RETIRED'});
l=(await list('96201')).filter(z=>z.invoice_number==='96201'&&z.vendor_id===R.vendorId);
if(!l.length){ await S.receiveMulti([R.B.order,R.C.order,R.D.order],R.vendorId,'96201'); l=(await list('96201')).filter(z=>z.invoice_number==='96201'&&z.vendor_id===R.vendorId); }
show(l);
const wait=ms=>new Promise(z=>setTimeout(z,ms)); const day=n=>new Date(Date.now()-7*36e5-n*864e5).toISOString().slice(0,10);
for(const [x,n] of [['B',0],['C',1],['D',2]]){ const d=l.find(z=>z.work_order_display_number===R[x].wo); await chg(d,{invoice_date:day(n)}); R[x].delivery=d.id; R[x].invoiceDate=day(n); R[x].savedAt=new Date().toISOString(); save(); await wait(2500); }
show((await list('96201')).filter(z=>z.vendor_id===R.vendorId));
