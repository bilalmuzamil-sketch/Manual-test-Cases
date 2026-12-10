// 10 Dec 2026 — QA lead: try AccountingHub on qb1 (https://qb1.qa.shopview.com/accounting — the address HE gave). qb1 shares the Bill To
// database with sv12289. Read-only: do our own invoices/customers show there? Same left-menu clicks as q42.
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q44', '/accounting'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
await page.goto(A + '/accounting'); await page.waitForTimeout(7000);
console.log('SITE', A, 'VERSION', await page.locator('meta[name="app-version"]').getAttribute('content').catch(() => null), 'URL', page.url().replace(A, ''));
console.log('DASHBOARD', T(await page.locator('main').innerText().catch(() => '')).slice(0, 400));
const nav = async label => { const links = await page.evaluate(() => [...document.querySelectorAll('a[href]')].filter(a => a.offsetParent).map(a => [(a.innerText || '').replace(/\s+/g, ' ').trim(), a.getAttribute('href')])); const hit = links.find(([t]) => t.replace(/^\S+ /, '') === label); if (!hit) return 'NO LINK'; await page.locator(`a[href="${hit[1]}"]:visible`).first().click(); await page.waitForTimeout(6000); return T(await page.locator('main').innerText()); };
for (const l of ['Invoices', 'Customers', 'Customer deposits', 'Accounting events']) { const t = await nav(l); fs.writeFileSync(`q44/${l.replace(/ /g, '-')}.txt`, t);
  const ours = (t.match(/[^|]{0,80}(S12289-20(282|283|304)|Test-SV-12289 PV \w+)[^|]{0,120}/g) || []).slice(0, 6);
  console.log(`${l} |`, ours.length ? 'OURS: ' + JSON.stringify(ours) : 'ours absent', '|', t.replace(/^.*?(Sorted by|Direction)/, '$1').slice(0, 300)); }
await K.r.browser.close(); process.exit(0);
