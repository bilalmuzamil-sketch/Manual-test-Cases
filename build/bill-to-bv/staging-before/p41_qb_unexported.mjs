// 10 Dec 2026 — READ ONLY: the whole QB Unexported list (every page, every group), our Bill To rows only.
// Answers: which of our before-release invoices are still NOT in QuickBooks (the QuickBooks release-day tests depend on it).
import { login, api, changeLocation } from '../../testing-tools/staging-admin.mjs';
import fs from 'fs';
const out = process.argv[2]; if (!out || out.includes('/build/')) { console.error('give a scratchpad output path'); process.exit(2); }
const { sessCookie: s } = await login('admin'); await changeLocation(s, 'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const res = {};
for (const g of ['all']) { const rows = []; let total = null;
  for (let p = 1; p < 200; p++) { const q = `pagination[page]=${p}&pagination[rowsPerPage]=100`;
    const r = await api(s, 'GET', '/api/bookkeeping/unexported-items?' + q); const d = r.body?.data ?? r.body;
    if (r.status !== 200) { console.log(g, 'status', r.status, JSON.stringify(r.body).slice(0, 200)); break; }
    const c = d?.collection || []; total = d?.metadata?.totalRecords ?? total; rows.push(...c); if (c.length < 100) break; }
  const ours = rows.filter(x => /Test-SV-12289|BT-/.test(JSON.stringify(x)));
  res[g] = { total, read: rows.length, groups: rows.reduce((a, x) => (a[x.group] = (a[x.group] || 0) + 1, a), {}), ours: ours.map(x => ({ group: x.group, number: x.number, type: x.typeLabel || x.type, customer: x.customer || x.vendor, date: x.date, error: (x.errorMessage || '').slice(0, 120) })) };
  console.log(g, 'total', total, 'read', rows.length, 'ours', ours.length); }
fs.writeFileSync(out, JSON.stringify(res, null, 1)); for (const x of res.all.ours) console.log(x.number, x.type, x.customer, x.date, x.error.slice(0, 60));
