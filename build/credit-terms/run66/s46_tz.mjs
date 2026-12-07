// s46_tz.mjs — 7 Dec 2026: is there a Staging location with NO time zone (334009)? Read-only: every workplace list the session can read, with its timezone.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s46/', import.meta.url).pathname; const s = await stgStart(OUT); const o = {};
for (const u of ['/api/staff/my-workplaces', '/api/workplaces', '/api/workplaces/list', '/api/locations', '/api/organization/workplaces', '/api/administration/locations', '/api/workplace']) { const r = await s.call(u, null, 'GET'); const col = r.j?.data?.collection || r.j?.data?.workplaces || r.j?.data || []; o[u] = [r.status, Array.isArray(col) ? col.map((w) => [w.name, w.timezone ?? w.time_zone ?? null, w.id]) : JSON.stringify(r.j).slice(0, 200)]; }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
