// The estimate wrongly made at the test location goes back to "This customer" (V1, P3), so the counts fit the tests.
import { start } from './lib.mjs'; const { log, done, api } = await start('w193', '/customers'); for (const c of JSON.parse(process.env.CS)) { const r = await api('GET', `customers/${c}/work-orders?limit=50`); log(r.s, JSON.stringify(r.d).slice(0, 120)); } await done();
