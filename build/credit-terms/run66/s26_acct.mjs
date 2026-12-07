// s26_acct.mjs — 7 Dec 2026: the Accounting module on STAGING (Heavy Duty) now that the feature list loads (L0748): its menu, every link, and the pages the
// 9 Accounting/portal tests need (Payment Terms in Accounting Settings, customers/invoices received, Vendor Bill export, customer status). Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s26/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {};
try { await p.goto(`https://${s.HOST}/accounting`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.url = p.url(); o.text = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 1200); o.pic1 = await s.shot('accounting');
  o.links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map((a) => [a.innerText.replace(/\s+/g, ' ').trim(), a.getAttribute('href')]).filter((x) => x[0] && /account|ledger|payment|term|vendor|bill|customer|invoice|setting/i.test(x.join(' '))));
  for (const u of ['/accounting/settings', '/accounting/payment-terms', '/accounting/customers', '/accounting/invoices', '/reports/export-reports']) { await p.goto(`https://${s.HOST}${u}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); o[u] = { url: p.url().replace(/^https:\/\/[^/]+/, ''), text: (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400) }; await s.shot(u.replace(/\W+/g, '-')); }
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
