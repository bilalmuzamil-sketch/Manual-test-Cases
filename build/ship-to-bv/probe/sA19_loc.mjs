// Look only: the locations this sign-in may use now.
import { start } from './lib.mjs'; const k = await start('sA19', '/customers'); for (const p of ['user/workplaces', 'staff/my-workplaces']) { const r = await k.api('GET', p); k.log(p, r.s, JSON.stringify(r.d).match(/"name":"[^"]*"/g)?.slice(0, 40)); } await k.page.screenshot({ path: k.OUT + '/p.png' }); await k.done();
