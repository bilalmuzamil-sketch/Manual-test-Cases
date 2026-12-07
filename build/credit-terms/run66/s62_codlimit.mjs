// s62_codlimit.mjs — 7 Dec 2026: can Staging hold a COD / Credit Hold customer WITH a $1,000 limit (333940/333942/334103)? Customers made through New Customer's own
// call on Net 30 with limit 1000 (read back), then the term changed WITHOUT sending a limit: (a) Public API PATCH {credit_term} only, (b) Move Customers to COD/Credit Hold is
// documented to zero it (S4-R16) so not tried. Read back internal view + Public API.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs'; import { execSync } from 'child_process';
const OUT = new URL('./s62/', import.meta.url).pathname; const s = await stgStart(OUT); const m = MV(s); const o = {}; const n = String(Date.now() % 1e4); const K = fs.readFileSync('/tmp/stg-openapi/key', 'utf8').trim();
const pub = (method, id, body) => { const a = `curl -s -m 30 -X ${method} -H "Authorization: Bearer ${K}" -H "Accept: application/json" -H "Content-Type: application/json" ${body ? `--data '${JSON.stringify(body)}'` : ''} https://api.staging.shopview.com/api/v1/customers/${id}`; try { const j = JSON.parse(execSync(a, { encoding: 'utf8' })); const d = j.data || j; return { term: d.credit_term, limitCents: d.credit_limit, err: j.error ? JSON.stringify(j.error).slice(0, 160) : undefined }; } catch (e) { return 'err ' + String(e).slice(0, 100); } };
const view = async (id) => { const v = (await s.call('/api/customers/view/' + id, null, 'GET')).j?.data || {}; const c = v.company || v; return { term: c.credit_term, limit: c.credit_limit }; };
try { for (const t of ['COD', 'Credit Hold']) { const c = await m.createCustomer(`ZZ CT Pre ${t} lim ${n}`, 'Net 30', 1000); const r = (o[t] = { id: c.id, start: await view(c.id), startPub: pub('GET', c.id) });
    r.patch = pub('PATCH', c.id, { credit_term: t }); r.after = await view(c.id); r.afterPub = pub('GET', c.id); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 2500)); await s.close(); process.exit(0);
