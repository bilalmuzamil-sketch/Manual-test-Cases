// s2_seed.mjs — 4 Dec 2026, run 66 (333754): three new terms held by exactly 1, 2 and 3 customers (moved from COD with Move Customers).
import { qaStart } from './qalib.mjs'; import { CT, moveN, countOf } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./s2seed/', import.meta.url).pathname; const s = await qaStart(OUT); const c = CT(s); const o = {};
for (const [nm, d, n] of [['ZZ Held By 1', 5, 1], ['ZZ Held By 2', 6, 2], ['ZZ Held By 3', 8, 3]]) { o[nm] = { create: await c.create(nm, 'net', d) }; const have = (await countOf(s, c, nm)) || 0; o[nm].had = have; if (have < n) o[nm].move = await moveN(s, c, 'COD', n - have, nm); o[nm].now = await countOf(s, c, nm); console.log(nm, JSON.stringify(o[nm]).slice(0, 400)); }
await c.open(); o.rows = await s.page.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => [...tr.querySelectorAll('td')].slice(0, 4).map((t) => t.innerText.replace(/\s+/g, ' ').trim())).filter((r) => /Held By/.test(r[0])));
console.log(JSON.stringify(o.rows)); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
