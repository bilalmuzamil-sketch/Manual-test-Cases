// s32_015.mjs — 7 Dec 2026, run 66 334015 on STAGING Heavy Duty: Customers counts include odd spellings and every status.
// term A (own, held by nobody) → Net 30 count B → contacts import: customer B "NET 30", C "net30", D term A in CAPITALS → counts → customer B inactive on its
// AccountingHub customer page (Accounting module: customer status) → counts again.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { MV } from './mvlib.mjs'; import { IMP, CONTACT_COLS, csvOf } from './implib.mjs'; import fs from 'fs';
const OUT = new URL('./s32/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s), m = MV(s), im = IMP(s, OUT); const T = String(Date.now() % 10000).padStart(4, '0'); const o = { T };
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const rows = async () => { await c.open('Active'); return p.evaluate(() => Object.fromEntries([...document.querySelectorAll('main tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.innerText.replace(/\b(info|lock|Default|more_horiz)\b/g, '').replace(/\s+/g, ' ').trim())).map((c) => [c[0], { customers: c[2], vendors: c[3] }]))); };
try { const A = `ZZ CT015 A ${T}`; o.A = A; o.mk = await c.create(A, 'net', 15); const r0 = await rows(); o.netB = r0['Net 30']; o.a0 = r0[A]; o.pic0 = await s.shot('015-counts-before');
  const N = (k) => `ZZ CT015 ${k} ${T}`; const base = { address_1: '1 Test Street', city: 'Calgary', state_or_province: 'AB', postal_code: 'T2P 1A1', credit_limit: '', first_name: 'ZZ', last_name: 'C015' };
  o.imp = await im.run('contacts', csvOf(CONTACT_COLS, [{ ...base, company_name: N('B'), credit_terms: 'NET 30' }, { ...base, company_name: N('C'), credit_terms: 'net30' }, { ...base, company_name: N('D'), credit_terms: A.toUpperCase() }]), '015-import'); o.imp = { toasts: o.imp.toasts, preview: o.imp.preview?.slice(-3), pics: [o.imp.picPreview, o.imp.picAfter] }; save();
  o.stored = {}; for (const k of ['B', 'C', 'D']) { const sr = await m.call('/api/search?q=' + encodeURIComponent(N(k)), null, 'GET'); const it = (sr.j?.data?.groups || []).flatMap((g) => g.items || []).find((i) => i.type === 'customers' && i.primary === N(k)); if (it) { const v = await m.call('/api/customers/view/' + it.id, null, 'GET'); o.stored[k] = { id: it.id, term: v.j?.data?.company?.credit_term }; } }
  const r1 = await rows(); o.net1 = r1['Net 30']; o.a1 = r1[A]; o.pic1 = await s.shot('015-counts-after-import'); save();
  // customer B inactive on its AccountingHub page
  let acc = null; for (let i = 0; i < 6 && !acc; i++) { const l = await m.call('/api/accounting/customers?page=1&per_page=50&search=' + encodeURIComponent(N('B')), null, 'GET'); acc = (l.j?.customers || []).find((x) => x.shopview_id === o.stored.B?.id); if (!acc) await p.waitForTimeout(10000); }
  o.acc = acc ? { id: acc.id, is_active: acc.is_active } : null;
  if (acc) { await p.goto(`https://${s.HOST}/accounting/sales/customers/${acc.id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.detail = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 700); o.picD = await s.shot('015-acct-customer-page'); o.btns = (await p.locator('button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean).slice(0, 30); }
  save();
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
save(); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
