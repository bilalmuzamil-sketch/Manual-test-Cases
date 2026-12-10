// fixint.mjs — 10 Dec 2026, Bill To section 15: seed15's setCustomer did not set internal (read back false). Re-save each internal test customer with
// the exact body the Edit Customer window sent (p53/out.json custReqs), name and id swapped; read back "internal".
import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed15.json')); const P = JSON.parse(fs.readFileSync('p53/out.json')); const tpl = JSON.parse(P.custReqs.find((r) => /customers\/change/.test(r.url)).body);
for (const n of ['BT-S15-1 Internal Shop', 'BT-S15-4 Internal Shop', 'BT-S15-5 Internal Shop', 'BT-S15-7 Internal Shop']) { const id = S[n].id; const r = await a.call('/api/customers/change', { ...tpl, name: n, id });
  const g = await a.call(`/api/customers/${id}`); console.log(n, r.status, r.status >= 300 ? JSON.stringify(r.j).slice(0, 200) : '', JSON.stringify(g.j).match(/"internal":[a-z]+/)?.[0]); }
process.exit(0);
