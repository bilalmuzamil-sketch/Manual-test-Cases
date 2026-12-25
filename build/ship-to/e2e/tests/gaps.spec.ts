// gaps · lists every precondition, step and expected line the engine has no rule for (no browser). Usage: SECT=01,02 npx playwright test … tests/gaps.spec.ts
import { test } from '../../../bill-to/e2e/fixtures/test.js';
import { gaps, plain, swallowed, type Case } from '../engine.js';
import '../rules.js'; import { unread } from '../jobs.js';
import fs from 'fs'; import path from 'path';
const D = path.join(__dirname, '..', 'cases');
test('gaps', () => { let o = ''; for (const f of (process.env.SECT || '01').split(',')) { const cs: Case[] = JSON.parse(fs.readFileSync(`${D}/${f}.json`, 'utf8')); let full = 0; for (const c of cs) { const g = gaps(c); if (!g.length) full++; else o += `# ${c.id} ${c.title}\n${g.map((l) => '  ' + l).join('\n')}\n`; } for (const c of cs) for (const l of swallowed(c)) o += `SWALLOWED ${l}\n`; for (const c of cs) for (const p of plain(c).pre) if (/^Have an? (?:second )?(?:Estimate |open |No Charge |In Progress )?(work order|part sale) for/.test(p)) { const u = unread(p); if (u) o += `UNREAD ${c.id} ${u}\n`; } console.log(`section ${f}: ${full}/${cs.length} fully covered`); } fs.writeFileSync('/tmp/claude-0/shipto/gaps.txt', o); });
