import { session } from './stgapi.mjs';
const a = await session(); const r = await a.call('/api/search?query=S2-43583'); console.log('search', r.status, JSON.stringify(r.j).slice(0, 300));
const w = await a.call('/api/work-orders?search=S2-43583&per_page=3'); console.log('wo', w.status, JSON.stringify(w.j).slice(0, 400));
