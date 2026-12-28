// PR-F6-1-31, wider try: five ordered parts from five jobs moved onto one new job at the same moment from five sign-in sessions. Wanted: exactly one job with several POs made in different seconds.
import * as S from './seedlib.mjs'; import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/race131b.json'; const r=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{p:[],tries:[]}; const save=()=>fs.writeFileSync(F,JSON.stringify(r,null,1)); const K='PR-F6-1-31', t0=Date.now();
await S.sess(); const ven=(await S.vendor(K+' Vendor')).id; const N=5;
for(let k=r.p.length;k<N;k++){ const w=await S.workOrder(K+' Source '+(k+1)); const l=await S.line(w.id); const p=await S.partReq(w.id,l,{desc:`${K} Spare ${k+1}`,pn:`${K}-SPARE${k+1}`,qty:1,cost:10+k,sell:20+k,vendorId:ven}); await S.orderReq(p); r.p.push({wo:w.id,line:l,pr:p,number:w.number}); save(); }
const ss=[]; for(let i=0;i<N;i++){ const s=(await login('admin')).sessCookie; await changeLocation(s,S.HD); ss.push(s); } console.log('different sessions',new Set(ss.map(String)).size, Math.round((Date.now()-t0)/1000)+'s');
const mv=(s,p,l)=>{ const a=Date.now(); return api(s,'POST','/api/work-orders/part-request/move-to-line',{part_request_id:p,target_line_id:l}).then(x=>[x.status,Date.now()-a]); };
while(Date.now()-t0<85000 && !r.win){ await S.sess(); const w=await S.workOrder(K+' Fleet'); const L5=[]; for(let i=0;i<N;i++) L5.push(await S.line(w.id));
 const ms=Date.now()%1000; await new Promise(z=>setTimeout(z,(1750-ms)%1000)); const res=await Promise.all(r.p.map((p,i)=>mv(ss[i],p.pr,L5[i])));
 const L=(await S.findOrders(w.number)).map(o=>({id:o.id,wo:o.workOrderDisplayNumber,at:o.created_on})).filter(o=>o.wo===w.number); const t={wo:w.id,number:w.number,L5,res,L}; r.tries.push(t); console.log(w.number,JSON.stringify(res),L.length,L.map(o=>o.at.slice(-8)).join(' ')); if(L.length>1){ r.win=t; save(); break; } save();
 await Promise.all(r.p.map((p,i)=>mv(ss[i],p.pr,p.line))); }
console.log(r.win?'WIN '+r.win.number:'no win',Math.round((Date.now()-t0)/1000)+'s');
