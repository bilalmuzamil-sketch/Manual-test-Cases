// s21_qb928.mjs — 7 Dec 2026, run 66 333928 on STAGING Heavy Duty (QuickBooks = STAGING Canada): term A (Net 14, new) → vendor A on term A (Vendors import; the
// Public API is not switched on for Staging) → New PO for vendor A → Receive with Vendor Invoice # and Invoice Date Oct 5, 2026 (the way the shop sends a vendor
// invoice to QuickBooks: the receive creates the bill) → the vendor invoice's stored due date (Oct 19) → QB Unexported clear.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { PO } from './polib.mjs'; import { SINV } from './stginv.mjs'; import { IMP, csvOf } from './implib.mjs'; import fs from 'fs';
const OUT = new URL('./s21/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s), po = PO(s, OUT), iv = SINV(s), im = IMP(s, OUT); const T = String(Date.now() % 10000).padStart(4, '0'); const o = { T };
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
try { const A = `ZZ CT928 Net14 ${T}`, V = `ZZ CT928 Vendor ${T}`, INV = `ZZ928-${T}`; o.A = A; o.V = V; o.INV = INV;
  o.mk = await c.create(A, 'net', 14);
  const VCOLS = fs.readFileSync(new URL('./p70/vendors-template.csv', import.meta.url).pathname, 'utf8').split('\n')[0].trim().split(',');
  const r = await im.run('vendors', csvOf(VCOLS, [{ name: V, address_1: '1 Test Road', city: 'Edmonton', state_or_province: 'Alberta', postal_code: 'T5J 0N3', telephone: '7805550101', credit_terms: A }]), '928-vendor'); o.vimp = r.toasts; save();
  o.po = await po.newPO(V, 'ZZPN928' + T); save(); o.rcv = await po.receive(V, INV, '10/05/2026', '928'); save(); o.fin = await po.finish(INV, '10/05/2026', '928'); save();
  o.vi = await po.openVI(INV, '928'); o.head = await po.viHead(); save();
  for (let i = 0; i < 6; i++) { await p.waitForTimeout(20000); o.ue = await iv.unexported(INV); if (!o.ue.mine.length && i >= 1) break; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error').catch(() => ''); }
save(); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
