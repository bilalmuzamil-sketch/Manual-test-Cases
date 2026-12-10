// rp.mjs — 10 Dec 2026, Bill To run 62: picture of report rows. The A/R Aging / Sales reports list every customer in a scrolling table, so a plain
// screenshot shows only the first rows (s20a/s10a pictures missed the BT-TOT rows). Usage: node rp.mjs <item> <tag> <report path> "<name1>|<name2>|…"
// Scrolls the first name's row into view, screenshots ev/<item>/Screenshot-R-<tag>.png (earlier pictures kept), prints every name's row text (or ABSENT)
// with its box in picture pixels (x2). Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const [item, tag, path, names] = process.argv.slice(2); const N = names.split('|'); const u = await ui(); const { p, norm } = u; const o = { item, tag, path, rows: {} };
await u.s.go(path); await p.waitForTimeout(9000); o.filters = norm(await p.locator('main').innerText()).slice(0, 220);
const rowOf = (n) => p.locator('tbody tr').filter({ has: p.getByText(n, { exact: true }) }).first();
for (const n of N) { const r = rowOf(n); o.rows[n] = (await r.count()) ? norm(await r.innerText()) : 'ABSENT'; }
const first = N.map(rowOf).find(async (r) => (await r.count()) > 0); await rowOf(N.find((n) => o.rows[n] !== 'ABSENT') || N[0]).scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(1200);
for (const n of N) { const r = rowOf(n); if (await r.count()) { const b = await r.boundingBox(); o.rows[n + ' @'] = b && [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round); } }
fs.mkdirSync(`ev/${item}`, { recursive: true }); await p.screenshot({ path: `ev/${item}/Screenshot-R-${tag}.png` }); console.log(JSON.stringify(o)); process.exit(0);
