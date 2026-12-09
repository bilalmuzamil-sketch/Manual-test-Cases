// s69_role_appsettings.mjs — 9 Dec 2026: role "ZZ CT FinOnly" (now only Settings + Finance) gets App Settings switched on (ADD=1) or off (ADD=0), read back, saved.
import { stgStart } from './stglib.mjs'; import { RL, T } from './rolelib.mjs'; import fs from 'fs';
const OUT = new URL('./s69/', import.meta.url).pathname; const s = await stgStart(OUT); const r = RL(s); const o = {};
await r.editRole('ZZ CT FinOnly'); o.set = await r.setToggle(T.appSettings, process.env.ADD !== '0'); o.saved = await r.saveRole(); await r.editRole('ZZ CT FinOnly'); o.read = await r.readToggles({ settings: T.settings, finance: T.finance, appSettings: T.appSettings, ce: T.custCE, apar: T.apar }); o.pic = await s.shot('role');
const g = await s.call('/api/roles/d3ae3570-6673-49c1-bb07-80812d6116f9', null, 'GET'); o.codes = (g.j?.data?.fe_permissions || []).map((x) => x.code);
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
