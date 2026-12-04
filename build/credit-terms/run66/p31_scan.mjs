// p31_scan.mjs — 4 Dec 2026: page through the customers list call and tally every stored credit_term value (find blank, "NET 30"-style and unknown texts left by old imports).
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./p31/', import.meta.url).pathname; const s = await qaStart(OUT); const m = MV(s); const all = [];
for (let pg = 1; pg < 60; pg++) { const r = await m.call(`/api/customers?pagination%5BrowsPerPage%5D=200&pagination%5Bpage%5D=${pg}&search=`, null, 'GET'); const a = r.j?.data?.collection || []; all.push(...a.map((x) => ({ id: x.id, name: x.name, ct: x.credit_term, sys: x.is_system_default }))); if (a.length < 200) break; }
const tally = {}; for (const x of all) tally[JSON.stringify(x.ct)] = (tally[JSON.stringify(x.ct)] || 0) + 1;
fs.writeFileSync(OUT + 'customers.json', JSON.stringify(all)); console.log('total', all.length); console.log(JSON.stringify(tally)); console.log('system', JSON.stringify(all.filter((x) => x.sys)));
console.log('odd', JSON.stringify(all.filter((x) => x.ct === null || x.ct === '' || (typeof x.ct === 'string' && /^(NET|net|due|cod)/.test(x.ct) && !/^(Net \d+|Due on Receipt|COD)$/.test(x.ct))).slice(0, 20)));
await s.close(); process.exit(0);
