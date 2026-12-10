// s08a.mjs — 9 Dec 2026, Bill To run 62 section 08 part A (modern design, Fort Worth Fleet Center), as Admin: for each case, the Finance tab picture
// and the PDF the print icon opens (pdflib), plus the Edit Customer flows of 296726 / 296735 and the duplicate-name refusal of 296728 (on screen).
// Records: seed08.json. Output per item: ev/<item>/ Screenshot-N-*.png, Print-*.pdf/png/txt, facts.json. Usage: [ONLY=items] node s08a.mjs
import { view } from './btapi.mjs'; import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import { NC } from '../../credit-terms/run66/nclib.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const S = JSON.parse(fs.readFileSync('seed08.json')); const u = await ui(); const { p, snap } = u; const nc = NC(u.s); const pdf = PDF(u);
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } console.log(item, 'done'); }
const ADDR = () => p.locator('main').getByText(/^\s*ADDRESSES\s*$/i).first();
// step pair: Finance tab picture + printed PDF
async function doc(item, step, key, ps = false, label = '') { await pdf.finance(S[key].id, ps); await ADDR().scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(600);
  F(item, step, { finance: norm(await p.locator('main').innerText()).match(/(Invoice|Estimate): .{0,40}/)?.[0] || null }); await snap(`finance-${step}`, [{ loc: ADDR(), text: 'Addresses' }], `${label || key} - Finance tab`);
  const r = await pdf.print(`${u.dirOf()}Print-${step + 1}`); F(item, step + 1, { url: r.url, err: r.err, head: (r.text || '').replace(/\s+/g, ' ').slice(0, 700) }); return r; }
async function editCust(item, step, id, changes, label) { await u.custPage(id); await p.waitForTimeout(1500); await snap(`cust-${step}`, [{ loc: p.locator('main .q-card').first(), text: 'Customer page' }], `${label} - customer page`);
  await p.locator('i').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(6500); const d = p.locator('.q-dialog:visible').last(); const labels = (await d.locator('.q-field__label').allInnerTexts()).map(norm); const res = {};
  for (const [re, v] of changes) { const lab = labels.find((l) => re.test(l)); res[lab || String(re)] = lab ? await nc.typeIn(d, lab, v) : 'missing'; }
  res.read = await nc.readF(d); F(item, step, res); await snap(`edit-${step}`, [{ loc: d, text: 'Edit Customer - changed values' }], 'Edit Customer');
  await d.getByRole('button', { name: /^Save/ }).last().click(); await p.waitForTimeout(700); const toasts = (await p.locator('.q-notification:visible').allInnerTexts().catch(() => [])).map(norm);
  await snap(`saved-${step}`, [{ loc: p.locator('.q-notification:visible').first(), text: 'Message after Save' }, { loc: p.locator('main .q-card').first(), text: 'Customer card' }], 'After Save'); await p.waitForTimeout(2500);
  res.after = { toasts, dialogOpen: await p.locator('.q-dialog:visible').count(), card: norm(await p.locator('main .q-card').first().innerText().catch(() => '')).slice(0, 200) }; F(item, step, res); return res; }
await T(296719, async () => { await doc(296719, 1, 'S8-1', false, 'Work order BT-S8-1'); });
await T(296720, async () => { await doc(296720, 1, 'S8-5', false, 'Work order BT-S8-5 (estimate)'); });
await T(296721, async () => { for (let i = 1; i <= 4; i++) await doc(296721, 2 * i - 1, `S8-3-${i}`, false, `Work order BT-S8-3-${i} (estimate)`); });
await T(296722, async () => { await doc(296722, 1, 'S8-6', true, 'Part sale BT-S8-6'); });
await T(296723, async () => { await doc(296723, 1, 'S8-7', true, 'Part sale BT-S8-7'); });
await T(296725, async () => { await doc(296725, 1, 'S8-9-1', false, 'Work order BT-S8-9-1 (bills itself)'); await doc(296725, 3, 'S8-9-2', false, 'Work order BT-S8-9-2 (billed to BT-S8-9 Payer)'); });
await T(296726, async () => { await doc(296726, 1, 'S8-4', false, 'Work order BT-S8-4');
  await editCust(296726, '3-7', S['BT-S8-4 Customer'].id, [[/^Name/i, 'BT-S8-4 Renamed'], [/^Address 1/i, '200 Second Avenue']], 'BT-S8-4 Customer');
  await doc(296726, 8, 'S8-4', false, 'Work order BT-S8-4 after the rename'); });
await T(296735, async () => { await doc(296735, 1, 'S8-17', false, 'Work order BT-S8-17 (estimate)');
  await editCust(296735, '3-6', S['BT-S8-17 Customer'].id, [[/^Address 1/i, '200 Second Avenue']], 'BT-S8-17 Customer');
  await doc(296735, 7, 'S8-17', false, 'Work order BT-S8-17 after the address change'); });
await T(296732, async () => { await doc(296732, 1, 'S8-12-1', false, 'Work order BT-S8-12-1'); await doc(296732, 3, 'S8-12-2', false, 'Work order BT-S8-12-2'); });
await T(296729, async () => { await doc(296729, 1, 'S8-2-1', false, 'Work order BT-S8-2-1 (South Dallas)'); await doc(296729, 3, 'S8-2-2', false, 'Work order BT-S8-2-2 (South Dallas, bills itself)'); });
await T(296727, async () => { await doc(296727, 1, 'S8-14', false, 'Work order BT-S8-14 (invoiced, bills itself)'); await p.locator('.q-tab', { hasText: /^Lines/ }).first().click().catch(() => {}); await p.waitForTimeout(2000);
  F(296727, 3, { changeAction: await p.locator('[data-test-id=customer_card_change_action]').count() }); await snap('card', [{ loc: p.locator('main .q-card').nth(1), text: 'Invoiced - no Change Customer button' }], 'Customer card'); });
// 296728 precondition: rename the payer to the customer's name — the app refuses (API said "Company with provided name already exists."); show it on screen
await T(296728, async () => { await editCust(296728, 'rename', S['BT-S8-13 Twin Fleet Payer'].id, [[/^Name/i, 'BT-S8-13 Twin Fleet']], 'BT-S8-13 Twin Fleet Payer'); });
await u.close?.(); process.exit(0);
