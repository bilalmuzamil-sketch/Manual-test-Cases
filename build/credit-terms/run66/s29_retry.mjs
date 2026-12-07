// s29_retry.mjs — 7 Dec 2026: AccountingHub Invoices / Customers sections — press Retry, wait longer; then read the section's DOM and every request the page made. Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s29/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { reqs: [] };
p.on('response', (r) => { if (r.status() >= 400) o.reqs.push('BAD ' + r.status() + ' ' + r.url().slice(0, 140)); }); p.on('requestfailed', (r) => o.reqs.push('FAILED ' + r.url().slice(0, 140) + ' ' + (r.failure()?.errorText || ''))); p.on('request', (r) => { const u = r.url(); if (!/google|intercom|gtag|sentry|maps|collect/.test(u) && r.resourceType() !== 'image' && r.resourceType() !== 'stylesheet' && r.resourceType() !== 'font') o.reqs.push(r.method() + ' ' + u.replace(/^https:\/\//, '').slice(0, 130)); });
await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {}); await p.waitForTimeout(8000);
for (let i = 0; i < 2; i++) { const r = p.getByRole('button', { name: /Retry/ }); if (await r.count()) { await r.click(); await p.waitForTimeout(12000); } }
o.text = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 600); o.pic = await s.shot('acct-invoices-after-retry');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ text: o.text, reqs: o.reqs.filter((x) => /^(BAD|FAILED)/.test(x)).slice(0, 25) }).slice(0, 4000)); await s.close(); process.exit(0);
