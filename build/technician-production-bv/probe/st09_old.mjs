// STAGING, read only: old work orders at Staging Heavy Duty - 9919 with a number under S2-10000, and work orders with no customer; labor rates of the organization.
import { start } from '../../bill-to-bv/staging-before/lib.mjs'; import fs from 'fs';
const W = '/tmp/claude-0/s/251706331645/scratchpad/techprod/before'; const r = await start('st09', '/workorders');
const list = async (search, page = 1, sort = 'number', desc = false) => (await r.api(`/api/work-orders?pagination%5Bpage%5D=${page}&pagination%5BrowsPerPage%5D=100&pagination%5BsortBy%5D=${sort}&pagination%5Bdescending%5D=${desc}&search=${encodeURIComponent(search)}`));
const a = await list('S2-9'); console.log(a.status, a.text.slice(0, 900)); const row = a.json?.data?.collection || []; console.log('n', row.length, JSON.stringify(a.json?.data?.pagination || a.json?.data?.metadata || ''));
const num = x => x.number || x.work_order_number || x.workOrderNumber || x.formatted_number; const four = []; let none = 0;
await Promise.all(['S2-91', 'S2-92', 'S2-93', 'S2-94', 'S2-95', 'S2-96', 'S2-97', 'S2-98', 'S2-99', 'S2-8', 'S2-7'].map(async s => { const x = await list(s); for (const w of x.json?.data?.collection || []) if (/^S2-\d{4}$/.test(num(w) || '')) four.push(w); }));
console.log('four digits', four.length, four.slice(0, 15).map(w => [num(w), w.status?.name || w.status, w.company_name || w.companyName].join('|')).join(' ; ')); fs.writeFileSync(`${W}/four.json`, JSON.stringify(four));
for (const u of ['/api/labour-types', '/api/labor-rates', '/api/organizations/labour-types', '/api/workplaces']) { const x = await r.api(u); console.log(u, x.status, x.text.slice(0, 400)); } process.exit(0);
