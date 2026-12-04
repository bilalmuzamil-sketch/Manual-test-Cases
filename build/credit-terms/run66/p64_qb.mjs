// p64_qb.mjs — 4 Dec 2026: is this QA site connected to QuickBooks? (Settings → QuickBooks page text and buttons; no change made)
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p64/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const o = {};
await p.goto(`https://${s.HOST}/administration/locations`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); await p.getByText('QuickBooks', { exact: true }).first().click(); await p.waitForTimeout(5000);
o.url = p.url(); o.text = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 1200); o.btns = (await p.locator('main button:visible').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()).filter(Boolean); o.pic = await s.shot('quickbooks');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1)); await s.close(); process.exit(0);
