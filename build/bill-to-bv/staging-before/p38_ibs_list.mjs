// 10 Dec 2026 — READ ONLY: IBS on staging (QA lead: "IBS is enabled on staging, find the customers having it in their profile").
// Lists customers whose profile holds an IBS number + the organization's IBS settings. Output goes to the path given (scratchpad), never under build/.
import { login, api, changeLocation } from '../../testing-tools/staging-admin.mjs';
import fs from 'fs';
const out = process.argv[2]; if (!out || out.includes('/build/')) throw new Error('give a scratchpad output path');
const { sessCookie: s } = await login('admin'); await changeLocation(s, 'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const get = async p => (await api(s, 'GET', p)).body;
let rows = []; for (let page = 1; page < 80; page++) { const d = await get(`/api/customers?pagination[page]=${page}&pagination[rowsPerPage]=200`);
  const data = d?.data ?? {}; const col = data.customers || data.collection || (Array.isArray(data) ? data : []); if (!col.length) break; rows = rows.concat(col); if (col.length < 200) break; }
const ib = rows.filter(r => ![null, undefined, false, 0, '', '0'].includes(r.ibs));
const res = { customers: rows.length, withIbs: ib.length, ibsSettings: await get('/api/ibs/settings'), workplaceMappings: await get('/api/ibs/settings/workplace-mappings'),
  list: ib.map(r => ({ id: r.id, name: r.name, ibs: r.ibs, updated: r.updated_at, created: r.created_at })) };
fs.writeFileSync(out, JSON.stringify(res, null, 1));
console.log('customers', rows.length, '| with an IBS number', ib.length, '| IBS settings', JSON.stringify(res.ibsSettings).slice(0, 300));
process.exit(0);
