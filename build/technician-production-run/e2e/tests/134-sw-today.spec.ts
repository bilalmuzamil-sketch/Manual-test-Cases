// 134-sw-today — only when the developer comes on a later day than 30 Dec: moves the 1.50 hours record of the shops SW=2,3,4,8,9 to today (01:31 or later, shop time Europe/London).
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as W from '../onhold-switches.js';
for (const n of (process.env.SW || '2,3,4,8,9').split(',')) test(`today ${n}`, async ({ s }) => { test.setTimeout(240_000); const X = await W.open(s, n); await W.signIn(X); await W.moveToToday(X); await X.close(); });
