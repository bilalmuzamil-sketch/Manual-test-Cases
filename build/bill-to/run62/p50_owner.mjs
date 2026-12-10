// p50_owner.mjs — 10 Dec 2026, Bill To section 14 seeding: how does an asset change owner on qb1? (1) Edit Asset → Save unchanged: record the real
// vehicles/change body. (2) the "Preferred Contact" card's edit icon on the asset page: record its window (can another customer's contact be picked?).
// ZZ probe customers only (made here). Pictures + out.json in p50/.
import { session, customer, asset, contact } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const a = await session(); const t = Date.now() % 1e5; const A = await customer(a, 'ZZ BT owner p50 A ' + t); const B = await customer(a, 'ZZ BT owner p50 B ' + t); const as = await asset(a, A.id, 'ZZ p50 unit ' + t); await contact(a, B.id, 'Bcontact' + t);
const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p50', { recursive: true }); const o = { t, A: A.id, B: B.id, vehicle: as.vehicle_id }; const reqs = [];
p.on('request', (r) => { if (r.method() !== 'GET' && /sv12289api/.test(r.url())) reqs.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 1500) }); });
await u.s.go(`/customers/vehicle/${as.vehicle_id}/work-orders?companyId=${A.id}`); await p.waitForTimeout(5000);
await p.locator('main i, main button').filter({ hasText: /^edit_note$/ }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
await d.locator('button').filter({ hasText: /^\s*Save\s*$/ }).last().click(); await p.waitForTimeout(4000); o.editSave = [...reqs]; reqs.length = 0; for (let i = 0; i < 2; i++) await p.keyboard.press('Escape');
await u.s.go(`/customers/vehicle/${as.vehicle_id}/work-orders?companyId=${A.id}`); await p.waitForTimeout(5000);
const pc = p.locator('main .q-card, aside .q-card, main div').filter({ hasText: /Preferred Contact/ }).last(); const ic = p.locator('*').filter({ hasText: /^Preferred Contact$/ }).first();
const pens = p.locator('i, button').filter({ hasText: /^edit_note$/ }); o.pens = await pens.count(); await pens.nth(1).click().catch((e) => { o.penErr = String(e).slice(0, 100); }); await p.waitForTimeout(3000);
o.pcDialog = norm(await p.locator('.q-dialog:visible').last().innerText().catch(() => '')).slice(0, 900); await p.screenshot({ path: 'p50/1-preferred-contact.png' });
const sel = p.locator('.q-dialog:visible').last().locator('input').first(); if (await sel.count()) { await sel.click().catch(() => {}); await sel.fill('Bcontact').catch(() => {}); await p.waitForTimeout(2500); o.pcOpts = (await menuItems()).slice(0, 10); await p.screenshot({ path: 'p50/2-options.png' }); }
o.pcReqs = [...reqs]; fs.writeFileSync('p50/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); for (let i = 0; i < 3; i++) await p.keyboard.press('Escape'); await u.close?.(); process.exit(0);
