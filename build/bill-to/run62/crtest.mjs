// crtest.mjs — 10 Dec 2026, Bill To run 62 credit tests on the seedcr.json records (part lines, invoiced on screen by crui.mjs):
// 296752 part sale P12289-469 ($80 part, Bill To BT-S10-3 Payer): returned-part credit goes to the Bill To.
// 296757 work order S12289-20071 ($260 + $40 parts, Bill To BT-S10-8 Payer): Sales By Customer before / after a $40 part-2 credit (rows via rp.mjs).
// 296767 work order S12289-20072 ($100, its $20 credit CM12289-4399 used on S12289-20068): Reverse is refused.
// 296770 work order S12289-20070 ($100, its $20 credit unused on BT-S11-10 Payer): Reverse removes the invoice and voids the credit.
// ONLY=<items>. Pictures ev/<item>/Screenshot-N-*.png + marks.json, facts ev/<item>/facts.json.
import { ui } from './btui.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process';
const S = JSON.parse(fs.readFileSync('seedcr.json')); const u = await ui(); const { p, snap, norm } = u; const dlg = () => p.locator('.q-dialog:visible').last();
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const facts = {}; const F = (i, k, v) => { (facts[i] ||= {})[k] = v; fs.writeFileSync(`ev/${i}/facts.json`, JSON.stringify(facts[i], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } for (let i = 0; i < 3; i++) await p.keyboard.press('Escape').catch(() => {}); console.log(item, 'done', JSON.stringify(facts[item] || {}).slice(0, 1500)); }
const rows = () => p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const tab = async (t) => { await p.locator('.q-tab, [role=tab]').filter({ hasText: new RegExp('^\\s*' + t) }).first().click(); await p.waitForTimeout(4500); };
const finance = async (path) => { await u.openJob(path); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); };
// the Finance tab lists the invoice (and credits) inside its documents list; read its text
const finText = async () => norm(await p.locator('main').innerText()).slice(0, 1500);
const kebab = async (item) => { await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).last().click(); await p.waitForTimeout(1200); return (await u.menuItems()).slice(0, 10); };
const issueCredit = async (item, keepOnly) => { F(item, 'menu', await kebab(item)); await p.locator('.q-menu:visible .q-item').filter({ hasText: /Issue Credit/ }).first().click(); await p.waitForTimeout(3000);
  if (keepOnly) { // untick every part except the one named keepOnly (a ticked part's box click unticks it — crcred.mjs)
    for (const r of await dlg().locator('tr').filter({ has: p.locator('.q-checkbox') }).all()) { const t = norm(await r.innerText()); const on = await r.locator('[aria-checked]').first().getAttribute('aria-checked').catch(() => null); if (/\$/.test(t) && !t.includes(keepOnly) && on === 'true') { await r.locator('.q-checkbox').first().click(); await p.waitForTimeout(800); } } }
  await dlg().getByText(/Issue Store Credit/).first().click().catch(() => {}); await dlg().locator('label').filter({ hasText: /Reason/ }).locator('input, textarea').first().fill('ZZAUTOTEST returned part').catch(() => {}); await p.waitForTimeout(800);
  F(item, 'creditWindow', norm(await dlg().innerText()).slice(0, 700)); const n = await snap('credit-window', [{ loc: dlg().locator('tr').filter({ hasText: '$' }).filter({ has: p.locator('[aria-checked="true"]') }).first(), text: 'Part returned - ticked' }, { loc: dlg().getByText(/Total:/).last(), text: 'Credit total' }], 'Issue Credit window');
  await dlg().locator('button:enabled').filter({ hasText: /^\s*Issue Credit\s*$/i }).last().click(); await p.waitForTimeout(5000); return n; };
const rp = (item, tag, path, names) => { try { return JSON.parse(execFileSync('node', ['rp.mjs', String(item), tag, path, names], { encoding: 'utf8', timeout: 180000 }).split('\n').filter((l) => l.startsWith('{')).pop()); } catch (e) { return { err: String(e).slice(0, 300) }; } };

await T(296752, async () => { const o = S['S10-3'];
  await finance(`/parts/part-sale/${o.id}/part-requests`); F(296752, 1, await finText()); await snap('finance', [{ loc: p.locator('main').getByText(/INV-P12289-469|P12289-469/).first(), text: 'Invoice P12289-469' }, { loc: p.locator('main').getByText('$80.00').first(), text: '$80.00' }], 'Part sale P12289-469 - Finance tab');
  await issueCredit(296752); await p.reload(); await p.waitForTimeout(4000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); F(296752, 2, await finText());
  await snap('credit', [{ loc: p.locator('main').getByText(/CM12289-\d+|Credit/).first(), text: 'Credit for the returned part' }], 'Part sale P12289-469 - Finance tab after Issue Credit');
  await u.custPage(S['BT-S10-3 Payer'].id); await tab('Invoices'); F(296752, 3, await rows()); await snap('payer', [{ loc: p.locator('main tbody tr:visible').filter({ hasText: /CM12289/ }).first(), text: '$80.00 credit for P12289-469' }], 'BT-S10-3 Payer - Invoices tab');
  await u.custPage(S['BT-S10-3 Branch'].id); await tab('Invoices'); F(296752, 4, await rows()); await snap('branch', [{ loc: p.locator('main').locator('tbody, .q-table__bottom').first(), text: 'No credit for P12289-469' }], 'BT-S10-3 Branch - Invoices tab'); });

await T(296757, async () => { const o = S['S10-8b'];
  F(296757, 1, rp(296757, 'before', '/reports/sales-by-customer', 'BT-S10-8 Branch|BT-S10-8 Payer'));
  await finance(`/workorders/${o.id}`); F(296757, 2, await finText()); await snap('finance', [{ loc: p.locator('main').getByText('$300.00').first(), text: '$300.00 invoice' }], 'Work order S12289-20071 - Finance tab');
  const part2 = o.parts?.[1]?.part || 'Air Dryer'; await issueCredit(296757, part2.trim().slice(0, 12)); await p.reload(); await p.waitForTimeout(4000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); F(296757, 3, await finText());
  await snap('credit', [{ loc: p.locator('main').getByText(/CM12289-\d+|Credit/).first(), text: 'Credit for part 2' }], 'Work order S12289-20071 - Finance tab after Issue Credit');
  F(296757, 4, rp(296757, 'after', '/reports/sales-by-customer', 'BT-S10-8 Branch|BT-S10-8 Payer')); });

await T(296767, async () => { const o = S['S11-6-1b'];
  await finance(`/workorders/${o.id}`); F(296767, 1, await finText()); await snap('finance', [{ loc: p.locator('main').getByText('$100.00').first(), text: 'Invoice $100.00' }, { loc: p.locator('main').getByText(/CM12289-4399|-\$20\.00|\$20\.00/).first(), text: '$20.00 credit' }], 'Work order S12289-20072 - Finance tab');
  // 10 Dec 2026: the Reverse menu item itself carries the refusal ("Reverse Credit CM-4399 ($20.00) has been applied. Remove the payment …"):
  // picture the open menu with its box, record whether the item is disabled, then try the click (a disabled item does nothing)
  F(296767, 'menu', await kebab()); const rv = p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse/ }).first();
  F(296767, '2-item', { text: norm(await rv.innerText()), disabled: await rv.evaluate((e) => e.classList.contains('disabled') || e.getAttribute('aria-disabled') === 'true' || getComputedStyle(e).pointerEvents === 'none') });
  await snap('reverse-menu', [{ loc: rv, kind: 'good', text: 'Reverse refused: "Credit CM-4399 ($20.00) has been applied. Remove the payment that used it ..."' }], 'Work order S12289-20072 - Finance tab, the invoice\'s menu');
  await rv.click({ timeout: 5000 }).catch(() => {}); await p.waitForTimeout(2500);
  if (await dlg().count()) { F(296767, '2-dialog', norm(await dlg().innerText()).slice(0, 400)); await snap('reverse-dialog', [{ loc: dlg(), text: 'Reverse' }], 'After Reverse'); const y = dlg().locator('button').filter({ hasText: /^\s*(Reverse|Yes|Confirm|OK)\s*$/i }).last(); if (await y.count()) { await y.click(); } }
  await p.waitForTimeout(900); F(296767, 2, { toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), dialog: norm(await dlg().innerText().catch(() => '')).slice(0, 400) }); await snap('refused', [{ loc: p.locator('.q-notification').first(), text: 'Refusal' }, { loc: dlg(), text: 'Refusal' }], 'Reverse refused');
  for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); await p.reload(); await p.waitForTimeout(6000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
  F(296767, 3, { fin: await finText(), status: norm(await p.locator('main').getByText(/^\s*(Invoiced|Complete|Paid)\s*$/).first().innerText().catch(() => '')) }); await snap('after-reload', [{ loc: p.locator('main').getByText(/^\s*Invoiced\s*$/).first(), text: 'Still Invoiced' }, { loc: p.locator('main').getByText('$100.00').first(), text: 'Invoice still listed' }], 'Work order S12289-20072 reloaded'); });

await T(296770, async () => { const o = S['S11-10c'];
  await u.custPage(S['BT-S11-10 Payer'].id); await tab('Invoices'); F(296770, 1, await rows()); await snap('credit-available', [{ loc: p.locator('main tbody tr:visible').filter({ hasText: /CM12289/ }).first(), text: '$20.00 credit - Unapplied' }], 'BT-S11-10 Payer - Invoices tab');
  await finance(`/workorders/${o.id}`); F(296770, 2, await finText()); await snap('finance', [{ loc: p.locator('main').getByText('$100.00').first(), text: 'Invoice $100.00' }, { loc: p.locator('main').getByText(/CM12289|\$20\.00/).first(), text: '$20.00 credit' }], 'Work order S12289-20070 - Finance tab');
  F(296770, 'menu', await kebab()); await p.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await p.waitForTimeout(2500);
  if (await dlg().count()) { F(296770, '3-dialog', norm(await dlg().innerText()).slice(0, 400)); await snap('reverse-dialog', [{ loc: dlg(), text: 'Confirm Reverse' }], 'Reverse confirmation'); const y = dlg().locator('button').filter({ hasText: /^\s*(Reverse|Yes|Confirm|OK)\s*$/i }).last(); if (await y.count()) await y.click(); }
  await p.waitForTimeout(6000); F(296770, 3, { toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm), status: norm(await p.locator('main').getByText(/^\s*(Invoiced|Complete|Paid)\s*$/).first().innerText().catch(() => '')) });
  await snap('reversed', [{ loc: p.locator('main').getByText(/^\s*Complete\s*$/).first(), text: 'Complete - invoice removed' }], 'Work order S12289-20070 after Reverse');
  await u.custPage(S['BT-S11-10 Payer'].id); await tab('Invoices'); F(296770, 4, await rows()); await snap('credits-after', [{ loc: p.locator('main').locator('tbody').first(), text: 'The $20.00 credit is no longer available' }], 'BT-S11-10 Payer - Invoices tab after Reverse'); });
await u.close?.(); process.exit(0);
