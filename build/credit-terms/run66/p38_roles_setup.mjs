// p38_roles_setup.mjs — 4 Dec 2026, run 66: create the ZZ custom roles the permission tests need (from the Service Manager template) and reset the out-of-the-box roles (Rule 118).
import { qaStart } from './qalib.mjs'; import { RL, T } from './rolelib.mjs'; import fs from 'fs';
const OUT = new URL('./p38/', import.meta.url).pathname; const s = await qaStart(OUT); const r = RL(s); const o = {};
const base = { settings: [T.settings, true], finance: [T.finance, true] };
const roles = { 'ZZ CT FinOnly': { ...base, ce: [T.custCE, false], apar: [T.apar, false] }, 'ZZ CT NoAPAR': { ...base, ce: [T.custCE, true], apar: [T.apar, false] }, 'ZZ CT NoCustEdit': { ...base, ce: [T.custCE, false], apar: [T.apar, true] }, 'ZZ CT All3': { ...base, ce: [T.custCE, true], apar: [T.apar, true] },
  'ZZ CT NoFinance': { settings: [T.settings, true], app: [T.appSettings, true], service: [T.service, true], parts: [T.parts, true], finance: [T.finance, false], integ: [T.integrations, true], di: [T.dataImport, true], wages: [T.wages, true] } };
for (const [nm, tg] of Object.entries(roles)) { try { o[nm] = await r.createRole(nm, 'Service Manager', tg); await r.editRole(nm); o[nm].readBack = await r.readToggles(Object.fromEntries(Object.entries(tg).map(([k, [sp]]) => [k, sp]))); } catch (e) { o[nm] = { ERR: String(e).slice(0, 200) }; } console.log(nm, JSON.stringify(o[nm])); }
for (const nm of ['Parts Manager', 'Service Manager', 'Senior Service Advisor', 'Sales Representative', 'Technician', 'Office User']) { try { o['reset ' + nm] = await r.resetRole(nm); } catch (e) { o['reset ' + nm] = { ERR: String(e).slice(0, 200) }; } console.log(nm, JSON.stringify(o['reset ' + nm])); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
