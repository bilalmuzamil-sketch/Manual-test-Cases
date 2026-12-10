// accwait2.mjs — 10 Dec 2026: does AccountingHub (qb1) list these invoice numbers yet? NUMS=20307,20308 → prints the ones found ("S-<n>"). Read only.
import { session } from './btapi.mjs';
const a = await session(); const want = (process.env.NUMS || '20307,20308').split(','); const r = await a.call('/api/accounting/invoices?page=1&per_page=100');
const t = JSON.stringify(r.j || ''); console.log(r.status, want.filter((n) => t.includes('S-' + n) || t.includes('S12289-' + n)).join(',') || 'none'); process.exit(0);
