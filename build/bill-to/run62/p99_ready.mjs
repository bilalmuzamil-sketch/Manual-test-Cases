// p99_ready.mjs — 10 Dec 2026: one picture per Blocked portal deposit test (296799, 296804): its work order ready on qb1, Bill To shown. Read only.
import { ui } from './btui.mjs'; import fs from 'fs';
const u = await ui(); const { p, snap } = u; const S = JSON.parse(fs.readFileSync('seedP.json'));
for (const [item, k] of [['296799', 'BT-S16-5'], ['296804', 'BT-S16-4']]) { u.test(item); await u.openJob(`/workorders/${S[k].id}`); await p.waitForTimeout(2000);
  const BT = p.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); const st = p.locator('main').getByText(/^\s*Approved\s*$/).first();
  await snap('ready', [{ loc: st, text: 'Approved' }, { loc: BT, text: `Bill To: ${k} Payer` }], `Work order ${k} (${S[k].number}) ready: Approved, Bill To "${k} Payer", no deposit`); }
process.exit(0);
