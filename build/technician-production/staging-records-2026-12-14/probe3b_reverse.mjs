// continue probe3 on S2-43758: reverse the payment with a reason, then check status, invoices, add line, second invoice.
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a', CANNED='ce1f2549-24a9-485c-a849-267f8918d66e';
const P=JSON.parse(fs.readFileSync('probe3-out.json')).o; const wo=P.wo, pid=P.pid;
const { sessCookie:S } = await login('admin'); await changeLocation(S, WP);
const o={wo,pid};
const view=async()=>{const v=(await api(S,'GET','/api/work-orders/view/'+wo)).body?.data?.work_order;return {status:v?.status,inv:v?.is_invoice_created};};
const invs=async()=>{const L=(await api(S,'GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=100')).body?.data?.collection||[];return L.filter(i=>i.work_order_id===wo).map(i=>({n:i.invoice_display_number,status:i.status,id:i.id||i.invoice_id}));};
for (const k of ['reason','reversal_reason','reverse_reason','paymentReversalReason','payment_reversal_reason']) {
  const r=await api(S,'POST','/api/customer-account/reverse-customer-payment',{id:pid,[k]:'ZZAUTOTEST probe: undo payment'});
  o['rev_'+k]=[r.status,JSON.stringify(r.body).slice(0,200)]; if(r.status<300) break;
}
o.afterReverse=await view(); o.invoices=await invs();
const lines=(await api(S,'GET','/api/work-orders/lines/'+wo)).body?.data?.collection||[]; o.lines=lines.map(l=>[l.line_id,l.status]);
const r4=await api(S,'POST',`/api/work-orders/${wo}/lines/create-from-canned-line`,{canned_line_id:CANNED,status:'authorized'}); o.addLine=[r4.status,JSON.stringify(r4.body).slice(0,200)];
o.afterAdd=await view(); o.invoicesAfterAdd=await invs();
fs.writeFileSync('probe3b-out.json',JSON.stringify(o,null,1)); console.log(JSON.stringify(o,null,1));
