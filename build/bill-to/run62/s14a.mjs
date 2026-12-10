// s14a.mjs — 10 Dec 2026, Bill To run 62 section 14 (asset Work Orders tab): 296790 (whole history at this location, 1600 px toolbar, Search, Location B)
// and 296791 (Customer chip lists customers and Bill Tos A to Z, filters by either). Records seed14.json. Pictures ev/<item>/, facts.json.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed14.json')); const u = await ui(); const { p, snap, norm, menuItems } = u;
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const facts = {}; const F = (i, k, v) => { (facts[i] ||= {})[k] = v; fs.writeFileSync(`ev/${i}/facts.json`, JSON.stringify(facts[i], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } for (let i = 0; i < 3; i++) await p.keyboard.press('Escape').catch(() => {}); console.log(item, 'done'); }
const tab = async (assetKey, owner, keepLoc) => { if (!keepLoc) await u.custPage(S[owner].id); /* custPage puts the shared admin back on Fort Worth (seed14 used South Dallas) */ await u.s.go(`/customers/vehicle/${S[assetKey].vehicle}/work-orders?companyId=${S[owner].id}`); await p.waitForTimeout(6000); };
const rows = () => p.locator('main tbody tr:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
const heads = () => p.locator('main thead th:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const chip = () => p.locator('main').getByText(/Customer:/).first();
const toolbar = async () => { const items = { search: p.locator('main').getByText(/^\s*search\s*Search\s*$|^Search$/).first(), status: p.locator('main').getByText(/Status/).first(), chip: chip(), New: p.locator('main button:visible').filter({ hasText: /^\s*New\s*$/ }).first() }; const o = {};
  for (const [k, l] of Object.entries(items)) { const b = await l.boundingBox().catch(() => null); o[k] = b && [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; } const ys = Object.values(o).filter(Boolean).map((b) => b[1] + b[3] / 2); o.oneLine = ys.length === 4 && Math.max(...ys) - Math.min(...ys) < 12; return o; };
const panel = () => p.locator('.q-menu:visible').last();
const tick = async (name) => { await panel().getByText(name, { exact: true }).first().click(); await p.waitForTimeout(1500); };
const outside = async () => { await p.mouse.click(1000, 700); await p.waitForTimeout(3500); };
const wantLoc = async (start) => { const c = p.locator('header').getByText(/South Dallas|Fort Worth|BT-S8/).first(); await c.click(); await p.waitForTimeout(1500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Change Location' }).first().click(); await p.waitForTimeout(1500);
  await p.locator('.q-menu:visible').last().getByText(new RegExp('^\\s*' + start)).first().click(); await p.waitForTimeout(6000); return norm(await p.locator('header').getByText(/South Dallas|Fort Worth|BT-S8/).first().innerText().catch(() => '')); };

await T(296790, async () => { const n = (k) => S[k].number; await tab('S14-1 asset', 'BT-S14-1 Owner');
  F(296790, 1, { rows: await rows(), heads: await heads(), toolbar: await toolbar(), chip: norm(await chip().innerText()) });
  const r1 = p.locator('main tbody tr:visible').filter({ hasText: n('BT-S14-1-1') }).first(), r2 = p.locator('main tbody tr:visible').filter({ hasText: n('BT-S14-1-2') }).first();
  await snap('tab', [{ loc: r1, text: n('BT-S14-1-1') + ' - BT-S14-1 Previous Owner (older, first)' }, { loc: r2, text: n('BT-S14-1-2') + ' - BT-S14-1 Owner' }, { loc: p.locator('main thead').first(), text: 'Customer column, no Bill To column' }, { loc: chip(), text: 'Customer: All customers' }], 'Asset BT-S14-1 Unit - Work Orders tab (Fort Worth Fleet Center)');
  await p.setViewportSize({ width: 1600, height: 900 }); await p.waitForTimeout(2500); F(296790, 2, await toolbar()); await snap('1600', [{ loc: p.locator('main').getByText(/Status/).first(), text: 'Toolbar on one line' }], 'At 1600 px');
  const pre = n('BT-S14-1-1').replace(/-\d+$/, '-').slice(0, 7); const sb = p.locator('main').getByText(/Search/).first(); await sb.click().catch(() => {}); await p.waitForTimeout(1000); const si = p.locator('main input:visible').first(); await si.fill(pre); await p.waitForTimeout(4000);
  F(296790, 3, { typed: pre, rows: await rows(), toolbar: await toolbar() }); await snap('search', [{ loc: si, text: 'Search: ' + pre }, { loc: p.locator('main tbody').first(), text: 'Both work orders listed' }], 'Search typed');
  await p.setViewportSize({ width: 1440, height: 900 }); F(296790, 4, await wantLoc('South Dallas')); await snap('loc-b', [{ loc: p.locator('header').getByText(/South Dallas/).first(), text: 'Location B' }], 'Header location switched');
  await tab('S14-1 asset', 'BT-S14-1 Owner', true); F(296790, 5, { rows: await rows() }); await snap('tab-b', [{ loc: p.locator('main tbody tr:visible').filter({ hasText: n('BT-S14-1-3') }).first(), text: n('BT-S14-1-3') + ' only' }], 'Work Orders tab at South Dallas');
  F(296790, 'back', await wantLoc('Fort Worth')); });

await T(296791, async () => { const n = (k) => S[k].number; await tab('S14-2 asset', 'BT-S14-2 Mesa Owner'); F(296791, 1, { rows: await rows(), heads: await heads() });
  await snap('tab', [{ loc: p.locator('main thead').first(), text: 'Bill To column after Customer' }, { loc: p.locator('main tbody tr:visible').filter({ hasText: n('BT-S14-2-2') }).first(), text: n('BT-S14-2-2') + ' - Bill To BT-S14-2 Alder Payer' }, { loc: p.locator('main tbody tr:visible').filter({ hasText: n('BT-S14-2-1') }).first(), text: n('BT-S14-2-1') + ' - Bill To blank' }], 'Asset BT-S14-2 Unit - Work Orders tab');
  await chip().click(); await p.waitForTimeout(2000); F(296791, 2, { panel: norm(await panel().innerText()), items: await menuItems(), inputs: await panel().locator('input').count() }); await snap('panel', [{ loc: panel(), text: 'All customers, the line, then 3 names A to Z, no search box' }], 'Customer panel');
  await tick('BT-S14-2 Alder Payer'); F(296791, 3, { panel: norm(await panel().innerText()), chip: norm(await chip().innerText()) }); await snap('ticked', [{ loc: panel(), text: 'Alder Payer ticked - 1 selected' }, { loc: chip(), text: 'Chip' }], 'BT-S14-2 Alder Payer ticked');
  await outside(); F(296791, 4, { rows: await rows(), panels: await p.locator('.q-menu:visible').count() }); await snap('filtered', [{ loc: p.locator('main tbody').first(), text: 'Only ' + n('BT-S14-2-2') }], 'After clicking outside');
  await chip().click(); await p.waitForTimeout(2000); F(296791, 5, norm(await panel().innerText())); await snap('panel2', [{ loc: panel(), text: 'Alder Payer still ticked' }], 'Customer panel again');
  await tick('BT-S14-2 Zinnia Previous Owner'); F(296791, 6, norm(await panel().innerText())); await snap('ticked2', [{ loc: panel(), text: 'Zinnia Previous Owner ticked as well' }], 'Second name ticked');
  await outside(); F(296791, 7, { rows: await rows() }); await snap('both', [{ loc: p.locator('main tbody').first(), text: 'Both work orders listed' }], 'After clicking outside'); });
await u.close?.(); process.exit(0);
