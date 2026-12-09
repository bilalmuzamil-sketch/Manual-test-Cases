// s70_871_proof.mjs — 9 Dec 2026, Rule 148: proof pictures for every claim of C723990 (run 66 item 333871), Staging, captured at 2x.
// Admin: the role "ZZ CT FinOnly" switches (Settings, Finance on; Customers Create & Edit off; View and Manage AP/AR Data off). Then as the person
// ZZAUTOTEST CT FinOnly (switch-user, own context): Settings > Credit Terms via the left menu; Net 30 "⋯" + hover Move Customers (steps 1-2); click it (3);
// Escape (4); term A "⋯" + hover (5-6). Every picture records the boxes to annotate. exit-switch-user in finally; renew the admin session afterwards (L0760).
import { stgStart } from './stglib.mjs'; import { RL, T } from './rolelib.mjs'; import fs from 'fs';
const OUT = new URL('./s70/', import.meta.url).pathname; process.env.DPR = '2'; const s = await stgStart(OUT); const p = s.page; const o = { at: new Date().toISOString(), shots: {} }; let switched = false;
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)] : null; };
try { o.build = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content || null);
  const r = RL(s); await r.editRole('ZZ CT FinOnly'); o.toggles = await r.readToggles({ settings: T.settings, finance: T.finance, appSettings: T.appSettings, ce: T.custCE, apar: T.apar });
  const tog = async (label) => { const L = await p.evaluate(() => [...document.querySelectorAll('[role=switch], [role=checkbox]')].map((t) => { let r = t; for (let k = 0; k < 4 && r.parentElement; k++) { r = r.parentElement; if (r.innerText.trim().length > 3) break; } return r.innerText.replace(/\s+/g, ' ').trim(); })); return L.findIndex((x) => label.test(x)); };
  for (const [k, re, sel] of [['roleSettings', /^Settings\b/, null], ['roleCustomers', null, T.custCE], ['roleApar', /^View and Manage AP\/AR Data/, null]]) {
    let loc; if (re) { const i = await tog(re); loc = p.locator('[role=switch], [role=checkbox]').nth(i); } else { loc = p.locator('main').getByText(sel.row, { exact: false }).first(); }
    await loc.scrollIntoViewIfNeeded().catch(() => {}); await p.evaluate(() => window.scrollBy(0, -200)); await p.waitForTimeout(600);
    const extra = {}; if (k === 'roleSettings') { const fi = await tog(/Finance\b/); extra.finance = await box(p.locator('[role=switch], [role=checkbox]').nth(fi)); extra.settings = await box(loc); }
    if (k === 'roleCustomers') { const row = p.locator('main *').filter({ hasText: sel.row }).last(); extra.row = await box(row); }
    if (k === 'roleApar') extra.apar = await box(loc);
    o.shots[k] = { pic: await s.shot(k), ...extra }; }
  const sw = await s.call('/api/switch-user', { user_id: 'b2854c38-f499-4eee-80e1-f3a10039b072' }); o.switch = sw.status; if (sw.status >= 300) throw new Error('switch ' + sw.status); switched = true;
  const fe = (await s.call('/api/auth/me/fe-permissions', null, 'GET')).j?.data ?? null;
  const ctx = await p.context().browser().newContext({ storageState: await p.context().storageState(), viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, timezoneId: 'Asia/Karachi', ignoreHTTPSErrors: true });
  await ctx.route(/\/api\/(auth\/)?(login|logout|quick-login|iam\/logout)\b/i, (rt) => rt.abort());
  await ctx.addInitScript(([u, f, loc]) => { try { localStorage.setItem('user', JSON.stringify({ data: u })); if (f) localStorage.setItem('fe_permissions_wrapper', JSON.stringify(f)); localStorage.setItem('location', JSON.stringify(loc)); } catch {} }, [sw.j?.data ?? null, fe, s.where.id]);
  const q = await ctx.newPage(); q.setDefaultTimeout(20000); let n = 10; const shot = async (t) => { const f = `${OUT}/${++n}-${t}.png`; await q.mouse.move(5, 895).catch(() => {}); await q.screenshot({ path: f }); return f; };
  const shotKeep = async (t) => { const f = `${OUT}/${++n}-${t}.png`; await q.screenshot({ path: f }); return f; };
  await q.goto(`https://${s.HOST}/administration/settings`, { waitUntil: 'domcontentloaded' }); await q.waitForTimeout(5000);
  const link = q.locator('aside, nav, .q-drawer').getByText('Credit Terms', { exact: true }).first(); o.leftLink = await link.count(); if (o.leftLink) { await link.click(); } else { await q.getByText('Credit Terms', { exact: true }).first().click(); } await q.waitForTimeout(5000);
  o.shots.page = { url: q.url(), restricted: /Access restricted/.test(await q.locator('body').innerText()), link: await box(q.getByText('Credit Terms', { exact: true }).first()), title: await box(q.locator('main h1, main .text-h5, main').getByText('Credit Terms', { exact: true }).first()), avatar: await box(q.locator('header').getByText(/^[A-Z]{2}$/).last()) }; o.shots.page.pic = await shot('page');
  const rowBox = async (name) => box(q.locator('main tbody tr').filter({ has: q.locator('td', { hasText: new RegExp('^\\s*' + name + '\\s*$') }) }).first());
  const openMenu = async (name) => { const b = q.locator(`main button[aria-label="Actions for ${name}"]`).first(); await b.scrollIntoViewIfNeeded(); await b.click(); await q.waitForTimeout(1000); return q.locator('.q-menu').last(); };
  const item = (m, t) => m.locator('.q-item').filter({ hasText: t }).first();
  // steps 1-2
  let m = await openMenu('Net 30'); const mv = item(m, 'Move Customers'); await mv.hover(); await q.waitForTimeout(1200);
  o.shots.s12 = { row: await rowBox('Net 30'), move: await box(mv), makeDefault: await box(item(m, 'Make Default for New Customers')), deactivate: await box(item(m, 'Deactivate')), tip: await box(q.locator('.q-tooltip:visible, [role=tooltip]:visible').last()), tipText: (await q.locator('.q-tooltip:visible, [role=tooltip]:visible').last().innerText().catch(() => '')).trim(), moveGreyed: await mv.evaluate((e) => e.getAttribute('aria-disabled') === 'true' || /disabled/.test(e.className) || getComputedStyle(e).opacity < 0.8), mdGreyed: await item(m, 'Make Default for New Customers').evaluate((e) => /disabled/.test(e.className)), deGreyed: await item(m, 'Deactivate').evaluate((e) => /disabled/.test(e.className)) };
  o.shots.s12.pic = await shotKeep('step1-2-net30-hover');
  // step 3
  const before = q.url(); await mv.click({ force: true }); await q.waitForTimeout(2000); o.shots.s3 = { dialogs: await q.locator('.q-dialog:visible').count(), menuOpen: await q.locator('.q-menu:visible').count(), urlSame: q.url() === before, move: await box(mv) }; o.shots.s3.pic = await shot('step3-after-click');
  // step 4
  await q.keyboard.press('Escape'); await q.waitForTimeout(1200); o.shots.s4 = { menuOpen: await q.locator('.q-menu:visible').count(), menu: await box(q.locator('.q-menu:visible').last()) }; o.shots.s4.pic = await shot('step4-after-escape');
  await q.mouse.click(700, 120); await q.waitForTimeout(800); await q.keyboard.press('Escape');
  // steps 5-6 (term A = ZZ CT096 6143, 0 customers)
  const A = 'ZZ CT096 6143'; m = await openMenu(A); const mvA = item(m, 'Move Customers'); await mvA.hover(); await q.waitForTimeout(1200);
  o.shots.s56 = { row: await rowBox(A), rowText: (await q.locator('main tbody tr').filter({ hasText: A }).first().innerText()).replace(/\s+/g, ' '), move: await box(mvA), tip: await box(q.locator('.q-tooltip:visible, [role=tooltip]:visible').last()), tipText: (await q.locator('.q-tooltip:visible, [role=tooltip]:visible').last().innerText().catch(() => '')).trim(), moveGreyed: await mvA.evaluate((e) => e.getAttribute('aria-disabled') === 'true' || /disabled/.test(e.className) || getComputedStyle(e).opacity < 0.8) };
  o.shots.s56.pic = await shotKeep('step5-6-termA-hover');
  await ctx.close();
} catch (e) { o.ERR = String(e).slice(0, 300); try { o.errPic = await s.shot('error'); } catch {} }
finally { if (switched) o.exit = (await s.call('/api/exit-switch-user', {})).status; fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
