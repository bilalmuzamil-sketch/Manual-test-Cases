// 165-quiet — new empty standing locations (NAMES="TP Quiet 1|TP Quiet 2") for repeats: the older ones hold so many technicians that a test's own rows are out of the picture. Our own administrator (../stand.ts) gets them too. Use with TP_FORCE.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import { stand } from '../stand.js'; import * as PL from '../place.js';
test('quiet', async ({ s }) => { test.setTimeout(600_000); for (const n of process.env.NAMES!.split('|')) console.log('QUIET', n, await PL.newLoc(s, n)); await stand(s); });
