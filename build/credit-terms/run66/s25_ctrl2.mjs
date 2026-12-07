// s25_ctrl2.mjs — 7 Dec 2026, positive control for 334106: Edit Customer's own save call (POST /api/customers/change, the call the window sends) on CT-S8-05 Customer 2174 → TERM.
import { stgStart } from './stglib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./s25/', import.meta.url).pathname; const s = await stgStart(OUT); const m = MV(s); const B = JSON.parse(fs.readFileSync(new URL('./s15/out.json', import.meta.url), 'utf8')); const o = {};
try { const id = B['929'].inv.wo.customerId; const r = await m.change(id, B['929'].cust, process.env.TERM || 'Net 30', 0); o.st = r.status; o.err = r.status >= 300 ? JSON.stringify(r.j).slice(0, 200) : undefined; o.card = (await m.card(id)).term; o.at = new Date().toISOString(); } catch (e) { o.ERR = String(e).slice(0, 200); }
console.log(JSON.stringify(o)); await s.close(); process.exit(0);
