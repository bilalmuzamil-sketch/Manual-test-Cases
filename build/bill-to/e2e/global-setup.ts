// global-setup.ts — before the first test: sign in once and prove (1) the sign-in works, (2) the environment HAS Bill To. A site without Bill To
// (Staging before the release, production) stops the run with that sentence instead of 300 confusing failures.
import { boot, APP, APIH } from './fixtures/boot.js';
export default async function globalSetup(): Promise<void> {
  const s = await boot('/customers');
  try {
    const r = await s.ctx.request.get(`https://${APIH}/api/customers/bill-to-options?search=zz`, { headers: { Accept: 'application/json', 'x-location-id': process.env.BT_WORKPLACE_ID || '' }, ignoreHTTPSErrors: true });
    if (r.status() === 404) throw new Error(`${APP} has no Bill To (the customers/bill-to-options call answers 404). Point BT_APP at a site that has it.`);
    console.log(`Bill To present on ${APP} (bill-to-options HTTP ${r.status()})`);
  } finally { await s.browser.close(); }
}
