import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
import fs from 'fs';
const { sessCookie:S } = await login('admin'); await changeLocation(S,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const WO='af0d3c2a-3879-444e-931a-cc4116d3ff6d';
const l=await api(S,'GET',`/api/work-orders/lines/${WO}`), w=await api(S,'GET',`/api/work-orders/view/${WO}`), c=await api(S,'GET','/api/customers/5e28493c-81ad-491f-b1bc-1db01694fc2b'), t=await api(S,'GET','/api/pricing/tiers');
const out={when:new Date().toISOString(), wo_lines:(l.body?.data?.collection||[]).length, wo_status:w.body?.data?.work_order?.status,
 wo_tier:c.body?.data?.company?.workOrderPricingTier?.name, ps_tier:c.body?.data?.company?.partSalesPricingTier?.name,
 b08_customers:(t.body?.data?.collection||[]).find(x=>x.name==='B08 Release Fleet')?.customers};
console.log(out); fs.writeFileSync('undo-verified-2026-12-15.json', JSON.stringify(out,null,1));
