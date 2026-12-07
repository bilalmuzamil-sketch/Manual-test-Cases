// p150_fix2.mjs — 7 Dec 2026, run 66: (a) SV-13833 retry — "Make Net 30 the default?" window width vs the New Credit Term window (334040), Cancel; (b) SV-13839 — Tech on the
// custom role "ZZ CT FinOnly" (Finance on, no Customers Create & Edit): the hover box under the greyed "Move Customers" on the COD row (334037). Tech back on Technician.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import { RL } from './rolelib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p150/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const c = CT(s); const rl = RL(s); const o = {};
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)] : null; };
const pick = async (email, name) => { const d = await rl.openStaff(email); const f = d.locator('.q-field:has(.q-field__label:text-is("Role"))').first(); await f.click(); await p.waitForTimeout(1500);
  const re = new RegExp('^\\s*(check\\s*)?' + name.replace(/[/]/g, '\\/') + '\\s*$'); let opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first();
  for (let k = 0; k < 20 && !(await opt.count()); k++) { const b = await p.locator('.q-menu:visible').last().boundingBox(); if (!b) break; await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.wheel(0, 250); await p.waitForTimeout(250); opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); }
  const found = await opt.count(); if (found) { await opt.click(); await p.waitForTimeout(800); await d.locator('button').filter({ hasText: /Save/ }).last().click(); await p.waitForTimeout(3500); } else await p.keyboard.press('Escape');
  await p.goto(`https://${s.HOST}/administration/staff?search=${encodeURIComponent(email)}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); return { found, row: (await p.locator('main tbody tr', { hasText: email }).first().innerText()).replace(/\s+/g, ' ') }; };

try {
  await c.open(); await p.locator('main button[aria-label="New Credit Term"]').first().click(); await p.waitForTimeout(1500); o.newBox = await box(p.locator('.q-dialog:visible .q-card').last()); o.pic0 = OUT + '00-new-credit-term.png'; await p.screenshot({ path: o.pic0 });
  await p.locator('.q-dialog:visible').last().getByRole('button', { name: /close|Cancel/i }).first().click().catch(() => p.keyboard.press('Escape')); await p.waitForTimeout(1500); await p.reload({ waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
  o.menu = await c.menu('Net 30', 'Make Default for New Customers'); const card = p.locator('.q-dialog:visible .q-card').last(); o.mdBox = await box(card); o.title = (await card.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 140); o.pic1 = OUT + '01-make-default.png'; await p.screenshot({ path: o.pic1 });
  const cancel = p.locator('.q-dialog:visible').last().getByRole('button', { name: 'Cancel' }).first(); if (await cancel.count()) await cancel.click(); await p.waitForTimeout(1000);
} catch (e) { o.ERRa = String(e).slice(0, 240); }
try { o.assign = await pick('tech@shopview.com', 'ZZ CT FinOnly');
  process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech/'); const tp = t.page; try { await tp.goto(`https://${t.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(6000);
    const b = tp.locator('main button[aria-label="Actions for COD"]').first(); await b.click(); await tp.waitForTimeout(1200); const m = tp.locator('.q-menu:visible').last(); const it = m.locator('.q-item').filter({ hasText: 'Move Customers' }).first(); o.items = (await m.locator('.q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim());
    await it.hover(); await tp.waitForTimeout(1300); const tip = tp.locator('.q-tooltip:visible, [role=tooltip]:visible').last(); o.tip = { text: (await tip.innerText().catch(() => '')).replace(/\s+/g, ' '), box: await box(tip), item: await box(it), menu: await box(m) }; o.pic2 = OUT + '02-tech-hover.png'; await tp.screenshot({ path: o.pic2 }); } finally { await t.close(); process.env.QL = 'Admin'; } } catch (e) { o.ERRb = String(e).slice(0, 240); }
try { o.back = await pick('tech@shopview.com', 'Technician'); } catch (e) { o.backErr = String(e).slice(0, 160); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
