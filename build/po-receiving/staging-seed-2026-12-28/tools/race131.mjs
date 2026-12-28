// PR-F6-1-31: give one work order two open POs. Today's app keeps one PO per work order, but moving two ordered parts from two other jobs onto a job with no PO,
// at the same moment from two sign-in sessions, makes two (the move does not take the lock of the normal order path). Tries again on a fresh job until the POs differ by 1 second or more.
import * as S from './seedlib.mjs'; import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/race131.json'; const r=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{tries:[]}; const save=()=>fs.writeFileSync(F,JSON.stringify(r,null,1)); const K='PR-F6-1-31', t0=Date.now();
await S.sess(); const ven=(await S.vendor(K+' Vendor')).id;
for(const [k,d,c,s] of [['A','Belt',30,45],['B','Filter',20,30]]) if(!r[k]){ const w=await S.workOrder(K+' Source '+k); const l=await S.line(w.id); const p=await S.partReq(w.id,l,{desc:`${K} ${d}`,pn:`${K}-${d.toUpperCase()}2`,qty:1,cost:c,sell:s,vendorId:ven}); await S.orderReq(p); r[k]={wo:w.id,number:w.number,pr:p}; save(); }
const two=[]; for(let i=0;i<2;i++){ const s=(await login('admin')).sessCookie; await changeLocation(s,S.HD); two.push(s); }
while(Date.now()-t0<80000 && !r.win){ await S.sess(); const w=await S.workOrder(K+' Fleet'); const line=await S.line(w.id), line2=await S.line(w.id);
 for(const k of ['A','B']){ r[k].line??=await S.line(r[k].wo); const b=await S.call('POST','/api/work-orders/part-request/move-to-line',{part_request_id:r[k].pr,target_line_id:r[k].line}); if(b.status>=300) console.log('back',k,b.status,JSON.stringify(b.body).slice(0,200)); } // each part on its own job's PO, so the two moves do not wait for each other
 const gap=Number(process.argv[2]||150); const ms=Date.now()%1000; await new Promise(z=>setTimeout(z,(1000+Number(process.argv[3]||600)-ms)%1000));
 const mv=(s,p,line)=>{ const a=Date.now(); return api(s,'POST','/api/work-orders/part-request/move-to-line',{part_request_id:p,target_line_id:line}).then(x=>[x.status,Date.now()-a,x.status<300?'':JSON.stringify(x.body).slice(0,200)]); };
 const first=mv(two[0],r.A.pr,line); await new Promise(z=>setTimeout(z,gap)); const res=await Promise.all([first,mv(two[1],r.B.pr,line2)]);
 const L=(await S.findOrders(w.number)).map(o=>({id:o.id,n:o.order_number,wo:o.workOrderDisplayNumber,st:o.status,at:o.created_on})).filter(o=>o.wo===w.number);
 const t={wo:w.id,number:w.number,line,res,L}; r.tries.push(t); if(L.length===2&&L[0].at!==L[1].at) r.win=t; save(); console.log(w.number,JSON.stringify(res),JSON.stringify(L)); if(res.some(x=>x[0]>=300)) break; }
console.log(r.win?'WIN '+r.win.number:'no win yet', Math.round((Date.now()-t0)/1000)+'s');
