// Read only: which staging locations own the shop codes seen on CAN Staging invoices (S333-, SV01-, PV01-, S747-), plus QB Location (MQ123).
import { start } from './lib.mjs';
import fs from 'fs';
const K = await start('p29', '/workorders'); const { api, r } = K; let list = [];
for (let p = 1; p < 20; p++) { const w = await api('/api/workplaces?page=' + p + '&perPage=200'); const c = w.json?.data?.collection || []; if (!c.length) break; list = list.concat(c); }
const uniq = [...new Map(list.map(w => [w.id, w])).values()]; console.log('LOCATIONS', uniq.length);
const want = /^(333|V01|747|MQ123)$/i; const hit = uniq.filter(w => want.test(String(w.shop_id || '').trim()) || /QB/i.test(w.name || ''));
const out = hit.map(w => ({ id: w.id, name: w.name, shop_id: w.shop_id, country: w.country_code, city: w.city })); console.log(JSON.stringify(out, null, 0));
fs.writeFileSync('records-p29.json', JSON.stringify(out, null, 1)); await r.browser?.close?.(); process.exit(0);
