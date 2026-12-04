// s1_seed.mjs — 4 Dec 2026, run 66 S1: create the shop's own terms the S1 tests ask for (names "ZZ…"), through the New Credit Term form.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./s1seed/', import.meta.url).pathname; const s = await qaStart(OUT); const c = CT(s); const o = {};
const terms = [['ZZ A Net 10', 'net', 10], ['ZZ B Net 30', 'net', 30], ['ZZ C Day 1', 'day', 1], ['ZZ D Day 22', 'day', 22], ['ZZ E Day 1', 'day', 1], ['ZZ Net 14', 'net', 14], ['ZZ Day 10', 'day', 10], ['ZZ Day 5', 'day', 5],
  ['ZZ Net 1', 'net', 1], ['ZZ Net 365', 'net', 365], ['ZZ Day 2', 'day', 2], ['ZZ Day 3', 'day', 3], ['ZZ Day 11', 'day', 11], ['ZZ Day 12', 'day', 12], ['ZZ Day 13', 'day', 13], ['ZZ Day 21', 'day', 21], ['ZZ Day 23', 'day', 23], ['ZZ Day 31', 'day', 31],
  ['ZZ Long Name Wraps To Two Lines', 'net', 33]];
for (const [n, k, d] of terms) { try { o[n] = await c.create(n, k, d); } catch (e) { o[n] = 'ERR ' + String(e).slice(0, 150); } console.log(n, '=>', JSON.stringify(o[n]).slice(0, 160)); }
await c.open('Active'); o.after = await c.names(); o.pic = await s.shot('after-seed');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
