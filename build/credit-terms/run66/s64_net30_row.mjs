// s64_net30_row.mjs — 8 Dec 2026, run 66 STAGING: build marker (meta app-version) + Credit Terms Active tab with the Net 30 row in view, with boxes for annotation
// (333970 step 1 evidence for the SV-13889 re-test; s63 read the row text but its picture had the row below the fold). Viewport deviceScaleFactor 1 → --scale 1.
import { stgStart } from './stglib.mjs'; import { CT } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./s64/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const c = CT(s); const o = { utc: new Date().toISOString(), where: s.where.name };
o.build = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content || null);
await c.open('Active'); const idx = await p.evaluate(() => [...document.querySelectorAll('main tbody tr')].findIndex((tr) => /^Net 30\b/.test(tr.innerText.replace(/\s+/g, ' ').trim()))); o.idx = idx; const row = p.locator('main tbody tr').nth(idx); await row.scrollIntoViewIfNeeded(); await p.waitForTimeout(800);
o.row = (await row.innerText()).replace(/\s+/g, ' ').trim(); o.box = await row.boundingBox(); o.pic = await s.shot('net30-row-in-view');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
