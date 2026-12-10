// rprep.mjs — 10 Dec 2026, Bill To 296842: Sales By Representative has no Customer filter; open the row of the representative set on both BT-TOT-6
// customers (Yesenia Rodriguez) and read the sales listed under it. Picture ev/296842/Screenshot-R-rep.png (earlier pictures kept). Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const S10 = JSON.parse(fs.readFileSync('seed10.json')); const u = await ui(); const { p, norm } = u; const o = {}; const REP = process.argv[2] || 'Yesenia Rodriguez';
await u.custPage(S10['BT-S10-1 Payer'].id); await u.s.go('/reports/sales-by-representative'); await p.waitForTimeout(9000);
const row = p.locator('tbody tr').filter({ hasText: REP }).first(); o.rep = (await row.count()) ? norm(await row.innerText()) : 'ABSENT'; if (await row.count()) { await row.scrollIntoViewIfNeeded(); const b = await row.boundingBox(); await p.mouse.click(b.x + 20, b.y + b.height / 2); await p.waitForTimeout(4000); }
o.rows = await p.locator('tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter((t) => /BT-TOT-6|Yesenia/.test(t)));
const t = p.locator('tbody tr').filter({ hasText: 'BT-TOT-6' }).first(); if (await t.count()) await t.scrollIntoViewIfNeeded(); await p.waitForTimeout(800);
o.boxes = {}; for (const r of await p.locator('tbody tr').filter({ hasText: /BT-TOT-6/ }).all()) { const b = await r.boundingBox(); o.boxes[norm(await r.innerText()).slice(0, 60)] = b && [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round); }
await p.screenshot({ path: 'ev/296842/Screenshot-R-rep.png' }); console.log(JSON.stringify(o).slice(0, 2500)); process.exit(0);
