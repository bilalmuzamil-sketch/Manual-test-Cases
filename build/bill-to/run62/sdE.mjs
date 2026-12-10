// sdE.mjs — 10 Dec 2026, Bill To run 62 Design group E (printed invoices / estimates), as Admin: for each case the Finance tab picture and the PDF the
// print icon opens (pdflib.mjs, rendered at 144 dpi + pdftotext). Modern cases first, then the organization's design switched to legacy ON THE SETTINGS
// SCREEN (s08b recipe), the legacy cases, and the design switched back to modern. Records: seedE.json. Usage: [ONLY=items] node sdE.mjs
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import { norm } from './lock5.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const S = JSON.parse(fs.readFileSync('seedE.json')); const a = await session(); const u = await ui(); const { p, snap } = u; const pdf = PDF(u);
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } console.log(item, 'done'); }
const ADDR = () => p.locator('main').getByText(/^\s*ADDRESSES\s*$/i).first();
async function doc(item, step, key, ps = false, label = '') { await pdf.finance(S[key].id, ps); await ADDR().scrollIntoViewIfNeeded().catch(() => {}); await p.waitForTimeout(600);
  F(item, step, { finance: norm(await p.locator('main').innerText()).match(/(Invoice|Estimate)\s*:?\s*.{0,40}/)?.[0] || null, url: p.url() }); await snap(`finance-${step}`, [{ loc: p.locator('main').getByText(/^(Invoice|Estimate)/).first(), text: 'The document on the Finance tab' }], `${label || key} - Finance tab`);
  const r = await pdf.print(`${u.dirOf()}Print-${step + 1}`); F(item, step + 1, { url: r.url, err: r.err, text: (r.text || '').slice(0, 2500) }); return r; }
const design = async () => (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
async function setDesign(want) { await u.s.go('/administration/settings'); await p.waitForTimeout(4000); await p.locator('main').getByText(/^\s*Invoice\s*$/).first().click().catch(() => {}); await p.waitForTimeout(2500);
  const lab = p.locator('main').getByText(/Legacy invoice layout/).first(); let clicked = 0;
  if (await lab.count()) { await lab.scrollIntoViewIfNeeded().catch(() => {}); const tg = lab.locator('xpath=ancestor::*[.//*[contains(@class,"q-toggle")]][1]').locator('.q-toggle').first();
    const isOn = (await tg.getAttribute('aria-checked').catch(() => null)) === 'true' || (await tg.locator('.q-toggle__inner--truthy').count()) > 0;
    if (isOn !== (want === 'Legacy')) { await tg.click(); clicked = 1; await p.waitForTimeout(2500); const cf = p.locator('.q-dialog:visible'); if (await cf.count()) { await cf.last().locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Save|Switch|Turn on|Turn off)/i }).last().click().catch(() => {}); await p.waitForTimeout(2500); } }
    const save = p.locator('main button:visible').filter({ hasText: /^\s*Save\s*$/ }); if (clicked && await save.count()) { await save.first().click(); await p.waitForTimeout(2500); } }
  let now = await design(); if (now !== want.toLowerCase()) { await a.call('/api/organizations/invoice-settings/change-design', { documentDesign: want.toLowerCase() }); now = await design(); } console.log('design', want, clicked, now); return now; }
const MOD = [296905, 296907, 296909, 296910, 296913, 296914, 296917, 370917, 396673], LEG = [296906, 296908, 296911, 296912, 296915, 296916, 370916, 396672];
if (MOD.some(run)) { const d = await setDesign('Modern');
  await T(296905, async () => { F(296905, 'design', d); await doc(296905, 1, 'D-34', false, `Work order ${S['D-34'].number} (Fort Worth, Remit To set)`); });
  await T(296907, async () => { F(296907, 'design', d); await doc(296907, 1, 'D-36', false, `Work order ${S['D-36'].number} (South Dallas, no Remit To)`); });
  await T(296909, async () => { F(296909, 'design', d); await doc(296909, 1, 'D-38', false, `Work order ${S['D-38'].number} (estimate)`); });
  await T(296910, async () => { F(296910, 'design', d); await doc(296910, 1, 'D-39', true, 'Part sale BT-D-39 (no vehicle)'); });
  await T(296913, async () => { F(296913, 'design', d); await doc(296913, 1, 'D-41', false, `Work order ${S['D-41'].number} (bills itself)`); });
  await T(296914, async () => { F(296914, 'design', d); await doc(296914, 1, 'D-42', false, `Work order ${S['D-42'].number} (bills itself, South Dallas)`); });
  await T(296917, async () => { F(296917, 'design', d); F(296917, 'saved', { long: S['BT-D-45-NorthernPlainsHeavyTruckandTrailerRepairServicesWest']?.saved, sym: S['BT-D-45 A&B "Fleet" O\'Neil <Parts> & Sons']?.saved });
    await doc(296917, 2, 'D-45-1', false, `Work order ${S['D-45-1'].number} (long-name payer)`); await doc(296917, 5, 'D-45-2', false, `Work order ${S['D-45-2'].number} (symbols payer)`); });
  await T(370917, async () => { F(370917, 'design', d); await doc(370917, 1, 'D-87', false, `Work order ${S['D-87'].number}`); });
  await T(396673, async () => { F(396673, 'design', d); await doc(396673, 1, 'D-89', true, 'Part sale BT-D-89'); }); }
if (LEG.some(run)) { const d = await setDesign('Legacy');
  await T(296906, async () => { F(296906, 'design', d); await doc(296906, 1, 'D-35', false, `Work order ${S['D-35'].number} (Fort Worth, Remit To set)`); });
  await T(296908, async () => { F(296908, 'design', d); await doc(296908, 1, 'D-37', false, `Work order ${S['D-37'].number} (South Dallas, no Remit To)`); });
  await T(296911, async () => { F(296911, 'design', d); await doc(296911, 1, 'D-40', false, `Work order ${S['D-40'].number} (estimate)`); });
  await T(296912, async () => { F(296912, 'design', d); await doc(296912, 1, 'D-66', true, 'Part sale BT-D-66 (with a vehicle)'); });
  await T(296915, async () => { F(296915, 'design', d); await doc(296915, 1, 'D-43', false, `Work order ${S['D-43'].number} (bills itself)`); });
  await T(296916, async () => { F(296916, 'design', d); await doc(296916, 1, 'D-44', false, `Work order ${S['D-44'].number} (bills itself, South Dallas)`); });
  await T(370916, async () => { F(370916, 'design', d); await doc(370916, 1, 'D-86', false, `Work order ${S['D-86'].number}`); });
  await T(396672, async () => { F(396672, 'design', d); await doc(396672, 1, 'D-88', false, `Work order ${S['D-88'].number} (estimate)`); });
  console.log('back to', await setDesign('Modern')); }
await u.close?.(); process.exit(0);
