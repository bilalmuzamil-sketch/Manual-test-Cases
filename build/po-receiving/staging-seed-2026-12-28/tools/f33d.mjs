import * as S from './seedlib.mjs'; import fs from 'fs'; await S.sess(); const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/recs.json'; const ST=JSON.parse(fs.readFileSync(F)); const R=ST.F33n; const st=async(n,p,b,m='POST')=>{ const r=await S.call(m,p,b); console.log(n,r.status,JSON.stringify(r.body).slice(0,300)); return r; };
await st('line complete','/api/work-orders/lines/change-status',{line_id:R.line,status:'complete'});
await st('wo complete','/api/work-orders/change-status',{id:R.wo,status:'complete'});
const r=await st('invoice','/api/invoices/create',{work_order_id:R.wo}); R.invoice=r.body?.data; fs.writeFileSync(F,JSON.stringify(ST,null,1));
const W=(await S.woView(R.wo)); const w=W.work_order||W; console.log(w.status,w.total_cost,w.sub_total,w.total_tax_cost,w.shop_supplies_cost);
