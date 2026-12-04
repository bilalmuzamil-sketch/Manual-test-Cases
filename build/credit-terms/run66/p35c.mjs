// p35c.mjs — 4 Dec 2026: who is the quick-login "Tech" user (name, email, id) so the Staff page row can be found.
import { qaStart } from './qalib.mjs';
const s = await qaStart(new URL('./p35/', import.meta.url).pathname); const u = await s.page.evaluate(() => { const j = JSON.parse(localStorage.getItem('user')); const d = j.data || j; const out = {}; for (const [k, v] of Object.entries(d)) if (!/token|secret|password/i.test(k)) out[k] = typeof v === 'object' ? JSON.stringify(v).slice(0, 80) : v; return out; });
console.log('USER', JSON.stringify(u).slice(0, 1500)); await s.close(); process.exit(0);
