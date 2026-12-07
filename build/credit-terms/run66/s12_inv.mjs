// s12_inv.mjs — 7 Dec 2026: invoice an existing QB Location work order (WO id in env WO, date in DATE) through the Finance tab, then watch QB Unexported.
import { stgStart } from './stglib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const TAG = process.env.TAG || 'x'; const OUT = new URL(`./s12-${TAG}/`, import.meta.url).pathname; const s = await stgStart(OUT); const iv = SINV(s); const o = { where: s.where.name, wo: process.env.WO };
try { o.inv = await iv.invoice(process.env.WO, process.env.DATE || '', s.shot, TAG); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
  for (let i = 0; i < 8; i++) { await s.page.waitForTimeout(20000); o.ue = await iv.unexported(process.env.NEEDLE || '43396'); if (!o.ue.mine.length && i >= 2) break; } } catch (e) { o.ERR = String(e).slice(0, 400); o.errPic = await s.shot('error').catch(() => ''); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); await s.close(); process.exit(0);
