// d81_restore_toast.mjs — 4 Dec 2026: d77s deactivated "QA Mud Toast Check", a term another tester created while d77s was running (it was in neither starting list).
// Put it back to Active and read both tabs back.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./d81/', import.meta.url).pathname; const s = await qaStart(OUT); const c = CT(s); const o = {}; const nm = 'QA Mud Toast Check';
await c.open('Inactive'); o.inactiveBefore = (await c.names()).includes(nm); if (o.inactiveBefore) o.re = await c.menu(nm, 'Reactivate');
await c.open(); o.activeAfter = (await c.names()).includes(nm); await c.open('Inactive'); o.inactiveAfter = (await c.names()).includes(nm); o.pic = await s.shot('after');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
