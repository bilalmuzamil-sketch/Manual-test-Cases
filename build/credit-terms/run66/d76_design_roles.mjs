// d76_design_roles.mjs — 4 Dec 2026, run 66 Design: 334037 (COD row menu as a user with Settings → Finance but not Customers → Create & Edit: role "ZZ CT NoCustEdit")
// and 334056 (New Customer as a user who can create customers but has no View and Manage AP/AR Data: role "ZZ CT NoAPAR"). Tech ShopView carries each role in turn
// (the roles' boxes are read back first); Tech goes back to Technician and COD back to default at the end.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import { NC } from './nclib.mjs'; import { RL, T as TG } from './rolelib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./d76/', import.meta.url).pathname; const A = await qaStart(OUT + 'admin'); const ra = RL(A), ca = CT(A); const o = {};
const save = () => fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const def = async (c, nm) => { await c.open(); const r = await c.menu(nm, 'Make Default for New Customers'); if (r?.dialog) return c.confirm(/Make Default/i); return r; };
const wide = async (s, tag) => { const p = s.page; await p.setViewportSize({ width: 1536, height: 864 }); await p.waitForTimeout(1200); const mm = await p.evaluate(() => { const se = document.scrollingElement; return { sideways: se.scrollWidth > se.clientWidth }; }); mm.pic = await s.shot(tag + '-1536'); await p.setViewportSize({ width: 1440, height: 900 }); await p.waitForTimeout(600); return mm; };
const specs = { ce: TG.custCE, apar: TG.apar, finance: TG.finance, settings: TG.settings };
try {
  for (const role of ['ZZ CT NoCustEdit', 'ZZ CT NoAPAR']) { try { await ra.editRole(role); o['toggles ' + role] = await ra.readToggles(specs); o['pic ' + role] = await A.shot('role-' + role.replace(/\W+/g, '')); } catch (e) { o['toggles ' + role] = String(e).slice(0, 200); } }
  o.dDoR = await def(ca, 'Due on Receipt');
  // 334037
  o.assign037 = await ra.assignRole('tech@shopview.com', 'ZZ CT NoCustEdit'); process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech037'); delete process.env.QL;
  try { const p = t.page; const c = CT(t); await c.open(); o.who037 = (await p.locator('header').innerText()).replace(/\s+/g, ' ').slice(-40); await p.locator('main button[aria-label="Actions for COD"]').first().click(); await p.waitForTimeout(1000);
    o.s037_1 = await p.locator('.q-menu').last().evaluate((menu) => { const r = menu.getBoundingClientRect(); return { box: { x: Math.round(r.x), w: Math.round(r.width) }, items: [...menu.querySelectorAll('.q-item')].map((e) => ({ t: e.innerText.replace(/\s+/g, ' ').trim(), greyed: e.getAttribute('aria-disabled') === 'true' || /disabled/.test(e.className) || getComputedStyle(e).opacity < 0.8, color: getComputedStyle(e).color })) }; });
    await p.locator('.q-menu').last().locator('.q-item', { hasText: 'Move Customers' }).first().hover({ force: true }); await p.waitForTimeout(1300); o.s037_2 = (await p.locator('.q-tooltip:visible, [role=tooltip]:visible').last().innerText().catch(() => '')).replace(/\n+/g, ' | '); o.tip037 = await p.locator('.q-tooltip:visible').last().evaluate((e) => { const b = e.getBoundingClientRect(); return { x: Math.round(b.x), y: Math.round(b.y), h: Math.round(b.height), w: Math.round(b.width), bg: getComputedStyle(e).backgroundColor }; }).catch(() => null);
    o.pic037 = await t.shot('037-cod-menu'); o.w037 = await wide(t, '037-cod-menu'); } catch (e) { o.err037 = String(e).slice(0, 300); o.errPic037 = await t.shot('037-error'); }
  await t.close();
  // 334056
  o.assign056 = await ra.assignRole('tech@shopview.com', 'ZZ CT NoAPAR'); process.env.QL = 'Tech'; const t2 = await qaStart(OUT + 'tech056'); delete process.env.QL;
  try { const p = t2.page; const n = NC(t2); const d = await n.openNew(); o.who056 = (await p.locator('header').innerText()).replace(/\s+/g, ' ').slice(-40); o.s056 = await d.locator('.q-field').evaluateAll((fs) => fs.map((f) => { const b = f.getBoundingClientRect(); return { label: f.querySelector('.q-field__label')?.innerText, x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height) }; })); o.text056 = (await d.innerText()).replace(/\s+/g, ' ').slice(0, 500); o.pic056 = await t2.shot('056-new-customer'); o.w056 = await wide(t2, '056-new-customer'); } catch (e) { o.err056 = String(e).slice(0, 300); o.errPic056 = await t2.shot('056-error'); }
  await t2.close();
} catch (e) { o.ERR = String(e).slice(0, 300); }
try { o.restore = (await ra.assignRole('tech@shopview.com', 'Technician'))?.after ?? 'done'; } catch (e) { o.restoreErr = String(e).slice(0, 200); }
try { o.dCOD = await def(ca, 'COD'); } catch (e) { o.codErr = String(e).slice(0, 200); }
save(); console.log(JSON.stringify(o).slice(0, 3000)); await A.close(); process.exit(0);
