// s12c.mjs — 10 Dec 2026, Bill To run 62 section 12 continuations (earlier pictures KEPT, new ones Screenshot-N-c-*):
// 296773 steps 8-11 (the payer is already deleted; Customers list search — the search box is not inside <main>), 296779 whole test (a payer WITH a
// contact: Edit Customer's Delete is greyed out — read its tooltip; delete the contact via Contacts tab → edit icon → Delete → Delete; then the delete flow).
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed12.json')); const u = await ui(); const { p, snap, norm } = u;
const ld = (i) => { try { return JSON.parse(fs.readFileSync(`ev/${i}/facts.json`)); } catch { return {}; } }; const facts = {}; const F = (i, k, v) => { (facts[i] ||= ld(i))[k] = v; fs.writeFileSync(`ev/${i}/facts.json`, JSON.stringify(facts[i], null, 1)); };
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
async function T(item, keep, fn) { if (!run(item)) return; u.test(item, keep); try { await fn(); } catch (e) { F(item, 'c-ERR', String(e).slice(0, 400)); await snap('c-error', [], 'error state'); } for (let i = 0; i < 3; i++) await p.keyboard.press('Escape').catch(() => {}); console.log(item, 'done'); }
const cardLoc = () => p.locator('main .q-card').first(); const dlg = () => p.locator('.q-dialog:visible').last();
const search = async (q) => { await u.s.go('/customers'); await p.waitForTimeout(4000); await p.locator('button:visible, .q-btn:visible').filter({ hasText: /^\s*search\s*Search\s*$/ }).last().click(); await p.waitForTimeout(1500); const s = p.locator('input:visible').last(); await s.fill(q); await p.waitForTimeout(4000); // the list's search box appears only after its Search button
  return p.locator('tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 5)); };
const editDel = () => p.locator('.q-dialog:visible').filter({ hasText: 'Edit Customer' }).locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first();
const ask = () => p.getByText('Are you sure you want to delete this company?');
async function delFlow(item, s0) { await u.custPage(S['BT-S12-7 Payer'].id); await p.waitForTimeout(2000); F(item, s0, norm(await cardLoc().innerText()).slice(0, 300)); await snap(`c-page-${s0}`, [{ loc: cardLoc(), text: 'Pays for / Contacts' }], 'BT-S12-7 Payer');
  await cardLoc().locator('i, button').filter({ hasText: /edit_note|edit/ }).first().click(); await p.waitForTimeout(3000); const dis = await editDel().isDisabled(); F(item, s0 + 1, { deleteDisabled: dis });
  if (dis) { const bb = await editDel().boundingBox(); await p.mouse.move(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(2500); F(item, `${s0 + 1}-tip`, norm((await p.locator('.q-tooltip:visible, [role=tooltip]:visible').allInnerTexts()).join(' | '))); await snap(`c-edit-${s0 + 1}`, [{ loc: editDel(), text: 'Delete greyed out' }, { loc: p.locator('.q-tooltip:visible').last(), text: 'Its tooltip' }], 'Edit Customer'); return 'disabled'; }
  await snap(`c-edit-${s0 + 1}`, [{ loc: editDel(), text: 'Delete' }], 'Edit Customer');
  for (let t = 0; t < 4 && !(await ask().isVisible().catch(() => false)); t++) { await editDel().click(); await ask().waitFor({ state: 'visible', timeout: 5000 }).catch(() => {}); }
  const conf = p.locator('.q-card, .q-dialog__inner').filter({ has: ask() }).last(); await snap(`c-confirm-${s0 + 2}`, [{ loc: conf, text: 'Confirmation' }], 'Confirmation');
  await conf.locator('button').filter({ hasText: /^\s*Delete\s*$/i }).last().click(); await p.getByText('Delete Customer', { exact: true }).waitFor({ state: 'visible', timeout: 5000 }).catch(() => {}); await p.waitForTimeout(1000);
  F(item, s0 + 3, { dialogs: (await p.locator('.q-dialog:visible').allInnerTexts()).map((t) => norm(t).slice(0, 300)), toasts: (await p.locator('.q-notification').allInnerTexts()).map(norm) }); await snap(`c-after-${s0 + 3}`, [{ loc: dlg(), text: 'What opens' }], 'After Delete'); return 'ok'; }

await T(296773, true, async () => { F(296773, 9, await search('BT-S12-3 Payer')); await snap('c-search-payer', [{ loc: p.locator('main').first(), text: 'No BT-S12-3 Payer' }], 'Customers - search BT-S12-3 Payer');
  F(296773, 10, await search('BT-S12-3 Branch')); await snap('c-search-branch', [{ loc: p.locator('tbody tr:visible').first(), text: 'BT-S12-3 Branch found' }], 'Customers - search BT-S12-3 Branch');
  await u.custPage(S['BT-S12-3 Branch'].id); await p.waitForTimeout(2000); F(296773, 11, norm(await cardLoc().innerText()).slice(0, 300)); await snap('c-branch', [{ loc: cardLoc(), text: 'No Bill Invoices To line' }], 'BT-S12-3 Branch'); });

await T(296779, false, async () => { const r1 = await delFlow(296779, 1); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape');
  await u.custPage(S['BT-S12-7 Payer'].id); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Contacts/ }).first().click(); await p.waitForTimeout(3000);
  const row = p.locator('tbody tr:visible').filter({ hasText: 'BT-S12-7' }).first(); F(296779, '6-before', await p.locator('tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim())));
  await row.locator('i, button').filter({ hasText: /edit_note|edit/ }).first().click(); await p.waitForTimeout(2500); await dlg().locator('button').filter({ hasText: /^\s*Delete\s*$/ }).first().click(); await p.waitForTimeout(2000);
  const cc = p.getByText('Are you sure you want to delete this contact?'); if (await cc.isVisible().catch(() => false)) { await p.locator('.q-card, .q-dialog__inner').filter({ has: cc }).last().locator('button').filter({ hasText: /^\s*Delete\s*$/i }).last().click(); await p.waitForTimeout(3000); }
  await u.custPage(S['BT-S12-7 Payer'].id); await p.waitForTimeout(2000); F(296779, 6, norm(await cardLoc().innerText()).slice(0, 300)); await snap('c-contact-gone', [{ loc: cardLoc(), text: 'Contacts 0, Pays for 1' }], 'BT-S12-7 Payer - contact deleted');
  const r2 = await delFlow(296779, 7); if (await p.getByText('Delete Customer', { exact: true }).isVisible().catch(() => false)) { await dlg().locator('button').filter({ hasText: /^\s*Cancel\s*$/ }).first().click(); await p.waitForTimeout(2000); }
  await u.custPage(S['BT-S12-7 Payer'].id); await p.waitForTimeout(2000); F(296779, 10, norm(await cardLoc().innerText()).slice(0, 200)); await snap('c-not-deleted', [{ loc: cardLoc(), text: 'Not deleted' }], 'BT-S12-7 Payer after Cancel'); });
process.exit(0);
