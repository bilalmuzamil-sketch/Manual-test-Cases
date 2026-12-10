// p52_switch.mjs — 10 Dec 2026, Bill To section 14 seeding: change an asset's owner ON SCREEN — on the NEW owner's customer page add an asset with
// the VIN of an asset another customer owns; the app's duplicate-VIN window (VehicleDuplicateWarningDialog: "switching asset", merge) offers to move it.
// Uses p50's probe customers (A owns the asset, B is the new owner). Records each window, every non-GET call, both owners' asset lists. p52/.
import { session } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const P = JSON.parse(fs.readFileSync('p50/out.json')); const vin = JSON.parse(P.editSave[1].body).vin;
const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p52', { recursive: true }); const o = { vin }; const reqs = []; let k = 0; const shot = async (t) => p.screenshot({ path: `p52/${++k}-${t}.png` });
p.on('request', (r) => { if (r.method() !== 'GET' && /sv12289api/.test(r.url()) && !/recent-entities|collect/.test(r.url())) reqs.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 800) }); });
const list = async (id) => { const r = await a.call(`/api/customers/${id}/vehicles?per_page=20`); const d = r.j?.data; return (d?.vehicles || d?.collection || []).map((v) => v.unit + '|' + v.vin); };
o.before = { A: await list(P.A), B: await list(P.B) };
await u.custPage(P.B); await p.locator('.q-tab, [role=tab]').filter({ hasText: /^\s*Assets/ }).first().click(); await p.waitForTimeout(4000);
o.btns = await p.locator('main button:visible').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); await shot('assets');
await p.locator('main button:visible').filter({ hasText: /New|Add Asset|Add/ }).last().click(); await p.waitForTimeout(3000); const d = () => p.locator('.q-dialog:visible').last();
o.dlg1 = norm(await d().innerText()).slice(0, 500);
const lab = (re) => d().locator('label').filter({ hasText: re }).first();
await lab(/Contact/).click(); await p.waitForTimeout(1500); o.contactOpts = (await menuItems()).slice(0, 5); await p.locator('.q-menu:visible .q-item').first().click().catch(() => {}); await p.waitForTimeout(1000);
await lab(/Make/).click(); await p.waitForTimeout(800); await lab(/Make/).locator('input').fill('WESTERN').catch(() => {}); await p.waitForTimeout(2000); await p.locator('.q-menu:visible .q-item').filter({ hasText: /WESTERN STAR/ }).first().click().catch(() => {}); await p.waitForTimeout(800);
await lab(/Unit/).locator('input').fill('ZZ p52 unit').catch(() => {});
await lab(/VIN/).locator('input').fill(vin); await lab(/VIN/).locator('input').press('Tab'); await p.waitForTimeout(4000); await shot('vin');
o.dlg2 = (await p.locator('.q-dialog:visible').allInnerTexts()).map(norm).map((t) => t.slice(0, 600));
for (let i = 0; i < 4; i++) { const all = await p.locator('.q-dialog:visible').count(); if (!all) break; const txt = norm(await d().innerText()); o['step' + i] = txt.slice(0, 700); await shot('dlg' + i);
  const b = d().locator('button:enabled').filter({ hasText: /Are You Sure|Add To Customer|Switch|Move|Use this|Use existing|Transfer|Yes|Confirm|Continue|Select/i }).first(); if (await b.count()) { o['click' + i] = norm(await b.innerText()); await b.click(); await p.waitForTimeout(4000); continue; }
  const rad = d().locator('.q-radio, [role=radio]').first(); if (await rad.count() && !o['radio' + i]) { o['radio' + i] = true; await rad.click(); await p.waitForTimeout(1000); continue; }
  const s = d().locator('button:enabled').filter({ hasText: /^\s*Save\s*$/ }).last(); if (await s.count()) { o['save' + i] = true; await s.click(); await p.waitForTimeout(4000); continue; } break; }
o.reqs = reqs; o.after = { A: await list(P.A), B: await list(P.B) }; fs.writeFileSync('p52/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); await u.close?.(); process.exit(0);
