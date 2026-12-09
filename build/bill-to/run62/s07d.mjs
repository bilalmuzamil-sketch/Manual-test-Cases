// s07d.mjs — 9 Dec 2026, Bill To run 62: rerun of 296712 (s07a used the wrong address /work-orders → "page is totaled"). Route as the tester does it:
// Work Orders in the top menu → the List icon at the top right → search the number → tick the row → hover "Create Invoice" in the selection bar.
import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed07.json')); const u = await ui(); const { p, snap } = u; const f = {}; const F = (k, v) => { f[k] = v; fs.writeFileSync('ev/296712/facts.json', JSON.stringify(f, null, 1)); };
const num = S['S7-24'].number; u.test(296712);
try {
  await u.s.go('/workorders'); await p.waitForTimeout(5000);
  await p.locator('header a, header .q-tab, nav a, a, .q-tab').filter({ hasText: /^\s*Work Orders\s*$/ }).first().click().catch(() => {}); await p.waitForTimeout(4000);
  F('icons', (await p.locator('main i:visible, main button:visible').allInnerTexts()).map((x) => x.trim()).filter(Boolean).slice(0, 60));
  F('aria', await p.locator('main [aria-label]:visible').evaluateAll((els) => els.map((e) => e.getAttribute('aria-label')).slice(0, 40)));
  const li = p.locator('main button:visible, main i:visible, main [aria-label]:visible').filter({ hasText: /^(list|view_list|format_list_bulleted|table_rows|table_view|reorder|menu)$/ });
  const la = p.locator('main [aria-label*="ist" i]:visible, main [title*="ist" i]:visible');
  F('listBtns', [await li.count(), await la.count()]);
  const L = (await li.count()) ? li.first() : la.first(); await L.click().catch((e) => F('listErr', String(e).slice(0, 200))); await p.waitForTimeout(5000);
  F(1, p.url().replace(/https:\/\/[^/]+/, '')); await snap('list', [{ loc: L, text: 'List view' }], 'Work Orders - List view');
  const srch = p.locator('main input:visible').filter({ hasNot: p.locator('[type=checkbox]') }); F('inputs', await srch.evaluateAll((e) => e.map((x) => x.placeholder || x.getAttribute('aria-label') || x.type)));
  const s1 = p.locator('main input[placeholder*="earch" i]:visible, main input[type=search]:visible').first(); if (await s1.count()) { await s1.fill(num); await p.waitForTimeout(4000); }
  const row = p.locator('main tr:visible, main .q-item:visible, main [role=row]:visible').filter({ hasText: num }).first(); F('rowCount', await row.count()); F('rowText', norm(await row.innerText().catch(() => '')).slice(0, 200));
  await snap('row', [{ loc: row, text: `Work order ${num} (BT-S7-24) listed` }], 'Work order BT-S7-24 listed');
  const cb = row.locator('.q-checkbox, [role=checkbox], input[type=checkbox]').first(); F('cb', await cb.count()); await cb.click(); await p.waitForTimeout(2000);
  const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first(); F(2, { bar: norm(await p.locator('main').innerText()).match(/\d+\s+selected.{0,160}/i)?.[0], ci: await ci.count() });
  const st = await ci.evaluate((e) => ({ disabled: e.disabled || e.getAttribute('aria-disabled') === 'true', cls: e.className })).catch(() => null);
  await snap('ticked', [{ loc: row, text: 'Ticked' }, { loc: ci, text: 'Create Invoice in the selection bar' }], 'Work order ticked');
  await ci.hover({ force: true }).catch(() => {}); const bb = await ci.boundingBox(); if (bb) await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(1500);
  const tip = p.locator('.q-tooltip:visible').first(); F(3, { ...st, tip: norm(await tip.innerText().catch(() => '')) });
  await snap('tip', [{ loc: ci, text: 'Create Invoice disabled' }, { loc: tip, text: 'Tooltip' }], 'Hovering Create Invoice');
} catch (e) { F('ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); }
console.log(JSON.stringify(f).slice(0, 1500)); await u.close?.(); process.exit(0);
