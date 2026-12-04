// p37_staff.mjs — 4 Dec 2026: find the quick-login Tech user (id 559a5ae3-…) on the Staff page and read its edit window (no save).
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
const OUT = new URL('./p37/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {}; const ID = '559a5ae3-7d5e-4b3e-94f3-65fccf5e33b5';
for (const path of [`/api/users/${ID}`, `/api/staff/${ID}`, `/api/organizations/users/${ID}`]) { const r = await m.call(path, null, 'GET'); o[path] = [r.status, JSON.stringify(r.j).slice(0, 400)]; }
p.on('response', async (r) => { if (/\/api\/.*(staff|users)/.test(r.url()) && r.request().method() === 'GET' && !o.list) { try { const t = await r.text(); if (t.includes(ID)) { o.list = r.url().replace(/^https:\/\/[^/]+/, ''); const i = t.indexOf(ID); o.near = t.slice(Math.max(0, i - 300), i + 500); } } catch {} } });
await p.goto(`https://${s.HOST}/administration/staff`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await s.close(); process.exit(0);
