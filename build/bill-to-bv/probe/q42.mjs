// 10 Dec 2026 — sv12289: did our new invoice (q41, INV-S12289-20304, PV Fleet billed to PV Payer) reach AccountingHub? Walked: "ShopHub"
// switch -> "AccountingHub" -> left-menu links (clicked). Two looks, a minute apart. Read-only.
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q42', '/dashboard'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
const sw = page.locator('header *:visible').filter({ hasText: /^\s*ShopHub\s*expand_more\s*$/ }).last(); const bb = await sw.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await page.waitForTimeout(2500);
const it = page.locator('.module-selector-menu').getByText('AccountingHub', { exact: true }).first(); const b2 = await it.boundingBox(); await page.mouse.click(b2.x + b2.width / 2, b2.y + b2.height / 2); await page.waitForTimeout(7000);
const nav = async label => { const links = await page.evaluate(() => [...document.querySelectorAll('a[href]')].filter(a => a.offsetParent).map(a => [(a.innerText || '').replace(/\s+/g, ' ').trim(), a.getAttribute('href')])); const hit = links.find(([t]) => t.replace(/^\S+ /, '') === label); if (!hit) { console.log('NO LINK', label, JSON.stringify(links.slice(0, 8))); return ''; } await page.locator(`a[href="${hit[1]}"]:visible`).first().click(); await page.waitForTimeout(5000); return T(await page.locator('main').innerText()); };
for (let look = 1; look <= 2; look++) {
  for (const l of ['Invoices', 'Customers', 'Accounting events', 'Customer deposits']) { const t = await nav(l); fs.writeFileSync(`q42/look${look}-${l.replace(/ /g, '-')}.txt`, t);
    console.log(`LOOK ${look} ${l} |`, /20304|PV Fleet|PV Payer/.test(t) ? 'OURS PRESENT' : 'ours absent', '|', t.replace(/^.*?(Sorted by|Direction)/, '$1').slice(0, 330)); }
  if (look === 1) await page.waitForTimeout(60000); }
await K.r.browser.close(); process.exit(0);
