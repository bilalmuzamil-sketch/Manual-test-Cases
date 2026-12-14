// c83342.mjs — 14 Dec 2026: re-check of SV-14081 comment 83342 (QA lead asked). At 1440 px, nothing typed: does "New" stay on the toolbar line on the
// asset Work Orders tab of BT-S14-7 Unit and BT-S14-5 Unit, and after the long unspaced name is picked in the Customer chip? Also 1536 / 1600 px.
// Records: seed14.json. Pictures: ev/c83342/. Helpers copied from s14b.mjs.
import { ui } from './btui.mjs'; import fs from 'fs';
const S = JSON.parse(fs.readFileSync('seed14.json')); const u = await ui(); const { p, snap, norm } = u;
const facts = {}; const F = (k, v) => { facts[k] = v; fs.writeFileSync('ev/c83342/facts.json', JSON.stringify(facts, null, 1)); };
const tab = async (assetKey, owner) => { await u.custPage(S[owner].id); await u.s.go(`/customers/vehicle/${S[assetKey].vehicle}/work-orders?companyId=${S[owner].id}`); await p.waitForTimeout(6000); };
const chip = () => p.locator('main').getByText(/Customer:/).first();
const newBtn = () => p.locator('main button:visible').filter({ hasText: /^\s*New\s*$/ }).first();
const toolbar = async () => { const items = { search: p.locator('main').getByText(/^\s*search\s*Search\s*$|^Search$/).first(), status: p.locator('main').getByText(/Status/).first(), chip: chip(), New: newBtn() }; const o = {};
  for (const [k, l] of Object.entries(items)) { const b = await l.boundingBox().catch(() => null); o[k] = b && [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)]; } const ys = Object.values(o).filter(Boolean).map((b) => b[1] + b[3] / 2); o.oneLine = ys.length === 4 && Math.max(...ys) - Math.min(...ys) < 12; return o; };
const panel = () => p.locator('.q-menu:visible').last();
const outside = async () => { await p.mouse.click(700, 700); await p.waitForTimeout(3500); };
const tbLoc = () => p.locator('main').getByText(/Customer:/).first().locator('xpath=ancestor::div[.//button][1]');
const mk = (o, label) => [{ loc: newBtn(), kind: o.oneLine ? 'good' : 'bad', text: o.oneLine ? '"New" on the same line - ' + label : '"New" dropped to a second line - ' + label }, { loc: chip(), text: 'Customer chip' }];
u.test('c83342');
for (const w of [1440, 1536, 1600]) {
  await p.setViewportSize({ width: w, height: 900 });
  for (const [key, owner, unit] of [['S14-7 asset', 'BT-S14-7 Owner', 'BT-S14-7 Unit'], ['S14-5 asset', 'BT-S14-5 Owner', 'BT-S14-5 Unit']]) {
    await tab(key, owner); for (let a = 0; a < 2; a++) { await p.waitForTimeout(1500); }
    const o1 = await toolbar(); const o1b = await toolbar(); F(`${w}-${unit}-open`, { first: o1, second: o1b, vw: await p.evaluate(() => innerWidth), search: await p.locator('main input').first().inputValue().catch(() => null) });
    await snap(`${w}-${unit.replace(/ /g, '')}-open`, mk(o1b, `${w} px, Search empty`), `${unit} - Work Orders tab - ${w} px - nothing typed`);
    if (unit === 'BT-S14-7 Unit') { await chip().click(); await p.waitForTimeout(2000);
      await panel().getByText('BT-S14-7NorthernPlainsHeavyTruckandTrailerRepairServicesWest', { exact: true }).first().click(); await p.waitForTimeout(1500); await outside();
      const o2 = await toolbar(); F(`${w}-${unit}-longname`, { tb: o2, chip: norm(await chip().innerText().catch(() => '')) });
      await snap(`${w}-longname`, mk(o2, `${w} px, long name picked`), `${unit} - ${w} px - long unspaced name picked in the Customer chip`); }
  }
}
await u.close(); console.log(JSON.stringify(Object.fromEntries(Object.entries(facts).map(([k, v]) => [k, v.second ? v.second.oneLine : v.tb.oneLine]))), facts['1440-BT-S14-7 Unit-longname']?.chip);
