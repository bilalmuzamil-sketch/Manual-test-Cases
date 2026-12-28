// work orders with one ordered vendor part each, for PR-S9-62 (F, G, H), PR-S13-134 (A, B), PR-F5-3-30, PR-F5-5-33, PR-F5-1-51
import * as S from './seedlib.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/recs.json'; const ST=fs.existsSync(F)?JSON.parse(fs.readFileSync(F)):{}; const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1));
await S.sess();
const D=[['S9F','PR-S9-62b Customer F','PR-S9-62b Vendor',{desc:'PR-S9-62b Pad',pn:'PR-S9-62b-PAD',qty:1,cost:10,sell:15}],
['S9G','PR-S9-62b Customer G','PR-S9-62b Vendor',{desc:'PR-S9-62b Belt',pn:'PR-S9-62b-BELT',qty:1,cost:12,sell:18}],
['S9H','PR-S9-62b Customer H','PR-S9-62b Vendor',{desc:'PR-S9-62b Cap',pn:'PR-S9-62b-CAP',qty:1,cost:8,sell:12}],
['A','PR-S13-134 Customer A','PR-S13-134 Vendor',{desc:'PR-S13-134 Rotor',pn:'PR-S13-134-PRE-A',qty:1,cost:20,sell:30}],
['B','PR-S13-134 Customer B','PR-S13-134 Vendor',{desc:'PR-S13-134 Drum',pn:'PR-S13-134-PRE-B',qty:1,cost:25,sell:35}],
['F30','PR-F5-3-30 Customer','PR-F5-3-30 Napa',{desc:'PR-F5-3-30 Seal B',pn:'PR-F5-3-30-33234',qty:1,cost:5,sell:8}],
['F33','PR-F5-5-33 Customer','PR-F5-5-33 Vendor',{desc:'PR-F5-5-33 Seal',pn:'PR-F5-5-33-SEAL',qty:1,cost:0,sell:40}],
['F51','PR-F5-1-51 Customer','PR-F5-1-51 Vendor',{desc:'PR-F5-1-51 Hose',pn:'PR-F5-1-51-HOSE',qty:3,cost:10,sell:15}]];
const only=process.argv.slice(2);
for(const [k,cust,ven,p] of D){ if(ST[k]?.order||!only.includes(k)) continue; try{ const v=await S.vendor(ven); const w=ST[k]?.wo?ST[k]:{...(await S.workOrder(cust))}; const wo=w.wo||w.id; ST[k]={wo,number:w.number,vendorId:v.id}; save();
 const l=await S.line(wo); const pr=await S.partReq(wo,l,{...p,vendorId:v.id}); const o=await S.orderReq(pr); ST[k]={...ST[k],line:l,pr,order:o,cust,ven,part:p}; save(); console.log(k,w.number,JSON.stringify(o).slice(0,200)); }catch(e){console.log('ERR',k,String(e).slice(0,400));} }
