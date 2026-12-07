// s53_blankcust.mjs — 7 Dec 2026 (QA lead: "You make them blank"): on STAGING, can Edit Customer's own save call store a blank term? create on Net 30, then change with
// credit_term " " (a single space — production's old code stores it as-is, p166), "", null; read back from the internal view AND the Public API. Four customers for
// 333847 / 333856 / 333943 (limit 500) / 334016.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs'; import { execSync } from 'child_process';
const OUT = new URL('./s53/', import.meta.url).pathname; const s = await stgStart(OUT); const m = MV(s); const o = {}; const T = String(Date.now() % 1e4); const K = fs.readFileSync('/tmp/stg-openapi/key', 'utf8').trim();
const pub = (id) => { try { const j = JSON.parse(execSync(`curl -s -m 30 -H "Authorization: Bearer ${K}" -H "Accept: application/json" https://api.staging.shopview.com/api/v1/customers/${id}`, { encoding: 'utf8' })); return JSON.stringify((j.data || j).credit_term) + ' limit ' + JSON.stringify((j.data || j).credit_limit); } catch (e) { return 'err'; } };
const view = async (id) => { const v = (await s.call('/api/customers/view/' + id, null, 'GET')).j?.data || {}; return JSON.stringify((v.company || v).credit_term); };
try { for (const [tag, val, lim] of [['847', ' ', 0], ['856', ' ', 0], ['943', ' ', 500], ['016', ' ', 0], ['empty', '', 0], ['null', null, 0]]) { const nm = `ZZ CT Blank${tag} ${T}`;
    const c = await m.createCustomer(nm, 'Net 30', lim); const r = (o[tag] = { create: c.status, id: c.id });
    if (c.id) { const ch = await m.change(c.id, nm, val, lim); r.change = [ch.status, ch.status >= 300 ? JSON.stringify(ch.j).slice(0, 200) : undefined]; r.view = await view(c.id); r.pub = pub(c.id); } fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
