// Read-only: stocked parts at 9919; Request part dialog labels on a throwaway WO is NOT done here.
import { start } from './lib.mjs';
const OUT = 'p03'; const K = await start(OUT, '/workorders'); const { api, r, page, T, location } = K;
console.log('LOCATION', await location());
for (let pg = 1; pg <= 4; pg++) { const x = await api(`/api/inventory/parts?limit=50&page=${pg}`); const c = x.json?.data?.collection || [];
  for (const p of c) if ((p.quantity || 0) >= 3 && p.sell_price > 0) console.log('P', JSON.stringify({ pn: p.part_number, name: (p.name || '').slice(0, 30), q: p.quantity, bins: (p.binLocations || []).map(b => [b.binLocationName || b.name, b.quantity]).slice(0, 2), sell: p.sell_price, fixed: p.is_fixed_price, core: p.is_core, cc: p.core_charge, env: p.environmental_charge, wp: p.workplace_id.slice(0, 8) })); }
await r.browser?.close?.(); process.exit(0);
