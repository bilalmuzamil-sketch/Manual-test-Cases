// p68_import_x.mjs — 4 Dec 2026, run 66: read-only look at Settings → Imports → Contacts (and Vendors): what the page offers, the template it gives. Nothing is imported.
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p68/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/administration/settings`, { waitUntil: 'domcontentloaded' }); await p.evaluate(() => { localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')); localStorage.setItem('timezone', JSON.stringify('America/Edmonton')); }); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
o.side = (await p.locator('aside, nav, .q-drawer').first().innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 900);
const links = await p.evaluate(() => [...document.querySelectorAll('a')].map((a) => [a.innerText.trim(), a.getAttribute('href')]).filter((x) => /import/i.test(x.join(' '))));
o.links = links;
for (const [t, h] of links.slice(0, 4)) { await p.goto(`https://${s.HOST}${h}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); o['page_' + t] = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 1200); await s.shot('import-' + t.replace(/\W+/g, '')); o['btn_' + t] = await p.locator('main button, main a').evaluateAll((es) => es.map((e) => (e.innerText || e.getAttribute('aria-label') || '').trim()).filter(Boolean)); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); await s.close(); process.exit(0);
