// p88_portal_contacts.mjs — 10 Dec 2026, Bill To portal tests on sv12289: open the shop's Customer Portal (Profile menu → Customer Portal, SSO) and read its
// Contacts page for our BT-S16 contacts: is "BT-S16-6 Solo Contact" there, invited or not, and which buttons a row offers. Pictures → p86/ (git-ignored). Read-only.
import { qaStart } from '../../credit-terms/run66/qalib.mjs';
process.env.QAFILE = '/tmp/qa-cookies/sv12289-full.json'; process.env.CK = 'sv_sso_session,PHPSESSID,cf_clearance';
const s = await qaStart('/tmp/claude-0/p86/'); const p = s.page; const o = {}; const norm = (t) => (t || '').replace(/\s+/g, ' ').trim();
await s.go('/workorders'); await p.waitForTimeout(8000); await p.locator('header .q-avatar, header [class*="avatar" i]').last().click(); await p.waitForTimeout(1500);
const [q] = await Promise.all([p.context().waitForEvent('page', { timeout: 20000 }), p.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/i }).first().click()]); await q.waitForTimeout(9000);
o.base = new URL(q.url()).origin; await q.getByRole('link', { name: /^Contacts$/ }).first().click().catch(async () => q.goto(o.base + '/contacts')); await q.waitForTimeout(6000);
o.inputs = await q.locator('input:visible').evaluateAll((es) => es.map((e) => ({ ph: e.placeholder, name: e.name, type: e.type })));
for (const u of ['/admin/contacts?search=BT-S16-6', '/admin/contacts?filter[search]=BT-S16-6', '/admin/contacts?q=BT-S16-6']) { await q.goto(o.base + u); await q.waitForTimeout(4000); const t = norm(await q.locator('body').innerText()); if (/BT-S16-6 Solo/.test(t)) { o.searchUrl = u; break; } }
o.rows = norm(await q.locator('body').innerText()).slice(0, 900);
const row = q.locator('tr').filter({ hasText: /BT-S16-6 Solo Contact/ }).first(); o.rowHtml = (await row.evaluate((e) => e.outerHTML).catch(() => '')).replace(/[\w.+-]+@shopview\.com/g, '<email>').slice(0, 3000);
const acts = row.locator('button, [role=button], a'); o.actCount = await acts.count(); if (o.actCount) { await acts.last().click().catch(() => {}); await q.waitForTimeout(2000); o.menu = norm(await q.locator('[role=menu], [data-radix-popper-content-wrapper], [role=dialog]').first().innerText().catch(() => '')).slice(0, 500); await q.screenshot({ path: 'p86/6-row-menu.png' }); }
const lp = await q.context().newPage(); await lp.goto(o.base + '/login'); await lp.waitForTimeout(5000); o.login = norm(await lp.locator('body').innerText()).slice(0, 600); await lp.screenshot({ path: 'p86/7-login.png' });
console.log(JSON.stringify(o, null, 1).replace(/[\w.+-]+@shopview\.com/g, '<email>')); await s.close?.(); process.exit(0);
