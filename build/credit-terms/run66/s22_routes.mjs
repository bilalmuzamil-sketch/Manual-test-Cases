// s22_routes.mjs — 7 Dec 2026: Staging Settings left menu — every link (to find the Open API page, the Accounting pages and the portal entry). Read-only.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s22/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {}; const reqs = [];
p.on('response', (r) => { const u = r.url(); if (/api\.staging/.test(u) && /key|open|token/i.test(u)) reqs.push([r.request().method(), u.slice(0, 120), r.status()]); });
await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
o.links = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map((a) => [a.innerText.replace(/\s+/g, ' ').trim(), a.getAttribute('href')]).filter((x) => x[0] && x[1].startsWith('/')));
await p.locator('aside, nav, .q-drawer').first().evaluate((e) => e.scrollTo(0, 99999)).catch(() => {}); await p.waitForTimeout(1500); o.pic = await s.shot('settings-menu-bottom');
const js = await p.evaluate(() => [...document.scripts].map((x) => x.src).filter(Boolean)); o.scripts = js.slice(0, 5);
for (const u of ['/administration/open-api', '/administration/quickbooks', '/accounting', '/explore-accounting']) { await p.goto(`https://${s.HOST}${u}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); o[u] = (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 120); }
o.reqs = reqs; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
