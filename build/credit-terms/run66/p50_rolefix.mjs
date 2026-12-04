// p50_rolefix.mjs — 4 Dec 2026: rebuild ZZ CT FinOnly / NoCustEdit / NoAPAR / All3 with the fixed Customers-row lookup (Work orders Create & Edit back on), read every relevant box back.
import { qaStart } from './qalib.mjs'; import { RL, T } from './rolelib.mjs'; import fs from 'fs';
const OUT = new URL('./p50/', import.meta.url).pathname; const s = await qaStart(OUT); const r = RL(s); const o = {};
const woCE = { row: 'Manage work orders the core', box: 'Create & Edit' };
const want = { 'ZZ CT FinOnly': [false, false], 'ZZ CT NoAPAR': [true, false], 'ZZ CT NoCustEdit': [false, true], 'ZZ CT All3': [true, true] };
for (const [nm, [ce, apar]] of Object.entries(want)) { await r.editRole(nm); o[nm] = { set: { wo: await r.setToggle(woCE, true), ce: await r.setToggle(T.custCE, ce), apar: await r.setToggle(T.apar, apar), fin: await r.setToggle(T.finance, true) } }; o[nm].saved = await r.saveRole(); await r.editRole(nm); o[nm].back = await r.readToggles({ wo: woCE, custView: T.custView, ce: T.custCE, apar: T.apar, finance: T.finance }); o[nm].pic = await s.shot(nm.replace(/\W+/g, '')); console.log(nm, JSON.stringify(o[nm])); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
