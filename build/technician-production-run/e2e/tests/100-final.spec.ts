// 100-final — the tests named in TP_IDS of run 90, on the site, one after another in one browser (../final-run.ts does the work; TP_MAKE=1 = data only, TP_DAY=-1 / 0 = halves of a two-day test).
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as R from '../round.js'; import { runOne } from '../final-run.js';
const ids = (process.env.TP_IDS || '').split(',').filter(Boolean); if (!process.env.TP_ROUND) throw new Error('100-final needs TP_ROUND');
for (const c0 of R.all().filter((c) => ids.includes(c.id)).sort((a, b) => ids.indexOf(a.id) - ids.indexOf(b.id))) test(`run ${c0.id} ${c0.title}`.slice(0, 110), async ({ s, page }) => { await runOne(c0, s, page, test.info().outputDir, (ms) => test.setTimeout(ms)); });
