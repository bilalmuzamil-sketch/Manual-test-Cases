// s41_acctdbg.mjs — why does AccountingHub > Invoices show "Something went wrong loading this section" on Staging? console errors + failed/err responses. Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s41/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { con: [], net: [] };
p.on('console', (m) => { if (['error', 'warning'].includes(m.type())) o.con.push(m.text().slice(0, 300)); });
p.on('pageerror', (e) => o.con.push('PAGEERR ' + String(e).slice(0, 400)));
p.on('response', async (r) => { const u = r.url(); if (/accounting|chunk|\.js/.test(u) && (r.status() >= 400 || /accounting/.test(u))) o.net.push([r.status(), r.request().method(), u.slice(0, 160)]); });
p.on('requestfailed', (r) => o.net.push(['FAIL', r.failure()?.errorText, r.url().slice(0, 160)]));
try { await p.goto(`https://${s.HOST}/accounting/sales/invoices`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(12000); o.body = (await p.locator('body').innerText()).slice(0, 300); } catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 6000)); await s.close(); process.exit(0);
