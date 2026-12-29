// 123-clocked-now — read only: opens the report fresh and prints a technician's row and lines (WHO), and the requests' answers.
import { test } from '../../../bill-to/e2e/fixtures/test.js'; import * as E from '../engine.js';
test('now', async ({ s, page }) => { void s; const p = page; await E.openReports(p); await E.openTP(p); await E.bring(p, process.env.WHO!); const r = (await E.grid(p)).find((q) => q.name === process.env.WHO); console.log('ROW', JSON.stringify(r?.cells)); });
