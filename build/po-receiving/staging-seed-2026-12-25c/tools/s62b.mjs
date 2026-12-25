import * as S from './seedlib.mjs'; import fs from 'fs';
const F='state.json'; const ST=JSON.parse(fs.readFileSync(F,'utf8')); const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1)); await S.sess(); const K='PR-S9-62',R=ST[K].records;
if(!R.D){ const x='D',d='PR-S9-62 Pump',cost=16; const w=await S.workOrder(K+' Customer '+x); const l=await S.line(w.id); const pr=await S.partReq(w.id,l,{desc:d,pn:d,qty:1,cost,sell:cost*2,vendorId:R.vendorId}); const o=await S.orderReq(pr); R[x]={wo:w.number,woId:w.id,line:l,prid:pr,order:o?.orderId||o?.order_id}; save(); }
console.log(JSON.stringify(R.D));
