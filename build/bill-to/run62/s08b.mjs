// s08b.mjs — 9 Dec 2026, Bill To run 62 section 08 part B, as Admin at Fort Worth Fleet Center: the batch invoice from the payer's Invoices tab (296724),
// then the organization's document design switched to legacy ON THE SETTINGS SCREEN (picture), every legacy case printed (296733 296734 296736 296737
// 296738, 296732 steps 6-7), and the design switched back to modern on screen (296732 step 8). Records: seed08.json. Usage: [ONLY=items] node s08b.mjs
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const S = JSON.parse(fs.readFileSync('seed08.json')); const a = await session(); const u = await ui(); const { p, snap } = u; const pdf = PDF(u);
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } console.log(item, 'done'); }
const ADDR = () => p.locator('main').getByText(/^\s*ADDRESSES\s*$/i).first();
async function doc(item, step, key, ps = false, label = '') { await pdf.finance(S[key].id, ps); await ADDR().scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(600);
  await snap(`finance-${step}`, [{ loc: p.locator('main').getByText(/^(Invoice|Estimate):/).first(), text: 'The document on the Finance tab' }], `${label || key} - Finance tab`);
  const r = await pdf.print(`${u.dirOf()}Print-${step + 1}`); F(item, step + 1, { url: r.url, err: r.err, head: (r.text || '').replace(/\s+/g, ' ').slice(0, 900) }); return r; }
const design = async () => (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
// switch the design on the Settings screen: Settings > Settings, the Invoice tab, the design choice; picture before Save and after
async function setDesign(item, step, want) { await u.s.go('/administration/settings'); await p.waitForTimeout(4000); await p.locator('main').getByText(/^\s*Invoice\s*$/).first().click().catch(() => {}); await p.waitForTimeout(2500);
  const lab = p.locator('main').getByText(/Legacy invoice layout/).first(); const found = await lab.count(); let clicked = 0;
  if (found) { await lab.scrollIntoViewIfNeeded().catch(() => {}); const row = lab.locator('xpath=ancestor::*[.//*[contains(@class,"q-toggle")]][1]'); const tg = row.locator('.q-toggle').first();
    const on = async () => (await tg.getAttribute('aria-checked').catch(() => null)) === 'true' || (await tg.locator('.q-toggle__inner--truthy').count()) > 0; const isOn = await on();
    if (isOn !== (want === 'Legacy')) { await tg.click(); clicked = 1; await p.waitForTimeout(2500); const cf = p.locator('.q-dialog:visible'); if (await cf.count()) { F(item, step + '-confirm', norm(await cf.last().innerText()).slice(0, 300)); await cf.last().locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Save|Switch|Turn on|Turn off)/i }).last().click().catch(() => {}); await p.waitForTimeout(2500); } }
    const save = p.locator('main button:visible').filter({ hasText: /^\s*Save\s*$/ }); if (clicked && await save.count()) { await save.first().click(); await p.waitForTimeout(2500); } }
  const now = await design(); F(item, step, { found, clicked, design: now }); await snap(`design-${want}`, [{ loc: lab, text: `Legacy invoice layout - ${want === 'Legacy' ? 'on' : 'off'}` }], `Settings - Legacy invoice layout ${want === 'Legacy' ? 'on' : 'off'}`);
  if (now !== want.toLowerCase()) { const r = await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: want.toLowerCase() }); F(item, step + '-api', { status: r.status, design: await design(), note: 'the screen switch did not take - set by the app call' }); } }
// 296724 batch: the payer's Invoices tab, tick both invoices, print them as one batch
await T(296724, async () => { const pay = S['BT-S8-8 Payer'].id; await u.custPage(pay); await p.waitForTimeout(2000); F(296724, 1, norm(await p.locator('main .q-card').first().innerText()).slice(0, 80)); await snap('payer', [{ loc: p.locator('main .q-card').first(), text: 'BT-S8-8 Payer' }], 'Customer page of BT-S8-8 Payer');
  await p.locator('.q-tab, [role=tab], a').filter({ hasText: /^\s*Invoices\s*(\(\d+\))?\s*$/ }).first().click(); await p.waitForTimeout(4000); const rows = p.locator('main tbody tr:visible'); F(296724, 2, { rows: (await rows.allInnerTexts()).map(norm).slice(0, 6) }); await snap('invoices', [{ loc: rows.first(), text: 'Invoices tab' }], 'Invoices tab');
  for (const [st, k] of [[3, 'S8-8-1'], [4, 'S8-8-2']]) { const r = rows.filter({ hasText: S[k].number }).first(); await r.locator('.q-checkbox, [role=checkbox]').first().click(); await p.waitForTimeout(1200); F(296724, st, { ticked: await r.locator('.q-checkbox[aria-checked=true], [role=checkbox][aria-checked=true]').count() }); }
  const btns = (await p.locator('main button:visible').allInnerTexts()).map(norm); F(296724, '5-buttons', btns); await snap('ticked', [{ loc: rows.filter({ hasText: S['S8-8-1'].number }).first(), text: 'Both invoices ticked' }], 'Both ticked');
  const pb = p.locator('main button:visible').filter({ hasText: /Print/i }).first(); const g = await pdf.grabNext(() => pb.click()); if (!g.buf) { F(296724, 5, 'no pdf'); return; } const r = pdf.render(g.buf, `${u.dirOf()}Print-5`, 2); F(296724, 5, { url: g.url.replace(/https:\/\/[^/]+/, ''), text: r.text.replace(/\s+/g, ' ').slice(0, 1500) }); });
await T(296733, async () => { F(296733, 'design-before', await design()); await setDesign(296733, 'design', 'Legacy'); await doc(296733, 1, 'S8-15', false, 'Work order BT-S8-15'); });
await T(296734, async () => { F(296734, 'design', await design()); await doc(296734, 1, 'S8-16', false, 'Work order BT-S8-16 (estimate)'); });
await T(296736, async () => { F(296736, 'design', await design()); await doc(296736, 1, 'S8-18', true, 'Part sale BT-S8-18'); });
await T(296737, async () => { F(296737, 'design', await design()); await doc(296737, 1, 'S8-19', true, 'Part sale BT-S8-19'); });
await T(296738, async () => { F(296738, 'design', await design()); await doc(296738, 1, 'S8-20-1', false, 'Work order BT-S8-20-1 (bills itself)'); await doc(296738, 3, 'S8-20-2', false, 'Work order BT-S8-20-2 (billed to BT-S8-20 Payer)'); });
// 296739 Location B (South Dallas, Remit To \"To this address\") - run with WANT_LOC='South Dallas Service Center'
await T(296739, async () => { if (await design() !== 'legacy') await setDesign(296739, 'design', 'Legacy'); await doc(296739, 1, 'S8-21-1', false, 'Work order BT-S8-21-1 (South Dallas)'); await doc(296739, 3, 'S8-21-2', false, 'Work order BT-S8-21-2 (South Dallas, bills itself)'); });
// 296732 steps 5-8 (steps 1-4 are in s08a's folder ev/296732; these pictures go to ev/296732-legacy)
await T('296732-legacy', async () => { if (await design() !== 'legacy') await setDesign('296732-legacy', 'design-on', 'Legacy'); F('296732-legacy', 5, await design()); await doc('296732-legacy', 6, 'S8-12-1', false, 'Work order BT-S8-12-1 (legacy)'); await doc('296732-legacy', 8, 'S8-12-2', false, 'Work order BT-S8-12-2 (legacy)'); await setDesign('296732-legacy', 'design-back', 'Modern'); });
if (await design() !== 'modern') { const r = await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: 'modern' }); console.log('restored modern by API', r.status, await design()); }
await u.close?.(); process.exit(0);
