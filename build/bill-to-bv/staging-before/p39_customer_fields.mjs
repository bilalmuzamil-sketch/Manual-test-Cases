// 10 Dec 2026 — READ ONLY: the customer fields the release-day tests name (phone, IBS number, tax setting) straight from each customer's record.
import { login, api, changeLocation } from '../../testing-tools/staging-admin.mjs';
import fs from 'fs';
const out = process.argv[2]; if (!out || out.includes('/build/')) throw new Error('give a scratchpad output path');
const { sessCookie: s } = await login('admin'); await changeLocation(s, 'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const C = { rel8: '284288ff-38c3-4b85-91ce-8d45a4a871ff', rel9: '2337087b-ac75-41ef-b20f-cb4d9aebcb8a', rel2: '88312f26-eb91-4e26-b47b-e569f53af17d',
  s19: '6a1158b7-c02b-45e2-bfed-d4547f86c699', rel12Original: '588d4ae6-5701-4678-ad76-368422e6562c', s19x: 'f9305785-346c-4133-97b1-d1772cef9598',
  reg13: '5a442c9d-84c6-4db5-b153-0b1e1d0e89b2', rel13: '2e890567-d9c7-4412-bc9e-2e38c4f9cd7e', s910: '22042278-24cd-4c6e-a612-ce980110d949' };
const res = {};
for (const [k, id] of Object.entries(C)) { const r = await api(s, 'GET', '/api/customers/view/' + id); const d0 = r.body?.data ?? r.body; const d = d0?.company ?? d0;
  const pick = o => o && typeof o === 'object' ? Object.fromEntries(Object.entries(o).filter(([f]) => /^(name|phone|telephone|ibs|tax|taxes|is_tax_exempt|tax_exempt|credit_term|terms|updated_at|bill_invoices_to|email)/i.test(f))) : o;
  res[k] = { status: r.status, fields: pick(d), keys: d && typeof d === 'object' ? Object.keys(d).slice(0, 80) : null }; }
fs.writeFileSync(out, JSON.stringify(res, null, 1)); for (const [k, v] of Object.entries(res)) console.log(k, v.status, JSON.stringify(v.fields).slice(0, 300));
process.exit(0);
