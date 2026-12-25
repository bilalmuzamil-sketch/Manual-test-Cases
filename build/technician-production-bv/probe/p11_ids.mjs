// Read-only: ids of our own technicians, labour types, vehicle/customer lists needed for seeding.
import { open } from './common.mjs'; import fs from 'fs'; const k = await open('p11', '/workorders'), { log, done, api } = k;
const arr = d => Array.isArray(d) ? d : (d && Object.values(d).find(Array.isArray)) || [];
const s = arr((await api('GET', 'staff?limit=400')).d); log('OURS', s.filter(x => /Test-SV-13755/.test(JSON.stringify(x))).map(x => [x.last_name || x.name, x.id, x.staff_id])); log('KEYS', Object.keys(s[0] || {}).join(','));
const me = s.filter(x => /ShopView/.test(x.last_name || x.name || '')).map(x => [x.first_name, x.role_label || x.role, x.time_clock ?? x.is_clockable, x.is_technician ?? x.technician, x.id, x.staff_id]); log('QUICK', me);
for (const u of ['labour-types', 'labor-types', 'labour-types?limit=5']) { const r = await api('GET', u); log(u, r.s, JSON.stringify(r.d).slice(0, 300)); }
await done();
