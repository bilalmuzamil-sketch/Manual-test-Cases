// s50_orgset.mjs — 7 Dec 2026 (334097): what GET /api/organizations/settings returns for the Staging organization (does a settings record exist?). Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s50/', import.meta.url).pathname; const s = await stgStart(OUT); const o = {};
const r = await s.call('/api/organizations/settings', null, 'GET'); o.settings = [r.status, JSON.stringify(r.j).slice(0, 1500)];
const t = await s.call('/api/organizations/finance/credit-terms', null, 'GET'); o.terms = [t.status, JSON.stringify(t.j).slice(0, 600)];
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await s.close(); process.exit(0);
