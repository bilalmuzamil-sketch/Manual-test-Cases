// p92_portal_lists.mjs — 10 Dec 2026: each BT-S16 portal contact's invoice list on sv12289 (who sees which invoice). Pictures → p90/ (git-ignored). Read-only.
import { portal } from './portallib.mjs';
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const out = {};
for (const who of (process.env.WHO || 'BT-S16-1 Payer Contact,BT-S16-2 Fleet Contact,BT-S16-3 Payer Contact').split(',')) { const P = await portal(who); const p = P.page;
  out[who] = { url: p.url(), rows: await p.locator('tbody tr').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())) }; await p.screenshot({ path: `p90/list-${who.replace(/\W+/g, '-')}.png` });
  const r2 = p.locator('tbody tr').filter({ hasText: 'S12289-20292' }).first(); if (await r2.count()) { await r2.click(); await p.waitForTimeout(5000); out[who].inv20292 = norm(await p.locator('main').first().innerText()).slice(0, 700); await p.screenshot({ path: 'p90/inv-20292.png' }); }
  await P.close(); }
console.log(JSON.stringify(out, null, 1)); process.exit(0);
