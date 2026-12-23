// 10 · The address reader on the sentences with a phone and a tax (no site needed).
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import { parseAddrs } from '../engine.js'; import fs from 'fs'; import path from 'path';
test.skip(!process.env.ST_PARSE, 'only by hand'); test('10 · parse', () => { for (const f of ['06', '11']) for (const c of JSON.parse(fs.readFileSync(path.join(__dirname, `../cases/${f}.json`), 'utf8'))) for (const p of c.pre) if (/Contact Phone/.test(p)) console.log('P', c.id, JSON.stringify(parseAddrs(p))); });
