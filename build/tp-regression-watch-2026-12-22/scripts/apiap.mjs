import {boot} from './a.mjs';
const [,,wp,wo,line]=process.argv; const s=await boot(wp);
for(const b of [{work_order_id:wo,approval_request_lines:[line]},{work_order_id:wo,approval_request_lines:[{line_id:line}]},{work_order_id:wo,approval_request_lines:[{id:line}]}]){
 const r=await s.A('POST','/api/work-orders/approvals/create-approval-request',b); console.log(JSON.stringify(b.approval_request_lines),r.status,JSON.stringify(r.j).slice(0,250)); if(r.status<300) break; }
await s.close();
