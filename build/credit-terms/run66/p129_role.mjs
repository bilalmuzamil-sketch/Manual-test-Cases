// p129_role.mjs — 4 Dec 2026, run 66 Staging re-check: give Tech the custom role "ZZ CT Accounting" (p128 could not find it in the Role list by scrolling),
// by typing into the Role field to filter; dump what the list shows. Then Tech opens /accounting and the accounting settings; Tech is put back on Technician.
import { qaStart } from './qalib.mjs'; import { RL } from './rolelib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p129/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const rl = RL(s); const o = {};
const nm = process.env.ROLE || 'Admin/Accounting'; /* p128's 'ZZ CT Accounting' never appeared in the Role list; the organization already has 'Admin/Accounting' */
const pick = async (email, name) => { const d = await rl.openStaff(email); /* the row itself opens "Manage staff enrollments"; the pencil at the row's end opens Edit Staff Member */
  const f = d.locator('.q-field:has(.q-field__label:text-is("Role"))').first(); await f.click(); await p.waitForTimeout(1500);
  const all = []; for (let k = 0; k < 30; k++) { for (const t of await p.locator('.q-menu:visible .q-item').allInnerTexts()) { const x = t.replace(/\s+/g, ' ').trim(); if (!all.includes(x)) all.push(x); } const mm = p.locator('.q-menu:visible').last(); const b = await mm.boundingBox(); if (!b) break; await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.wheel(0, 250); await p.waitForTimeout(250); }
  const r = { options: all }; const inp = f.locator('input').first(); if (await inp.count() && !all.some((x) => x.includes(name))) { await inp.type(name.slice(0, 8), { delay: 60 }); await p.waitForTimeout(1500); r.filtered = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()); }
  const opt = p.locator('.q-menu:visible .q-item').filter({ hasText: new RegExp('^\\s*(check\\s*)?' + name.replace(/[/]/g, '\\/') + '\\s*$') }).first(); /* exact: 'Technician' also matches 'Parts Technician' */ r.found = await opt.count(); if (r.found) { await opt.click(); await p.waitForTimeout(800); const dl = p.locator('.q-dialog:visible'); if (await dl.count() > 1) { const ok = dl.last().locator('button').filter({ hasText: /^\s*(Confirm|Yes|OK|Continue|Change|Save)\s*$/ }).last(); if (await ok.count()) await ok.click(); await p.waitForTimeout(800); } }
  else await p.keyboard.press('Escape'); r.after = (await f.innerText()).replace(/\s+/g, ' '); r.pic = await s.shot('role-' + name.replace(/\W/g, ''));
  if (r.found) { await d.locator('button').filter({ hasText: /Save/ }).last().click(); await p.waitForTimeout(3500); }
  await p.goto(`https://${s.HOST}/administration/staff?search=${encodeURIComponent(email)}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); r.row = (await p.locator('main tbody tr', { hasText: email }).first().innerText()).replace(/\s+/g, ' '); return r; };
try {
  o.roles = await p.evaluate(async (h) => { for (const u of ['/api/roles', '/api/organizations/roles', '/api/roles/list']) { const r = await fetch(`https://${h}${u}`, { credentials: 'include', headers: { accept: 'application/json' } }); if (r.ok) { const t = await r.text(); return { u, has: t.includes('ZZ CT Accounting'), n: (t.match(/"name"/g) || []).length }; } } return 'none'; }, s.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'));
  o.assign = await pick('tech@shopview.com', nm);
  if (o.assign.found) { process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech'); const tp = t.page; try {
    o.nav = (await tp.locator('header, nav, aside').allInnerTexts()).join(' ').replace(/\s+/g, ' ').slice(0, 400);
    await tp.goto(`https://${t.HOST}/accounting`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(8000); o.acct = { url: tp.url().replace(/^https:\/\/[^/]+/, ''), text: (await tp.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 400) }; o.pic1 = await t.shot('accounting');
    o.acctApi = await tp.evaluate(async (h) => { const r = await fetch(`https://${h}/api/accounting/settings`, { credentials: 'include', headers: { accept: 'application/json' } }); return { s: r.status, t: (await r.text()).slice(0, 300) }; }, t.HOST.replace('.qa.shopview.com', 'api.qa.shopview.com'));
  } finally { await t.close(); process.env.QL = 'Admin'; } }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
try { o.back = await pick('tech@shopview.com', 'Technician'); } catch (e) { o.backErr = String(e).slice(0, 160); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3500)); await s.close(); process.exit(0);
