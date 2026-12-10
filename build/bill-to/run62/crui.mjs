// crui.mjs — 10 Dec 2026, Bill To credit tests: complete + invoice the seedcr.json records ON SCREEN, then read each invoice's totals.
// Work orders: completeLines (API) → Finance → "Mark Reviewed" opens "Pick parts" (Pick All → Complete All Lines) → Create Invoice.
// Part sale: its part is picked on the Parts tab ("Pick", L0738) → Finance → Create Invoice. The payment window that opens after Create Invoice is
// closed unpaid. Works through whatever window shows (max 8 rounds) and records each round. ONLY=<keys>. Writes seedcr.json (inv) + ev/zz-crui/.
import { session, view, completeLines } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const S = JSON.parse(fs.readFileSync('seedcr.json')); const ONLY = (process.env.ONLY || 'S10-3,S10-8b,S11-6-1b').split(','); // save merges ONLY this run's keys into the file as it is now (10 Dec: a run that ended later wrote its whole stale copy and dropped S10-8b/S11-6-1b)
const save = () => { const F = JSON.parse(fs.readFileSync('seedcr.json')); for (const k of ONLY) if (S[k]) F[k] = S[k]; fs.writeFileSync('seedcr.json', JSON.stringify(F, null, 1)); };
const u = await ui(); const { p, snap } = u; u.test('zz-crui', true);
const dlg = () => p.locator('.q-dialog:visible');
for (const k of ONLY) { const o = S[k]; if (o.inv?.balance) { console.log(k, 'already', JSON.stringify(o.inv)); continue; }
  const ps = k === 'S10-3'; if (!ps && !o.complete) { o.complete = await completeLines(a, o.id); save(); }
  await u.openJob(ps ? `/parts/part-sale/${o.id}/part-requests` : `/workorders/${o.id}`); await p.waitForTimeout(1500); o.rounds = [];
  const fin = async () => { await p.locator('.q-tab', { hasText: 'Finance' }).first().click().catch(() => {}); await p.waitForTimeout(3500); };
  // a part sale's API-added part sits "Quoted": tick it, Authorize, then Pick (10 Dec 2026, P12289-469)
  if (ps && await p.locator('main').getByText(/^\s*Quoted\s*$/).count()) { await p.locator('main tbody tr').first().locator('.q-checkbox').first().click().catch(() => {}); await p.waitForTimeout(800);
    await p.locator('main button:visible').filter({ hasText: /^\s*Authorize\s*$/i }).first().click().catch(() => {}); await p.waitForTimeout(3000);
    for (let j = 0; j < 2 && await dlg().count(); j++) { const ok = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Authorize|Confirm|Yes|OK|Save)\s*$/i }).first(); o.rounds.push('authDlg:' + (await ok.innerText().catch(() => ''))); if (await ok.count()) await ok.click().catch(() => {}); else await p.keyboard.press('Escape'); await p.waitForTimeout(2500); }
    o.rounds.push('authorized:' + norm0(await p.locator('main tbody tr').first().innerText().catch(() => ''))); await snap(k + '-authorized', [], k + ' after Authorize'); }
  if (ps) { const pk = p.locator('main').getByText(/^\s*Pick\s*$/i).first(); o.rounds.push('pick:' + await pk.count()); await snap(k + '-parts', [], k + ' Parts tab'); if (await pk.count()) { await pk.click().catch(() => {}); await p.waitForTimeout(3000); } }
  await fin();
  for (let i = 0; i < 8; i++) { const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first();
    if (await dlg().count()) { const btn = dlg().last().locator('button:enabled').filter({ hasText: /^\s*(Pick All|Complete All Lines|Mark Reviewed|Pick|Confirm|Yes|OK|Save)\s*$/i }).first(); const txt = (await btn.innerText().catch(() => '')).trim();
      o.rounds.push('dlg:' + (txt || norm0(await dlg().last().innerText().catch(() => '')))); if (txt) await btn.click().catch(() => {}); else { await snap(`${k}-dlg${i}`, [], k + ' window'); await p.keyboard.press('Escape'); } await p.waitForTimeout(3500); continue; }
    if ((await ci.count()) && (await ci.isEnabled())) { o.rounds.push('createInvoice'); await ci.click(); await p.waitForTimeout(6000); await snap(k + '-invoiced', [], k + ' after Create Invoice'); for (let j = 0; j < 3 && await dlg().count(); j++) { await p.keyboard.press('Escape'); await p.waitForTimeout(800); } break; }
    const mr = p.locator('button:visible:enabled', { hasText: /Mark Reviewed/i }).first(); if (await mr.count()) { o.rounds.push('markReviewed'); await mr.click(); await p.waitForTimeout(3500); continue; }
    o.rounds.push('stuck'); await snap(k + '-stuck', [], k + ' stuck'); break; }
  const v = await view(a, o.id); o.inv = { status: v.status, total: v.total_cost, parts: v.total_parts_cost, labour: v.total_labour_cost, tax: v.total_tax_cost, supplies: v.shop_supplies_cost, balance: v.invoice_balance, bill_to: v.bill_to_company_name }; save(); console.log(k, JSON.stringify(o.rounds), JSON.stringify(o.inv)); }
function norm0(t) { return (t || '').replace(/\s+/g, ' ').trim().slice(0, 80); }
await u.close?.(); process.exit(0);
