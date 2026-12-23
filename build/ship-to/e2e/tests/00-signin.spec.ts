// 00 · First thing to run once the sign-in arrives: the right site, the right version, the Ship To calls answer, AccountingHub / QuickBooks state.
import { test, expect } from '../../../bill-to/e2e/fixtures/test.js';
import { call } from '../../../bill-to/e2e/fixtures/api.js';
test('00 · site ready for Ship To', async ({ s, page }) => {
  const v = await page.locator('meta[name=app-version]').getAttribute('content'); console.log('SITE', page.url(), v);
  const c = await call(s, '/api/customers?per_page=1'); console.log('customers', c.status);
  const g = await call(s, '/api/ship-to-addresses/suggestions?search=st'); console.log('ship-to suggestions', g.status, JSON.stringify(g.j).slice(0, 300));
  const q = await call(s, '/api/bookkeeping/integration'); console.log('quickbooks', q.status, JSON.stringify(q.j).slice(0, 200));
  expect(v).toBeTruthy(); expect(g.status, 'Ship To is on this site').not.toBe(404);
});
