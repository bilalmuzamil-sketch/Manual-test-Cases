// binprobe.mjs — 16 Dec 2026, read-only: shapes of the inventory endpoints used to stock a fresh part (bin locations, categories, catalogue parts).
import { session } from './btapi.mjs';
const a = await session();
for (const p of ['/api/inventory/bin-locations', '/api/inventory/bin-locations?limit=50', '/api/inventory/categories', '/api/parts-catalogue/catalogue-parts-that-are-not-on-location?pagination[rowsPerPage]=2&pagination[page]=1']) {
  const r = await a.call(p); console.log(p, 'HTTP', r.status, typeof r.j === 'string' ? r.j.slice(0, 200) : JSON.stringify(r.j).slice(0, 400)); }
