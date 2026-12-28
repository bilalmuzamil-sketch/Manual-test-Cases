import * as S from './seedlib.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/recs.json'; const ST=JSON.parse(fs.readFileSync(F)); const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1)); await S.sess();
const T=async(n,f)=>{ try{ const r=await f(); console.log(n,JSON.stringify(r)?.slice(0,250)??'ok'); return r??true; }catch(e){ console.log('ERR',n,String(e).slice(0,500)); } };
for(const [k,inv] of [['S9F','96202'],['A','PR-S13-134-PRE'],['F30','PR-F5-3-30-INV'],['F33','PR-F5-5-33-INV'],['S9G','96202']]) if(!ST[k].inv){ const r=await T('recv '+k,()=>S.receiveMulti([ST[k].orderId],ST[k].vendorId,inv)); if(r){ ST[k].inv=inv; ST[k].at=new Date().toISOString(); save(); } }
