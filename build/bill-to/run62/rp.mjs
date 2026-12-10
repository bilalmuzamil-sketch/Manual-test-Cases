// rp.mjs — 10 Dec 2026, Bill To run 62: picture of report rows. The A/R Aging / Sales reports list every customer in a scrolling table, so a plain
// screenshot shows only the first rows (s20a/s10a pictures missed the BT-TOT rows). Usage: node rp.mjs <item> <tag> <report path> "<name1>|<name2>|…"
// Scrolls the first name's row into view, screenshots ev/<item>/Screenshot-R-<tag>.png (earlier pictures kept), prints every name's row text (or ABSENT)
// with its box in picture pixels (x2). Read-only.
import { ui } from './btui.mjs'; import fs from 'fs';
const [item, tag, path, names] = process.argv.slice(2); const N = names.split('|'); const u = await ui(); const { p, norm } = u; const o = { item, tag, path, rows: {} };
const S10 = JSON.parse(fs.readFileSync('seed10.json')); await u.custPage(S10['BT-S10-1 Payer'].id); // custPage runs ensureLoc: the shared admin login can be left on South Dallas by another step, and Sales reports follow the location
  await u.s.go(path); await p.waitForTimeout(9000); o.filters = norm(await p.locator('main').innerText()).slice(0, 220);
// the table renders only the rows on screen: narrow it with the report's own "Customer:" filter (a chip; its text node is split, so click the chip)
const chip = p.locator('main').getByText('Customer:', { exact: false }).first(); await chip.click({ timeout: 6000 }).catch(async () => { await p.mouse.click(600, 133); }); await p.waitForTimeout(2000);
const fin = p.locator('.q-menu:visible input, .q-dialog:visible input').first(); o.filterInput = await fin.count();
if (o.filterInput) { const stem = N[0].split(' ').slice(0, 1).join(' ') === 'BT-S10-1' ? N[0] : N[0].replace(/ (Branch|Payer|New Payer|Solo)$/, ''); await fin.fill(stem); await p.waitForTimeout(3000); await p.screenshot({ path: '/tmp/claude-0/rp-debug.png' }); o.menuText = norm((await p.locator('.q-menu:visible, .q-dialog:visible').allInnerTexts()).join(' | ')).slice(0, 400); o.filterOpts = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map(norm).slice(0, 10);
  for (const n of N) { const it = p.locator('.q-menu:visible').getByText(n, { exact: true }).first(); if (await it.count()) { await it.click(); await p.waitForTimeout(1000); o['picked ' + n] = true; } } // options are tick rows, not q-items
  await p.keyboard.press('Escape'); await p.waitForTimeout(5000); }
const rowOf = (n) => p.locator('tbody tr').filter({ has: p.getByText(n, { exact: true }) }).first();
for (const n of N) { const r = rowOf(n); o.rows[n] = (await r.count()) ? norm(await r.innerText()) : 'ABSENT'; }
const first = N.map(rowOf).find(async (r) => (await r.count()) > 0); await rowOf(N.find((n) => o.rows[n] !== 'ABSENT') || N[0]).scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(1200);
for (const n of N) { const r = rowOf(n); if (await r.count()) { const b = await r.boundingBox(); o.rows[n + ' @'] = b && [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round); } }
fs.mkdirSync(`ev/${item}`, { recursive: true }); await p.screenshot({ path: `ev/${item}/Screenshot-R-${tag}.png` }); console.log(JSON.stringify(o)); process.exit(0);
