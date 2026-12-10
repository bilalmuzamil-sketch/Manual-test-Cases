// accwait.mjs — 10 Dec 2026: print AccountingHub's onboarding-sync status on qb1 (GET /api/accounting-onboarding/status) — used to start the
// AccountingHub re-checks only after the first sync has finished (Dipesh: new invoices wait behind ~20,000 records). Read only.
import { session } from './btapi.mjs';
const a = await session(); const r = await a.call('/api/accounting-onboarding/status'); console.log(r.status, JSON.stringify(r.j).slice(0, 700)); process.exit(0);
