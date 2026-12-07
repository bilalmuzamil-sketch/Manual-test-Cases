// s11_line.mjs — 7 Dec 2026: can a QB Location work order take a line? (QB Location has no canned lines; the fixed-price line route answered 500.)
import { stgStart } from './stglib.mjs'; import { SINV } from './stginv.mjs'; import fs from 'fs';
const OUT = new URL('./s11/', import.meta.url).pathname; const s = await stgStart(OUT); const iv = SINV(s); const o = { where: s.where.name };
try { o.w = await iv.readyWO('ZZ CT line probe ' + (Date.now() % 10000), 'Net 30', 0); } catch (e) { o.ERR = String(e).slice(0, 400); }
console.log(JSON.stringify(o)); await s.close(); process.exit(0);
