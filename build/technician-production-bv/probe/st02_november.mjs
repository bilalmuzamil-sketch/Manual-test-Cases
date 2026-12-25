// STAGING, read only. Are the November 2026 figures the same today as when the "before" pictures were taken (14 Dec 2026)?
// Repeats the exact reads the five reports made that day, as the same user at the same location, and compares row by row.
import { start } from '../../bill-to-bv/staging-before/lib.mjs'; import fs from 'fs';
const W = '/tmp/claude-0/s/251706331645/scratchpad/techprod/before';
const r = await start('st02', '/workorders'), get = async u => (await r.api(u));
console.log('BUILD', await r.page.evaluate(() => document.querySelector('meta[name=app-version]')?.content), '|', await r.location());
const NAME = { '02': 'Technician Efficiency', '03': 'Sales By Customer', '04': 'Technician Utilization', '05': 'Sales By Representative', '06': 'Timesheet Activities' };
const flat = (o, p = '', out = {}) => { if (o && typeof o === 'object') for (const k of Object.keys(o)) flat(o[k], p + '/' + (Array.isArray(o) ? (o[k]?.id || k) : k), out); else out[p] = o; return out; };
for (const i of Object.keys(NAME)) { const then = JSON.parse(fs.readFileSync(`${W}/${i}.json`)).filter(x => /last_month|2026-11-01/.test(x.url));
  for (const t of then) { const n = await get(t.url), a = flat(JSON.parse(t.body)), b = flat(n.json || {}); const ks = [...new Set([...Object.keys(a), ...Object.keys(b)])].filter(k => a[k] !== b[k]);
    fs.writeFileSync(`${W}/now-${i}-${then.indexOf(t)}.json`, n.text); console.log(i, NAME[i], n.status, 'values then', Object.keys(a).length, 'now', Object.keys(b).length, 'different', ks.length, t.url.slice(0, 75)); ks.slice(0, 10).forEach(k => console.log('    ', k.slice(-90), '| then', a[k], '| now', b[k])); } }
process.exit(0);
