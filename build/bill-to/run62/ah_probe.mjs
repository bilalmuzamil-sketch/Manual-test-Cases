// ah_probe.mjs — 15 Dec 2026: read-only. Is AccountingHub answering on the QA site? Positive control = a normal ShopView endpoint on the same session.
import { session } from './btapi.mjs';
const a = await session();
for (const p of ['/api/customers?limit=1', '/api/accounting-onboarding/status', '/api/accounting/settings', '/api/accounting/invoices?page=1&per_page=5']) {
  for (let t = 1; t <= 2; t++) { const r = await a.call(p); console.log(new Date().toISOString().slice(11, 19), p, 'try', t, 'HTTP', r.status, typeof r.j === 'string' ? r.j.slice(0, 120).replace(/\s+/g, ' ') : JSON.stringify(r.j).slice(0, 160)); await new Promise((x) => setTimeout(x, 3000)); } }
