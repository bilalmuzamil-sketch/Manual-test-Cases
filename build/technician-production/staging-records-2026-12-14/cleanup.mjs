import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const d=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/stg/probe-log.json'));
const {wo,line,inv}=d.out.w1;
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
for (const [m,p,b] of [] &&  [['POST','/api/invoices/reverse-invoice',{id:inv}],['POST','/api/invoices/reverse-invoice',{invoice_id:inv}]]) { const r=await api(S,m,p,b); console.log(p,JSON.stringify(b).slice(0,30),r.status,JSON.stringify(r.body).slice(0,150)); if(r.status<300) break; }
const ids=[line];
console.log('lines',ids.length);
for(const id of ids){ const r=await api(S,'POST','/api/work-orders/lines/change-status',{line_id:id,status:'authorized'}); console.log('line uncomplete',r.status,JSON.stringify(r.body).slice(0,150)); }
const del=await api(S,'POST','/api/work-orders/delete',{work_order_id:wo}); console.log('delete',del.status,JSON.stringify(del.body).slice(0,150));
const v=await api(S,'GET','/api/work-orders/view/'+wo); console.log('view after',v.status, v.body?.data?.work_order?.status);
