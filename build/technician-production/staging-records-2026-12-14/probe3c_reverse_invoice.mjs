// continue on S2-43758 (payment already reversed, status Invoiced): reverse the invoice (Finance > invoice menu > Reverse),
// then reopen the line, check status; add a line; complete; invoice again; how many invoices, which status.
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a', CANNED='ce1f2549-24a9-485c-a849-267f8918d66e';
const P=JSON.parse(fs.readFileSync('probe3-out.json')).o; const wo=P.wo, inv1=P.inv[1].invoice_id;
const { sessCookie:S } = await login('admin'); await changeLocation(S, WP);
const o={wo,inv1};
const view=async()=>{const v=(await api(S,'GET','/api/work-orders/view/'+wo)).body?.data?.work_order;return {status:v?.status,inv:v?.is_invoice_created};};
const invs=async()=>{const L=(await api(S,'GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=100')).body?.data?.collection||[];return L.filter(i=>i.work_order_id===wo).map(i=>({n:i.invoice_display_number,status:i.status,id:i.id||i.invoice_id}));};
for (const b of [{id:inv1},{invoice_id:inv1}]) { const r=await api(S,'POST','/api/invoices/reverse-invoice',b); o['revinv_'+Object.keys(b)[0]]=[r.status,JSON.stringify(r.body).slice(0,200)]; if(r.status<300) break; }
o.afterRevInv=await view(); o.invoicesAfterRevInv=await invs();
const inv1get=await api(S,'GET','/api/invoices/view/'+inv1); o.inv1get=[inv1get.status,JSON.stringify(inv1get.body).slice(0,200)];
let lines=(await api(S,'GET','/api/work-orders/lines/'+wo)).body?.data?.collection||[];
for (const l of lines) { const r=await api(S,'POST','/api/work-orders/lines/change-status',{line_id:l.line_id,status:'authorized'}); o['reopen_'+l.line_id.slice(0,6)]=[r.status,JSON.stringify(r.body).slice(0,150)]; }
o.afterReopen=await view();
const r4=await api(S,'POST',`/api/work-orders/${wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'}); o.addLine=[r4.status,JSON.stringify(r4.body).slice(0,150)];
lines=(await api(S,'GET','/api/work-orders/lines/'+wo)).body?.data?.collection||[];
for (const l of lines) { await api(S,'POST','/api/work-orders/lines/change-story',{line_id:l.line_id,tech_story:'ZZAUTOTEST probe3c',work_order_id:wo}); await api(S,'POST','/api/work-orders/lines/change-status',{line_id:l.line_id,status:'complete'}); }
const c=await api(S,'POST','/api/work-orders/change-status',{id:wo,status:'complete'}); o.complete=[c.status,JSON.stringify(c.body).slice(0,150)];
const i2=await api(S,'POST','/api/invoices/create',{work_order_id:wo}); o.inv2=[i2.status,JSON.stringify(i2.body).slice(0,200)];
o.final=await view(); o.invoicesFinal=await invs();
fs.writeFileSync('probe3c-out.json',JSON.stringify(o,null,1)); console.log(JSON.stringify(o,null,1));
