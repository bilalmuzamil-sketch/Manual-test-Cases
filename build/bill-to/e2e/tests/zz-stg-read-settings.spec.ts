// zz-stg-read-settings.spec.ts — 16 Dec 2026, Staging: READ-ONLY. The organization's document design (modern/legacy) and every location's Remit To,
// before the Remit-To document tests (10000926, 10000935, 10005339, 10005478, 10005479) change anything. Facts → /tmp/claude-0/stg-settings.json.
import { test } from '../fixtures/test.js';
import { call } from '../fixtures/api.js';
import fs from 'fs';

test('read document design and locations @readSettings', async ({ s }) => {
  const design = (await call(s, '/api/organizations/invoice-settings/view')).j?.data;
  const wp = (await call(s, '/api/workplaces')).j?.data; const list: any[] = Array.isArray(wp) ? wp : (wp?.collection || wp?.workplaces || []);
  const locs = list.map((w: any) => { const o: Record<string, unknown> = { id: w.id, name: w.name }; for (const [k, v] of Object.entries(w)) if (/remit|address|city|province|state|postal|country|time/i.test(k)) o[k] = v; return o; });
  const mine = (await call(s, '/api/staff/my-workplaces')).j?.data;
  fs.writeFileSync('/tmp/claude-0/stg-settings.json', JSON.stringify({ design, locs, mine: (Array.isArray(mine) ? mine : (mine?.workplaces || [])).map((w: any) => ({ id: w.id, name: w.name })) }, null, 1));
  console.log('design', JSON.stringify(design).slice(0, 300), 'locations', locs.length);
});
