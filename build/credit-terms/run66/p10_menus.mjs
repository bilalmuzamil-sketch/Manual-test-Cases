// p10_menus.mjs — 4 Dec 2026, run 66 S2 (333783–333801): menu contents in every state. Steps change the default and deactivate terms; COD is set default again at the end.
import { qaStart } from './qalib.mjs'; import { CT, readMenu } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./p10/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const c = CT(s); const o = {};
const def = async (nm) => { await c.open(); const m = await c.menu(nm, 'Make Default for New Customers'); if (m?.dialog) return await c.confirm(/Make Default/i); return m; };
const deact = async (nm) => { await c.open(); return c.menu(nm, 'Deactivate'); };
o.A_COD_default = await readMenu(s, c, 'COD'); o.B_DoR = await readMenu(s, c, 'Due on Receipt'); o.C_CreditHold = await readMenu(s, c, 'Credit Hold'); o.D_Net20 = await readMenu(s, c, 'Net 20');
o.E_deactNet50 = await deact('Net 50'); o.E_Net50 = await readMenu(s, c, 'Net 50', 'Inactive'); o.F_ZZNet365 = await readMenu(s, c, 'ZZ Net 365'); o.G_Held1 = await readMenu(s, c, 'ZZ Held By 1');
// 333801: blocked items do nothing
await c.open(); await p.locator('main button[aria-label="Actions for ZZ Held By 1"]').first().click(); await p.waitForTimeout(1000); const m = p.locator('.q-menu').last(); await m.locator('.q-item', { hasText: 'Edit' }).first().click({ force: true }).catch(() => {}); await p.waitForTimeout(1200);
o.blocked = { dialogAfterEdit: await p.locator('.q-dialog:visible').count(), menuOpen: await p.locator('.q-menu:visible').count() }; for (let i = 0; i < 6; i++) { await p.keyboard.press('ArrowDown'); await p.waitForTimeout(250); const f = await p.evaluate(() => (document.activeElement?.innerText || '').replace(/\s+/g, ' ').trim()); if (/Delete Credit Term/.test(f)) { o.blocked.focused = f; break; } }
await p.keyboard.press('Enter'); await p.waitForTimeout(1200); o.blocked.dialogAfterEnter = await p.locator('.q-dialog:visible').count(); o.blocked.menuOpenAfterEnter = await p.locator('.q-menu:visible').count(); o.blocked.pic = await s.shot('blocked-enter'); await p.keyboard.press('Escape');
o.I_ZZDay5 = await readMenu(s, c, 'ZZ Day 5', 'Inactive'); o.J_deactHeld1 = await deact('ZZ Held By 1'); o.J_Held1 = await readMenu(s, c, 'ZZ Held By 1', 'Inactive');
o.K_defDoR = await def('Due on Receipt'); o.K_DoR_default = await readMenu(s, c, 'Due on Receipt'); o.K_COD_notdefault = await readMenu(s, c, 'COD');
o.L_defNet20 = await def('Net 20'); o.L_Net20_default = await readMenu(s, c, 'Net 20');
o.M_defZZ365 = await def('ZZ Net 365'); o.M_ZZ365_default = await readMenu(s, c, 'ZZ Net 365');
o.back = await def('COD');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1));
const sh = (r) => r?.err || (r?.items || []).map((i) => i.divider ? '|--|' : `${i.text}[${i.icon}]${i.greyed ? '(grey)' : ''}${/rgb\(2[0-9]{2}, [0-9]{1,2}, [0-9]{1,2}\)/.test(i.color) ? '(red)' : ''}${i.tip ? ' tip="' + i.tip + '"' : ''}`).join(' ; ');
for (const [k, v] of Object.entries(o)) if (v && (v.items || v.err)) console.log(k, '=>', sh(v)); console.log('blocked', JSON.stringify(o.blocked)); await s.close(); process.exit(0);
