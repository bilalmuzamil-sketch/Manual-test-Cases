// p105_depstatus.mjs — 10 Dec 2026: what qb1 answers to the deposit "Collect In Portal" re-check for a work order (GET /api/customer-portal/deposit-collection-status/<wo>). Read only.
import { session } from './btapi.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const a = await session();
for (const k of ['BT-S16-5', 'BT-S16-4']) { const r = await a.call('/api/customer-portal/deposit-collection-status/' + S[k].id); console.log(k, r.status, JSON.stringify(r.j).slice(0, 400)); }
process.exit(0);
