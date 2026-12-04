// p130_hub.mjs — 4 Dec 2026, run 66 Staging re-check. p129 showed that a user on the organization's "Admin/Accounting" role gets the AccountingHub menu on the QA
// site (the Dashboard itself says "Unable to load accounting data"). Here: Tech on Admin/Accounting walks every AccountingHub left-menu page and records whether it
// loads or errors (Customers: a status?; Invoices: re-date?; Bills: export?; Settings: Payment Terms?), plus Reports > export. Tech is put back on Technician.
import { qaStart } from './qalib.mjs'; import { RL } from './rolelib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p130/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const rl = RL(s); const o = {};
const pick = async (email, name) => { const d = await rl.openStaff(email); const f = d.locator('.q-field:has(.q-field__label:text-is("Role"))').first(); await f.click(); await p.waitForTimeout(1500);
  const re = new RegExp('^\\s*(check\\s*)?' + name.replace(/[/]/g, '\\/') + '\\s*$'); let opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first();
  for (let k = 0; k < 20 && !(await opt.count()); k++) { const b = await p.locator('.q-menu:visible').last().boundingBox(); if (!b) break; await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); await p.mouse.wheel(0, 250); await p.waitForTimeout(250); opt = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); }
  const found = await opt.count(); if (found) { await opt.click(); await p.waitForTimeout(800); await d.locator('button').filter({ hasText: /Save/ }).last().click(); await p.waitForTimeout(3500); } else await p.keyboard.press('Escape');
  await p.goto(`https://${s.HOST}/administration/staff?search=${encodeURIComponent(email)}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); return { found, row: (await p.locator('main tbody tr', { hasText: email }).first().innerText()).replace(/\s+/g, ' ') }; };
try {
  o.assign = await pick('tech@shopview.com', 'Admin/Accounting');
  process.env.QL = 'Tech'; const t = await qaStart(OUT + 'tech'); const tp = t.page; const errs = []; tp.on('response', (r) => { if (r.url().includes('api.qa') && r.status() >= 400) errs.push(r.status() + ' ' + r.url().replace(/^https:\/\/[^/]+/, '').replace(/[0-9a-f-]{36}/g, '<id>').slice(0, 90)); });
  try {
    await tp.goto(`https://${t.HOST}/accounting`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(7000);
    o.acctUrl = tp.url().replace(/^https:\/\/[^/]+/, ''); await t.shot('hub-start'); o.dom = await tp.evaluate(() => [...document.querySelectorAll('*')].filter((e) => e.children.length < 3 && /^\s*(Bills|Credit memos)\s*$/.test(e.innerText || '')).slice(0, 4).map((e) => { const a = e.closest('a,[role=link],[role=button],.q-item,li'); return [e.tagName, e.className, a ? a.tagName + '.' + a.className + ' ' + (a.getAttribute('href') || '') : '-']; }));
    const links = await tp.evaluate(() => [...document.querySelectorAll('a.accounting-nav-item')].map((a) => [a.innerText.replace(/\s+/g, ' ').replace(/^[a-z_]+ /, '').trim(), a.getAttribute('href')])); o.links = links; o.pages = {};
    for (const [nm, href] of links) { if (href === '/accounting') continue; errs.length = 0; await tp.goto(`https://${t.HOST}${href}`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(5500);
      const txt = (await tp.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' '); const toast = (await tp.locator('.q-notification').allInnerTexts().catch(() => [])).join(' | ').replace(/\s+/g, ' ');
      o.pages[nm] = { href, err: /Unable to load|unavailable|Oooops/i.test(txt + toast), text: txt.slice(0, 200), api: [...new Set(errs)].slice(0, 3) }; await t.shot('hub-' + nm.replace(/\W+/g, '')); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); }
    errs.length = 0; await tp.goto(`https://${t.HOST}/reports`, { waitUntil: 'domcontentloaded' }); await tp.waitForTimeout(5000); o.reports = (await tp.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ').match(/.{0,60}(Export|Vendor Bill).{0,60}/g)?.slice(0, 5) || 'no Export / Vendor Bill text'; await t.shot('reports');
  } finally { await t.close(); process.env.QL = 'Admin'; }
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
try { o.back = await pick('tech@shopview.com', 'Technician'); } catch (e) { o.backErr = String(e).slice(0, 160); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
