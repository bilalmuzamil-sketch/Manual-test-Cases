// p107_findep.mjs — 10 Dec 2026, 296804 evidence: work order Finance tab scrolled to its deposit line (DEP-…) — the step 8 picture. ITEM=296804|296804-r2 K=BT-S16-4|BT-S16-4b.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seedP.json')); const u = await ui(); const { p, snap, norm } = u; const item = process.env.ITEM; const k = process.env.K; u.resume(item);
await u.openJob(`/workorders/${S[k].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
const d = p.locator('main').getByText(/^\s*\$25\.00\s*$/).last(); const n = await d.count(); const row = n ? d.locator('xpath=ancestor::*[self::tr or contains(@class,"row")][1]') : p.locator('main').getByText(/Deposit/i).first();
if (n) await d.scrollIntoViewIfNeeded(); const txt = n ? norm(await row.innerText()) : ''; console.log(JSON.stringify({ n, txt, all: (norm(await p.locator('main').innerText()).match(/.{0,120}\$25\.00.{0,60}/g) || []) }));
await snap('finance-deposit', [{ loc: n ? row : p.locator('.q-tab', { hasText: 'Finance' }).first(), kind: n ? 'bad' : 'good', text: n ? `$25.00 deposit listed: ${txt.slice(0, 80)}` : 'no deposit line' }], `Step 8: work order ${S[k].number} Finance tab after reload, scrolled to its deposits`);
process.exit(0);
