// remove ZZAUTOTEST probe work order S2-43758: reverse its invoice, reopen its lines, delete it.
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const WO='547a3f20-7f86-4b39-9fce-50d880c41b30';
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const L=(await api(S,'GET','/api/invoices/list?pagination[page]=1&pagination[rowsPerPage]=100')).body?.data?.collection||[];
for (const i of L.filter(i=>i.work_order_id===WO)) { const r=await api(S,'POST','/api/invoices/reverse-invoice',{id:i.id||i.invoice_id}); console.log('reverse',i.invoice_display_number,r.status); }
for (const l of (await api(S,'GET','/api/work-orders/lines/'+WO)).body?.data?.collection||[]) { const r=await api(S,'POST','/api/work-orders/lines/change-status',{line_id:l.line_id,status:'authorized'}); console.log('line',r.status); }
const d=await api(S,'POST','/api/work-orders/delete',{work_order_id:WO}); console.log('delete',d.status);
const v=await api(S,'GET','/api/work-orders/view/'+WO); console.log('view after',v.status);
