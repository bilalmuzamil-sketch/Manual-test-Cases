// p87_hover.mjs — 10 Dec 2026, Bill To section 16: the QB Unexported report cuts a long reason with "…" (UnexportedItemsTable.vue: error column max-width
// 25rem, ellipsis, full text in a hover tooltip). For each test given, hover the reason cell of its invoice row and keep the picture in ev/<item>-hover/
// (merged into the test's numbering by merge_hover.py). Usage: ROWS=296808:S12289-20260,296817:S12289-20300:Payment node p87_hover.mjs
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, snap, norm } = u; const out = {};
for (const pair of process.env.ROWS.split(',')) { const [item, num, kind = 'Invoice'] = pair.split(':'); u.test(item + '-hover'); await u.s.go('/reports/unexported-items'); await p.waitForTimeout(7000);
  const tr = p.locator('main tr').filter({ hasText: (kind === 'Invoice' ? new RegExp(`Invoice Create\\s*${num}`) : new RegExp(`Payment Create\\s*\\S*.*${num}`)) }).first(); const cell = tr.locator('td').nth(4); await cell.hover(); await p.waitForTimeout(1500);
  const tip = p.locator('.q-tooltip:visible').last(); out[item] = { tip: norm(await tip.innerText().catch(() => '')), cell: norm(await cell.innerText()) };
  await snap('hover', [{ loc: tip, text: 'full reason on hover' }, { loc: cell, text: 'the reason cell' }], `QB Unexported report: hovering the reason of ${kind === 'Invoice' ? num : 'the payment for ' + num} shows it in full`); }
console.log(JSON.stringify(out, null, 1)); await u.close?.(); process.exit(0);
