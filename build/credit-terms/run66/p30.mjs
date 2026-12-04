// p30.mjs — 4 Dec 2026: where does the API carry a customer's credit term (GET /api/customers/<id>, list), and is there a Data Import page for customers?
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./p30/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {};
const one = await m.call('/api/customers/ef349d06-4a94-4038-8c1e-58d32e44acfb', null, 'GET'); o.oneKeys = JSON.stringify(one.j).slice(0, 1500);
const list = await m.call('/api/customers?pagination%5BrowsPerPage%5D=3&pagination%5Bpage%5D=1&search=', null, 'GET'); o.list = JSON.stringify(list.j).slice(0, 1500);
for (const path of ['/administration/data-import', '/administration/data-imports', '/administration/import', '/administration/customers-import', '/administration/imports']) { await p.goto(`https://${s.HOST}${path}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3500); o[path] = [p.url(), (await p.locator('main, .q-page').first().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 300)]; }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 6000)); await s.close(); process.exit(0);
