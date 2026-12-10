// p106_s16_4.mjs — 10 Dec 2026, 296804 check: work order BT-S16-4 now (Bill To, deposits) and which customers' Deposits tabs hold its deposit. Read only.
import { session, view } from './btapi.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const a = await session(); const w = await view(a, S[process.env.K || 'BT-S16-4'].id);
console.log(JSON.stringify({ status: w.status, bill_to: w.bill_to_company_name, bill_to_id: w.bill_to_company_id, deposit_keys: Object.keys(w).filter((k) => /deposit/i.test(k)).map((k) => [k, JSON.stringify(w[k]).slice(0, 200)]) }, null, 1));
for (const who of ['BT-S16-4 Payer', 'BT-S16-4 New Payer', 'BT-S16-4 Fleet']) { const r = await a.call(`/api/deposits?companyId=${S[who].id}`); console.log(who, r.status, JSON.stringify(r.j).slice(0, 300)); }
process.exit(0);
