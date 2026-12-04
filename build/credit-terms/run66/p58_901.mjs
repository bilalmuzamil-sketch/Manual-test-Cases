// p58_901.mjs — 4 Dec 2026, 333901: customer "CT-S10-13 Customer 1532" stored with "Prepaid" (sent through the Public API, stored as sent): Edit Customer's Credit Terms and its list.
import { qaStart } from './qalib.mjs'; import { NC } from './nclib.mjs'; import fs from 'fs';
const OUT = new URL('./p58/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const n = NC(s); const o = {};
await p.goto(`https://${s.HOST}/customers/5292ef5d-afdf-49e9-a2bb-03287387eae4`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000); const t = (await p.locator('body').innerText()).split('\n').map((x) => x.trim()); o.card = t[t.indexOf('Credit term') + 1]; o.pic0 = await s.shot('card');
const d = await n.openEdit(); for (let i = 0; i < 20 && (await d.locator('.q-spinner').count()); i++) await p.waitForTimeout(500); o.s1 = await n.readF(d); o.pic1 = await s.shot('edit');
const all = await n.allOptions(d); o.tail = all.slice(-4); o.n = all.length; o.pic2 = await s.shot('list-end'); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
