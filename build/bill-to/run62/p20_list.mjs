// p20_list.mjs — 9 Dec 2026, Bill To 296712 route: Work Orders list view — which tab shows tick boxes and a bar for selected work orders with "Create Invoice"?
// Read-only: clicks the tabs, ticks one row of work order S7-24 if a box exists, reads the bar, picture per tab. Output p20/.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed07.json')); const num = S['S7-24'].number; const u = await ui(); const { p } = u; const O = 'p20/'; fs.mkdirSync(O, { recursive: true }); const o = {};
await u.s.go('/workorders'); await p.waitForTimeout(5000); await p.locator('main [aria-label="List"]').first().click().catch(() => {}); await p.waitForTimeout(4000);
for (const tab of ['All', 'Work Orders', 'Completed', 'Estimates']) {
  await p.locator('main .q-tab').filter({ hasText: new RegExp('^\\s*' + tab + '\\s*$') }).first().click().catch(() => {}); await p.waitForTimeout(4000);
  const sb = p.locator('main').getByText(/^\s*Search\s*$/).first(); if (await sb.count()) { await sb.click().catch(() => {}); await p.waitForTimeout(800); }
  const inp = p.locator('main input:visible').first(); if (await inp.count()) { await inp.fill(num).catch(() => {}); await p.waitForTimeout(3500); }
  const rows = p.locator('main tbody tr:visible'); const row = rows.filter({ hasText: num }).first();
  const r = { url: p.url().replace(/https:\/\/[^/]+/, ''), rows: await rows.count(), hit: await row.count(), boxes: await p.locator('main .q-checkbox:visible, main [role=checkbox]:visible').count(), rowText: (await row.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 160) };
  if (r.hit) { const cb = row.locator('.q-checkbox, [role=checkbox]').first(); r.rowBox = await cb.count(); if (r.rowBox) { await cb.click(); await p.waitForTimeout(2000); r.bar = (await p.locator('main').innerText()).replace(/\s+/g, ' ').match(/.{0,80}selected.{0,200}/i)?.[0] || null; r.ci = await p.locator('button:visible', { hasText: /Create Invoice/i }).count(); } }
  await p.screenshot({ path: `${O}${tab.replace(/ /g, '')}.png` }); o[tab] = r; if (r.rowBox) { const bb = await p.locator('button:visible', { hasText: /Create Invoice/i }).first().boundingBox().catch(() => null); if (bb) { await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(1300); r.tip = (await p.locator('.q-tooltip:visible').first().innerText().catch(() => '')).replace(/\s+/g, ' '); await p.screenshot({ path: `${O}${tab.replace(/ /g, '')}-tip.png` }); } break; }
}
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await u.close?.(); process.exit(0);
