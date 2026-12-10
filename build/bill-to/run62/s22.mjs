// s22.mjs — 10 Dec 2026, Bill To run 62: 296726 as reworded for the QA lead's ruling Q1 (Chris Ward question 36): steps 1-9 rename the customer and re-print the
// issued invoice (helpers from s08a.mjs); step 10 = the invoiced work order's Customer card offers no Change Customer. The customer's name and Address 1 are
// first put back to "BT-S8-4 Customer" / "100 First Avenue" through the API (the test's precondition). Usage: node s22.mjs
import { view, session, setCustomer } from './btapi.mjs'; import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import { NC } from '../../credit-terms/run66/nclib.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed08.json')); const u = await ui(); const { p, snap } = u; const nc = NC(u.s); const pdf = PDF(u);
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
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
async function T(item, fn) { u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } console.log(item, 'done'); }
const a = await session(); const id = S['BT-S8-4 Customer'].id;
const back = await setCustomer(a, id, 'BT-S8-4 Customer', { address_1: '100 First Avenue', address_2: null, city: 'Calgary', state_or_province: 'Alberta', postal_code: 'T2P 1A1', country_code: 'CA' }); console.log('restore', JSON.stringify(back));
const w = await view(a, S['S8-4'].id); console.log('wo', w.status, w.company_name, w.bill_to_company_name);
await T(296726, async () => { F(296726, 'start', { restore: back, status: w.status, cust: w.company_name, bill: w.bill_to_company_name });
  await doc(296726, 1, 'S8-4', false, 'Step 1: work order BT-S8-4');
  await editCust(296726, '3-7', id, [[/^Name/i, 'BT-S8-4 Renamed'], [/^Address 1/i, '200 Second Avenue']], 'Step 3: BT-S8-4 Customer');
  await doc(296726, 8, 'S8-4', false, 'Step 8: work order BT-S8-4 after the rename');
  const ch = p.locator('[data-test-id=customer_card_change_action]'); const card = p.locator('.q-card').filter({ hasText: 'BT-S8-4 Customer' }).first(); await card.hover().catch(() => {}); await p.waitForTimeout(900);
  const cnt = await ch.count(); const vis = cnt ? await ch.first().isVisible() : false; F(296726, 10, { changeCustomer: { count: cnt, visible: vis }, card: norm(await card.innerText().catch(() => '')).slice(0, 200), status: (await view(a, S['S8-4'].id)).status });
  await snap('card-10', [{ loc: card, kind: vis ? 'bad' : 'good', text: vis ? 'Change Customer shows' : 'No Change Customer (two arrows) while invoiced' }], 'Step 10: Customer card of the invoiced work order'); });
process.exit(0);
