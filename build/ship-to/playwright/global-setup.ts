// global-setup.ts — before the first test: sign in once, and stop with ONE clear sentence if the sign-in, the location or the feature is missing, instead of hundreds of confusing failures.
import { boot, APP, APIH } from './fixtures/boot.js';
export default async function globalSetup(): Promise<void> {
  const s = await boot('/customers');
  try {
    const get = async (p: string) => { const r = await s.ctx.request.get(`https://${APIH}${p}`, { headers: { Accept: 'application/json', 'x-location-id': process.env.BT_WORKPLACE_ID || '' }, ignoreHTTPSErrors: true }); return { status: r.status(), j: await r.json().catch(() => null) }; };
    const c = (await get('/api/customers?limit=1')).j?.data; const list: any[] = Array.isArray(c) ? c : c?.collection || c?.customers || []; const id = list[0]?.id;
    if (id) { const r = await get(`/api/customers/${id}/ship-to-addresses`); if (r.status === 404) throw new Error(`${APP} has no Ship To (the customer's Ship To addresses answer 404). Point BT_APP at a site that has it.`); console.log(`Ship To is present on ${APP}`); }
  } finally { await s.browser.close(); }
}
