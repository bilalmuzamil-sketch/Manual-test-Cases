// s08_imported.mjs — 15 Dec 2026, Rule 160: STAGING before Bill To — the "as today" baseline for 296857 ("An imported historical invoice has no Bill To and
// keeps its imported values" — PRD Out of scope: "Historical imports and AccountingHub manual invoices. No Bill To; unchanged."): list the imported work
// orders at Staging Heavy Duty and Staging Lethbridge (the same call the Imported filter makes) and save the first few with every field, so the same
// records can be compared after Bill To reaches Staging. Read-only. Output stg/s08/out.json.
import { session } from './stgapi.mjs'; import fs from 'fs';
const O = new URL('./s08/', import.meta.url).pathname; fs.mkdirSync(O, { recursive: true }); const o = { at: new Date().toISOString() };
for (const [k, loc] of [['HD', 'b3c8c820-f815-4cf1-8938-10956c5ee71a'], ['FW', 'f8a8b802-7780-4b16-bf10-343caeb616b2']]) { const a = await session('admin', loc);
  const r = await a.call('/api/work-orders-imported?pagination%5BrowsPerPage%5D=10&pagination%5Bpage%5D=1'); const d = r.j?.data || {}; const rows = d.collection || d.work_orders || d.data || (Array.isArray(d) ? d : []);
  o[k] = { status: r.status, total: d.pagination?.rowsNumber ?? d.total ?? rows.length, first: rows.slice(0, 5) }; }
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ HD: { s: o.HD.status, n: o.HD.total, keys: Object.keys(o.HD.first[0] || {}).slice(0, 25), ex: o.HD.first.slice(0, 2) }, FW: { s: o.FW.status, n: o.FW.total } }).slice(0, 2500));
