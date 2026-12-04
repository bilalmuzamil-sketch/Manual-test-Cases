// p135_data.mjs — 4 Dec 2026, run 66 Staging re-check of the DATA-based moves on the current build (one live pass, ~18:10 UTC):
// (a) a customer saved with a blank / "NET 30" credit term — does the app still fill/normalise it? (333847/848/856/879/940/943/970/016/017/077/333942/334103)
// (b) every location of the organization still has a time zone (334009); (c) the organization's Credit Terms settings record exists (334097, 333961/963/993).
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p135/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
try {
  await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000);
  for (const [k, term] of [['blank', ''], ['null', null], ['NET30caps', 'NET 30']]) { const c = await m.createCustomer(`ZZ CT Recheck ${k} ${T}`, term, 0); const v = c.id ? (await m.call('/api/customers/view/' + c.id, null, 'GET')).j?.data?.company : null; o[k] = { status: c.status, stored: v ? v.credit_term : JSON.stringify(c.j).slice(0, 160) }; }
  const L = await m.call('/api/locations', null, 'GET'); const list = L.j?.data?.collection || L.j?.data || []; o.locations = { status: L.status, zones: (Array.isArray(list) ? list : []).map((x) => [x.name, x.timezone ?? x.time_zone ?? x.workplace_timezone ?? '(field?)']) , raw: Array.isArray(list) && list.length ? undefined : JSON.stringify(L.j).slice(0, 200) };
  const ct = await m.call('/api/organizations/finance/credit-terms', null, 'GET'); o.settings = { status: ct.status, hasDefault: /"is_default":true/.test(JSON.stringify(ct.j)) };
  await p.goto(`https://${s.HOST}/administration/locations`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); o.locRows = (await p.locator('main tbody tr').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').slice(0, 140)); o.pic = await s.shot('locations');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
