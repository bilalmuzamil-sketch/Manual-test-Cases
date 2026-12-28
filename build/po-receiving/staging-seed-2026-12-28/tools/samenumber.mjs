// Several vendor invoices with ONE number, each first saved in its OWN receipt: receive each under its own number, then rename them to the shared
// number at the same moment (the app checks the number before its save, with no lock on the number). Usage: node samenumber.mjs <number> <vendorId> <temp1:date> <temp2:date> ...
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'; import { HD } from './sv.mjs';
const [num,ven,...t]=process.argv.slice(2); const want=t.map(x=>x.split(':'));
const one=async()=>{ const l=await login('admin'); await changeLocation(l.sessCookie,HD); return l.sessCookie; };
const S=[]; for(const _ of want) S.push(await one());
const list=async()=>{ const r=await api(S[0],'GET','/api/inventory/deliveries?limit=50&search='+encodeURIComponent(num)); const d=r.body?.data; return (d?.collection||d?.response?.collection||[]).filter(z=>z.vendor_id===ven); };
const chg=(s,d,o)=>api(s,'POST','/api/inventory/deliveries/change',{delivery_id:d.id,invoice_number:d.invoice_number,vendor_id:d.vendor_id,tax:Number(d.tax||0),invoice_date:(d.invoice_date||'').slice(0,10),note:d.note||'ZZAUTOTEST',...o});
for(let a=1;a<=5;a++){ const L=await list(); const D=want.map(([n])=>L.find(z=>z.invoice_number===n)); if(D.some(x=>!x)){ console.log('missing',D.map(x=>x?.invoice_number),L.map(z=>z.invoice_number)); break; }
 const r=await Promise.all(D.map((d,i)=>chg(S[i],d,{invoice_number:num,invoice_date:want[i][1]}))); console.log('try',a,r.map(x=>[x.status,JSON.stringify(x.body).slice(0,120)]));
 if(r.every(x=>x.status<300)) break; for(let i=0;i<D.length;i++) if(r[i].status<300){ const b=await chg(S[i],D[i],{invoice_number:want[i][0]}); console.log('back',want[i][0],b.status); } }
console.log((await list()).map(z=>[z.invoice_number,z.work_order_display_number,z.invoice_date,z.date_received,z.id]));
