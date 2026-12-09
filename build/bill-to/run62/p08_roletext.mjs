// p08_roletext.mjs — 9 Dec 2026: read the role editor's card texts on qb1 (Admin role, view) to find the row wording for "Invoicing & payments" and the
// "See Financial Data" switch label, so btrole can turn them off. Output p08/out.json.
import { roleSession } from './btrole.mjs'; import fs from 'fs';
const R = await roleSession(); const p = R.p; fs.mkdirSync('p08', { recursive: true });
await R.r.editRole('ZZ BT NoAPAR'); await p.waitForTimeout(4000);
const t = await p.evaluate(() => document.body.innerText); const i = t.indexOf('Invoicing'); const j = t.indexOf('Financial');
const sw = await p.locator('[role=switch]').evaluateAll((es) => es.map((e) => (e.getAttribute('aria-label') || e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60)));
const k = t.indexOf("See Financial"); const o = { sfd: t.slice(Math.max(0,k-300), k+300), inv: t.slice(Math.max(0, i - 100), i + 400), fin: t.slice(Math.max(0, j - 200), j + 300), cust: t.slice(t.indexOf('Customers') - 50, t.indexOf('Customers') + 300), sw };
fs.writeFileSync('p08/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 3000)); await R.close(); process.exit(0);
