// Read only: which QuickBooks company is staging connected to (GET /api/bookkeeping/integration), and the same on qb1; and whether S2-43583 left the unexported list.
import { start } from './lib.mjs';
const OUT = 'p27'; const K = await start(OUT, '/workorders'); const { api, r, step } = K;
await step('integration', async () => { for (const p of ['/api/bookkeeping/integration', '/api/bookkeeping/integration/options-sync']) { const x = await api(p); console.log(p, JSON.stringify(x).replace(/"(access|refresh)_?token"\s*:\s*"[^"]*"/gi, '"$1":"<hidden>"').slice(0, 900)); } });
await r.browser?.close?.(); process.exit(0);
