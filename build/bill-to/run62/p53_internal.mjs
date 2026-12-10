// p53_internal.mjs — 10 Dec 2026, Bill To section 15 setup: (1) Settings → Work Orders tab → "Internal Work Orders" on → "Save Settings" (text is lower-case
// in the DOM — match /i; p39 missed it) → "Which customers are your own company?" → "Do This Later". (2) flag a probe customer internal on screen
// (Edit Customer → Internal customer → Save) and record the customers/change body so seeds can repeat it. Pictures p53/.
import { ui } from './btui.mjs'; import { session, customer } from './btapi.mjs'; import fs from 'fs';
const a = await session(); const u = await ui(); const { p, norm, menuItems } = u; fs.mkdirSync('p53', { recursive: true }); const o = {}; let k = 0; const shot = async (t) => { k++; await p.screenshot({ path: `p53/${k}-${t}.png` }); };
const reqs = []; p.on('request', (r) => { if (r.method() !== 'GET' && /sv12289api/.test(r.url()) && !/recent-entities|collect/.test(r.url())) reqs.push({ url: r.url().replace(/https:\/\/[^/]+/, ''), body: (r.postData() || '').slice(0, 2500) }); });
try { await u.s.go('/administration/settings'); await p.waitForTimeout(4000); await p.locator('main').getByText(/^\s*Work Orders\s*$/).first().click(); await p.waitForTimeout(2500);
  const lab = p.locator('main').getByText(/Internal Work Orders/).first(); const tg = lab.locator('xpath=following::div[contains(@class,"q-toggle")][1]'); o.before = await tg.getAttribute('aria-checked');
  if (o.before !== 'true') { await tg.click(); await p.waitForTimeout(2000); }
  const sv = p.locator('button:visible').filter({ hasText: /^\s*Save settings\s*$/i }).first(); o.saveBtn = await sv.count(); if (o.saveBtn) { await sv.click(); await p.waitForTimeout(3500); }
  o.dialog = (await p.locator('.q-dialog:visible').allInnerTexts()).map(norm); await shot('after-save');
  const later = p.locator('.q-dialog:visible button').filter({ hasText: /Do This Later/i }).first(); if (await later.count()) { await later.click(); await p.waitForTimeout(2500); }
  o.toasts = (await p.locator('.q-notification').allInnerTexts()).map(norm); o.setting = (await a.call('/api/organizations/settings')).j?.data?.internalWorkOrders; await shot('saved');
  o.settingsReqs = reqs.splice(0);
  const t = Date.now() % 1e5; const c = await customer(a, 'ZZ BT internal probe ' + t); o.probe = c.id; await u.custPage(c.id);
  await p.locator('main .q-card').first().locator('i, button').filter({ hasText: /edit_note|edit/ }).first().click(); await p.waitForTimeout(3000); const d = p.locator('.q-dialog:visible').last();
  o.editText = norm(await d.innerText()).slice(0, 900); const ic = d.getByText(/Internal customer/i).first(); o.icCount = await ic.count(); await ic.click().catch(() => {}); await p.waitForTimeout(2000); o.afterTick = norm(await d.innerText()).slice(0, 900); await shot('internal-ticked');
  const cat = d.locator('label').filter({ hasText: /categor/i }).first(); if (await cat.count()) { await cat.click(); await p.waitForTimeout(1500); o.catOpts = (await menuItems()).slice(0, 8); await p.locator('.q-menu:visible .q-item').first().click().catch(() => {}); await p.waitForTimeout(1000); }
  await d.locator('button').filter({ hasText: /^\s*Save\s*$/i }).last().click(); await p.waitForTimeout(4000); o.afterSave = (await p.locator('.q-dialog:visible').allInnerTexts()).map(norm); await shot('saved-customer');
  o.custReqs = reqs.splice(0);
} catch (e) { o.ERR = String(e).slice(0, 300); await shot('error'); }
fs.writeFileSync('p53/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 5000)); await u.close?.(); process.exit(0);
