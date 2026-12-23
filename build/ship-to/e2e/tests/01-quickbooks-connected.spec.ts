// 01 · Read only: which locations of this site are connected to QuickBooks? Asks the app's own /api/bookkeeping/integration once per location.
import { test, expect } from '../../../bill-to/e2e/fixtures/test.js';
import { call } from '../../../bill-to/e2e/fixtures/api.js';
test('01 · QuickBooks connection per location', async ({ s }) => {
  const r = await call(s, '/api/staff/my-workplaces'); let L: any[] = r.j?.data?.collection || r.j?.data || [];
  if (!Array.isArray(L) || !L.length) { const w = await call(s, '/api/workplaces'); L = w.j?.data?.collection || w.j?.data || []; console.log('my-workplaces', r.status, 'workplaces', w.status); }
  let n = 0;
  for (const w of L) { const id = w.id || w.workplace_id; const q = await call(s, '/api/bookkeeping/integration', undefined, undefined, id); const d = q.j?.data || {};
    const on = !!d.options || !!d.mappingValidation;   // the authUrl key is in both answers, empty when connected
 if (on) n++; console.log('LOC', w.name, '|', q.status, '|', on ? 'CONNECTED' : 'not connected', '| fields', Object.keys(d).slice(0, 12).join(',')); }
  expect(L.length, 'locations read').toBeGreaterThan(0);
});
