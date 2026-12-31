// 162-my-list — writes the names of the locations the test admin can open right now (at most 100) to OUT; the plan of a round gives every other place an own administrator.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import { call } from '../../../bill-to/e2e/fixtures/api.js'; import fs from 'fs';
test('list', async ({ s }) => { const j = (await call(s, '/api/staff/my-workplaces')).j?.data; const L: any[] = Array.isArray(j) ? j : j?.workplaces || j?.collection || []; fs.writeFileSync(process.env.OUT!, JSON.stringify(L.map((x) => x.name))); console.log('LIST', L.length); });
