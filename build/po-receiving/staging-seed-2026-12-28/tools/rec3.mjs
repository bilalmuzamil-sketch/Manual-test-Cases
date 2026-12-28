import * as S from './seedlib.mjs'; import fs from 'fs';
const F='/tmp/claude-0/s/009377708766/scratchpad/pr28/recs.json'; const ST=JSON.parse(fs.readFileSync(F)); const save=()=>fs.writeFileSync(F,JSON.stringify(ST,null,1)); await S.sess();
for(const a of process.argv.slice(2)){ const [k,inv]=a.split('='); if(ST[k].inv) continue; await S.receiveMulti([ST[k].orderId],ST[k].vendorId,inv); ST[k].inv=inv; ST[k].at=new Date().toISOString(); save(); console.log(k,inv,ST[k].at); await new Promise(r=>setTimeout(r,20000)); }
for(const q of ['PR-S9-62b','PR-S13-134','PR-F5-5-33','PR-F5-3-30']) console.log(q,(await S.deliveries(q)).map(x=>[x.invoice_number,x.work_order_display_number,x.date_received,x.invoice_date,x.total_price]));
