// run · the Ship To tests of run 70, one Playwright test per TMS case, followed from their own written steps (engine.ts). SECT=<section numbers> chooses which; -g <case id> one test.
import { test } from '../../../bill-to/e2e/fixtures/test.js';
import { runCase, type Case } from '../engine.js';
import '../rules.js';
import fs from 'fs'; import path from 'path';
const D = path.join(__dirname, '..', 'cases');
for (const f of (process.env.SECT || '01').split(',')) for (const c of JSON.parse(fs.readFileSync(`${D}/${f}.json`, 'utf8')) as Case[])
  test(`${c.id} · ${c.title.replace(/^SV-\d+ - /, '').slice(0, 60)} @c${c.id}`, async ({ s, page }) => { test.setTimeout(c.pre.some((l) => /\b\d{3} Estimate work orders/.test(l)) ? 1_500_000 : +(process.env.ST_T || 300_000)); await runCase(s, page, c, test.info().outputPath()); });
