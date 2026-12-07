// s10_qb925.mjs — 7 Dec 2026, run 66 on STAGING, location "QB Location" (its QuickBooks = sandbox company "CAN Staging", proved by q09: its customers are there,
// Heavy Duty's are not). ShopView half of 333925: term A (Net 14, new, ZZ name) → customer on term A → work order → Invoice Date Oct 5, 2026 → due date → Create Invoice.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const OUT = new URL('./s10/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s); const iv = SINV(s); const T = String(Date.now() % 10000).padStart(4, '0'); const o = { where: s.where.name, tz: s.where.tz, signedIn: s.signedIn, T };
try {
  await c.open('Active'); o.activeBefore = await c.names(); o.pic0 = await s.shot('terms-before');
  const A = `ZZ CT925 Net14 ${T}`; o.A = A; o.create = await c.create(A, 'net', 14); await c.open('Active'); o.pic1 = await s.shot('termA-created'); o.hasA = (await c.names()).includes(A);
  const w = await iv.readyWO(`ZZ CT925 Customer ${T}`, A, 0); o.wo = w;
  o.inv = await iv.invoice(w.woId, '10/05/2026', s.shot, '925'); o.num = (o.inv.after.match(/Invoice:?\s*(INV-[A-Z0-9-]+)/) || [])[1];
  fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
  for (let i = 0; i < 6; i++) { await p.waitForTimeout(30000); o.ue = await iv.unexported(w.number || 'ZZ CT925'); if (!o.ue.mine.length && i > 1) break; }
} catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
