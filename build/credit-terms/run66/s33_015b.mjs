// s33_015b.mjs — 7 Dec 2026, run 66 334015 continued: (a) term A2 with lower-case letters "Zz Ct015 Mixed <T>" (held by nobody) and a contacts-import customer E whose
// credit term is A2 in CAPITALS → stored spelling + A2 count; (b) customer B (from s32) set inactive in AccountingHub (its customer status; the page does not load in this
// session, so AccountingHub's own customer save call is used) → Net 30 count again.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { MV } from './mvlib.mjs'; import { IMP, CONTACT_COLS, csvOf } from './implib.mjs'; import fs from 'fs';
const OUT = new URL('./s33/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s), m = MV(s), im = IMP(s, OUT); const P = JSON.parse(fs.readFileSync(new URL('./s32/out.json', import.meta.url), 'utf8')); const T = P.T; const o = {};
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const rows = async () => { await c.open('Active'); return p.evaluate(() => Object.fromEntries([...document.querySelectorAll('main tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\b(info|lock|Default|more_horiz)\b/g, '').replace(/\s+/g, ' ').trim())).map((c) => [c[0], { customers: c[2], vendors: c[3] }]))); };
try { const A2 = `Zz Ct015 Mixed ${T}`; o.A2 = A2; o.mk = await c.create(A2, 'net', 15); o.a2before = (await rows())[A2];
  const E = `ZZ CT015 E ${T}`; o.imp = (await im.run('contacts', csvOf(CONTACT_COLS, [{ company_name: E, address_1: '1 Test Street', city: 'Calgary', state_or_province: 'AB', postal_code: 'T2P 1A1', credit_terms: A2.toUpperCase(), credit_limit: '', first_name: 'ZZ', last_name: 'C015' }]), '015-import-E')).toasts; o.sent = A2.toUpperCase();
  const sr = await m.call('/api/search?q=' + encodeURIComponent(E), null, 'GET'); const it = (sr.j?.data?.groups || []).flatMap((g) => g.items || []).find((i) => i.type === 'customers' && i.primary === E); if (it) { const v = await m.call('/api/customers/view/' + it.id, null, 'GET'); o.storedE = v.j?.data?.company?.credit_term; }
  const r = await rows(); o.a2after = r[A2]; o.net = r['Net 30']; o.pic1 = await s.shot('015-counts-after-E');
  const id = P.acc.id; const g0 = await m.call('/api/accounting/customers/' + id, null, 'GET'); o.acc0 = g0.status; const cur = g0.j?.customer || g0.j?.data || g0.j; o.accKeys = cur ? Object.keys(cur).slice(0, 30) : null;
  for (const [meth, body] of [['PATCH', { is_active: false }], ['PUT', { ...(cur || {}), is_active: false }]]) { const r2 = await m.call('/api/accounting/customers/' + id, body, meth); o['set_' + meth] = [r2.status, JSON.stringify(r2.j).slice(0, 200)]; const g1 = await m.call('/api/accounting/customers/' + id, null, 'GET'); const now = (g1.j?.customer || g1.j?.data || g1.j)?.is_active; o['active_after_' + meth] = now; if (now === false) break; }
  const r3 = await rows(); o.netAfterInactive = r3['Net 30']; o.pic2 = await s.shot('015-counts-after-inactive');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
save(); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
