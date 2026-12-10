// s11c.mjs — 10 Dec 2026, Bill To run 62 continuations (earlier pictures KEPT: u.test(item, true); new pictures are Screenshot-N-c-*.png):
// 296629 steps 3-6 (the split already happened in s03b-r3: new work order S12289-20057 holds Line Two), 296762 step 11 (print the new invoice; a
// "New Customer Payment" window that opens after Create Invoice blocked Print twice — this opens the Finance tab fresh), 296765 steps 8-13 (Add Deposit
// is on the FINANCE tab: Create Deposit window → Payment Method, $ Deposit Amount, Record Deposit; then the tooltip and the Right Payer's Deposits tab).
import { session, view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import { BT } from './lock5.mjs'; import fs from 'fs';
const a = await session(); const u = await ui(); const { p, snap, norm, menuItems } = u; const pdf = PDF(u);
const S3 = JSON.parse(fs.readFileSync('seed03b.json')); const S11 = JSON.parse(fs.readFileSync('seed11.json'));
const ld = (i) => { try { return JSON.parse(fs.readFileSync(`ev/${i}/facts.json`)); } catch { return {}; } }; const facts = {}; const F = (i, k, v) => { (facts[i] ||= ld(i))[k] = v; fs.writeFileSync(`ev/${i}/facts.json`, JSON.stringify(facts[i], null, 1)); };
const closeDlg = async () => { for (let i = 0; i < 3 && await p.locator('.q-dialog:visible').count(); i++) { await p.keyboard.press('Escape'); await p.waitForTimeout(1200); } };
const tipOf = async () => { const bb = await BT(p).boundingBox(); await p.mouse.move(bb.x + 40, bb.y + bb.height / 2); await p.waitForTimeout(4500); return norm((await p.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' | ')); };
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
async function T(item, fn) { if (!run(item)) return; u.test(item, true); try { await fn(); } catch (e) { F(item, 'c-ERR', String(e).slice(0, 400)); await snap('c-error', [], 'error state'); } await closeDlg(); console.log(item, 'done'); }

await T(296629, async () => { const o = S3['S3-8']; await u.custPage(S3['BT-S3-8 Shop'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Work Orders/ }).first().click(); await p.waitForTimeout(4000);
  F(296629, 'c-list', await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 6)));
  await p.locator('main tbody tr:visible').filter({ hasText: 'S12289-20057' }).first().click(); await p.waitForTimeout(4000); const nid = (p.url().match(/workorders\/([0-9a-f-]{36})/) || [])[1]; const w = nid ? await view(a, nid) : {};
  F(296629, 3, { url: p.url(), company: w.company_name, main: norm((await p.locator('main').innerText()).slice(0, 400)) }); await snap('c-new-wo', [{ loc: p.locator('text=BT-S3-8 Line Two').first(), text: 'Holds BT-S3-8 Line Two only' }, { loc: p.locator('text=BT-S3-8 Shop').first(), text: 'For BT-S3-8 Shop' }], 'The new work order S12289-20057');
  F(296629, 4, norm(await BT(p).innerText())); await snap('c-new-card', [{ loc: BT(p), text: 'Bill To - BT-S3-8 Payer' }], 'The new work order - Customer card');
  await u.openJob(`/workorders/${o.id}`); await p.waitForTimeout(2500); F(296629, 5, (await p.locator('main').innerText()).match(/BT-S3-8 Line (One|Two)/g)); await snap('c-orig', [{ loc: p.locator('text=BT-S3-8 Line One').first(), text: 'Holds BT-S3-8 Line One only' }], 'Work order BT-S3-8 (S12289-19989) again');
  F(296629, 6, norm(await BT(p).innerText())); await snap('c-orig-card', [{ loc: BT(p), text: 'Bill To - still BT-S3-8 Payer' }], 'Work order BT-S3-8 - Customer card'); });

await T(296762, async () => { const k = S11['S11-2']; await u.openJob(`/workorders/${k.id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); await closeDlg();
  await snap('c-fin-11', [{ loc: p.locator('main').getByText(/^Invoice:/).first(), text: 'The new invoice' }], `Work order ${k.number} - Finance tab`);
  const r = await pdf.print(`${u.dirOf()}Print-11`); F(296762, 11, { err: r.err, head: (r.text || '').replace(/\s+/g, ' ').slice(0, 900) }); });

await T(296765, async () => { const k = S11['S11-4']; await u.openJob(`/workorders/${k.id}`); await p.waitForTimeout(2500); F(296765, '7-check', norm(await BT(p).innerText()));
  await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); await p.locator('button:visible', { hasText: 'Add Deposit' }).first().click(); await p.waitForTimeout(2500); const d = p.locator('.q-dialog:visible').last();
  F(296765, 8, norm(await d.innerText()).slice(0, 300)); await snap('c-dep-window', [{ loc: d, text: 'The deposit window' }], 'Add Deposit');
  const am = d.locator('label').filter({ hasText: /Deposit Amount/ }).locator('input').first(); await am.fill('10.00'); F(296765, 9, await am.inputValue());
  await d.locator('label').filter({ hasText: /Payment Method/ }).first().click(); await p.waitForTimeout(1500); const opt = p.locator('.q-menu:visible .q-item').first(); const on = norm(await opt.innerText()); await opt.click(); await p.waitForTimeout(800);
  F(296765, 10, { picked: on, field: norm(await d.locator('label').filter({ hasText: /Payment Method/ }).first().innerText()) }); await snap('c-dep-filled', [{ loc: d, text: 'Amount 10.00, method picked' }], 'Add Deposit - filled');
  await d.locator('button', { hasText: /Record Deposit|Submit Deposit/ }).first().click(); await p.waitForTimeout(5000); const w = await view(a, k.id);
  F(296765, 11, { lock: w.bill_to_deposit_lock, fin: (await p.locator('main').innerText()).match(/Payments \(Deposit\)[^\n]*\n?[^\n]*/)?.[0] || null, toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm) });
  const dep = p.locator('main').getByText(/Payments \(Deposit\)/).first(); await dep.scrollIntoViewIfNeeded().catch(() => {}); await snap('c-dep-new', [{ loc: dep, text: 'The new $10.00 deposit' }], 'Finance tab after Record Deposit');
  await p.locator('.q-tab', { hasText: /^\s*Lines/ }).first().click().catch(() => {}); await p.waitForTimeout(2500); F(296765, 12, await tipOf()); await snap('c-tip2', [{ loc: p.locator('.q-tooltip:visible').last(), text: 'Tooltip - BT-S11-4 Right Payer' }, { loc: BT(p), text: 'Bill To' }], 'Hover on Bill To again');
  await u.custPage(S11['BT-S11-4 Right Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Deposits/ }).first().click(); await p.waitForTimeout(4000);
  F(296765, 13, await p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 6))); await snap('c-right-dep', [{ loc: p.locator('main tbody tr:visible').filter({ hasText: k.number }).first(), text: `$10.00 deposit for ${k.number}` }], 'BT-S11-4 Right Payer - Deposits tab'); });
process.exit(0);
