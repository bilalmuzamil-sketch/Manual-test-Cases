// unint.mjs — 10 Dec 2026: put a section-15 payer back to NOT internal (for a re-run of 396632), with the Edit Customer body from p53 and internal:false.
import { session } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seed15.json')); const P = JSON.parse(fs.readFileSync('p53/out.json')); const tpl = JSON.parse(P.custReqs.find((r) => /customers\/change/.test(r.url)).body);
for (const n of process.argv.slice(2)) { const id = S[n].id; const r = await a.call('/api/customers/change', { ...tpl, name: n, id, internal: false }); const g = await a.call(`/api/customers/${id}`); console.log(n, r.status, JSON.stringify(g.j).match(/"internal":[a-z]+/)?.[0]); }
process.exit(0);
