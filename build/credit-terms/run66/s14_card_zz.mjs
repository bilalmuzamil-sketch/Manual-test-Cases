// s14_card_zz.mjs — 7 Dec 2026 Rule 143: Staging side of the NET 30 card comparison at location "ZZAUTOTEST Location Empty" (Asia/Karachi), browser Asia/Karachi.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./s14/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const m = MV(s); const o = { where: s.where, at: new Date().toISOString() };
try { o.browserTz = await p.evaluate(() => Intl.DateTimeFormat().resolvedOptions().timeZone); o.appTz = await p.evaluate(() => localStorage.getItem('timezone'));
  const cd = await m.card('626cadec-cfe9-4c44-b13e-f00ace9bc170'); o.cardTerm = cd.term; o.pic = await s.shot('stg-card-at-ZZ-location');
  const v = await m.call('/api/customers/view/626cadec-cfe9-4c44-b13e-f00ace9bc170', null, 'GET'); o.stored = v.j?.data?.company?.credit_term; } catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 1500)); await s.close(); process.exit(0);
