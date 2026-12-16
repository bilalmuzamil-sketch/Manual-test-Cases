// binprobe2.mjs — 16 Dec 2026, read-only: catalogue (not yet stocked) parts offered by the Add Part options endpoint — their type and id fields.
import { session } from './btapi.mjs';
const a = await session();
const r = await a.call('/api/work-orders/part/request/inventory-parts-as-options-with-remaining-catalogue-parts?pagination%5BrowsPerPage%5D=200&search=filter');
const L = r.j?.data?.collection || []; const types = {}; for (const x of L) types[x.part_type] = (types[x.part_type] || 0) + 1; console.log('types', JSON.stringify(types));
const c = L.find((x) => x.part_type !== 'inventory_part'); console.log('catalogue example keys', c ? Object.keys(c).join(',') : 'none'); if (c) console.log(JSON.stringify(c).slice(0, 500));
