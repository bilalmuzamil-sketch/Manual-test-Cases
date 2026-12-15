// QA lead 15 Dec 2026: Tiered Pricing cases are not ours to change. Undo: remove the line added to S2-37426 and put it back to Estimate.
import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const WO='af0d3c2a-3879-444e-931a-cc4116d3ff6d', LINE='b08574a0-a5f4-4eab-8648-16294aa963fa';
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const out={};
for (const body of [{lines:[LINE], workOrderId:WO},{lines:[{id:LINE}], workOrderId:WO},{lines:[{line_id:LINE}], work_order_id:WO},{line_ids:[LINE], workOrderId:WO},{lineIds:[LINE], workOrderId:WO},{ids:[LINE], work_order_id:WO}]) {
  const r=await api(S,'POST','/api/work-orders/lines/delete-lines',body); out['delete '+Object.keys(body)]=r.status; console.log('delete',Object.keys(body),r.status,JSON.stringify(r.body).slice(0,150)); if(r.status<300) break; }
const s=await api(S,'POST','/api/work-orders/change-status',{id:WO,status:'estimate'}); out.status=s.status; console.log('status', s.status, JSON.stringify(s.body).slice(0,150));
const v=await api(S,'GET',`/api/work-orders/lines/${WO}`); const w=await api(S,'GET',`/api/work-orders/view/${WO}`);
out.lines=(v.body?.data?.collection||[]).length; out.wo_status=w.body?.data?.work_order?.status; console.log(out);
fs.writeFileSync('undo-line-out.json', JSON.stringify(out,null,1));
