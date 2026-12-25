import * as S from './seedlib.mjs'; import fs from 'fs';
const F='state.json'; const ST=fs.existsSync(F)?JSON.parse(fs.readFileSync(F,'utf8')):{}; const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1));
const a=await S.sess(); console.log(a.status,a.loc,a.user?.email||'');
const step=process.argv[2];
const K='PR-S9-62'; const v=(await S.vendor(K+' Vendor')); ST[K]=ST[K]||{records:{vendorId:v.id}}; const R=ST[K].records;
const day=n=>new Date(Date.now()-n*864e5);
const P={A:['PR-S9-62 Belt',10,0],B:['PR-S9-62 Clamp',12,1],C:['PR-S9-62 Lamp',14,2]};
for(const x of step.split('')){ if(R[x]?.order) {console.log(x,'have',JSON.stringify(R[x])); continue;}
  const [d,cost]=P[x]; const w=await S.workOrder(K+' Customer '+x); const l=await S.line(w.id); const pr=await S.partReq(w.id,l,{desc:d,pn:d,qty:1,cost,sell:cost*2,vendorId:v.id}); const o=await S.orderReq(pr);
  R[x]={wo:w.number,woId:w.id,line:l,prid:pr,order:o?.orderId||o?.order_id}; save(); console.log(x,JSON.stringify(R[x])); }
console.log(JSON.stringify((await S.call('GET','/api/inventory/deliveries?search=96201&limit=20')).body?.data?.collection?.map(z=>[z.invoice_number||z.number,z.vendor_name||z.vendor,z.total,z.id])));
