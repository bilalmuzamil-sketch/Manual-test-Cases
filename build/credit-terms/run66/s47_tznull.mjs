// s47_tznull.mjs — 7 Dec 2026: can a Staging location be saved with NO time zone (334009)? Target: throwaway "ZZAUTOTEST C614715 Empty Location".
// POST /api/workplaces/change (the app's updateWorkplace) with the location's own record and timezone null, then "" — each read back from /api/workplaces. Rule 107.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s47/', import.meta.url).pathname; const s = await stgStart(OUT); const o = {}; const ID = process.env.WPID || '21315d41-98ac-48a7-9f32-426e5cf79bf8';
const read = async () => { const r = await s.call('/api/workplaces', null, 'GET'); return (r.j?.data?.collection || r.j?.data || []).find((w) => w.id === ID); };
const w = await read(); o.before = JSON.stringify(w).slice(0, 1200);
for (const [tag, val] of [['null', null], ['empty', ''], ['omit', undefined]]) { const body = { ...w, workplace_id: ID, tax_id: w.tax?.id }; if (val === undefined) delete body.timezone; else body.timezone = val; const r = await s.call('/api/workplaces/change', body, 'POST'); const rb = await read(); o[tag] = [r.status, JSON.stringify(r.j).slice(0, 400), 'readback tz=' + JSON.stringify(rb?.timezone)]; if (rb && !rb.timezone) break; }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); await s.close(); process.exit(0);
