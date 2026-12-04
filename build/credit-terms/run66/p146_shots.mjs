// p146_shots.mjs — 4 Dec 2026, run 66: fresh QA screenshots (with element boxes for the annotations) for the results passed on the source / the production ruling:
// New Customer closed field (default term, name only) and the opened list (Default tag inside); a name-only customer's card (no Credit term line) and its Edit Customer
// (term and limit saved). Viewport 1440x900, scale 1.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p146/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {}; const T = String(Date.now() % 10000).padStart(4, '0');
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)].join(',') : null; };
const shot = async (n) => { const f = OUT + n + '.png'; await p.screenshot({ path: f }); return f; };
try {
  await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.getByRole('button', { name: /New Customer/i }).first().click(); await p.waitForTimeout(4000);
  const D = p.locator('.q-dialog:visible').last(); const ctf = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /^\s*Credit Terms/ }) }).first();
  o.closed = { text: (await ctf.innerText()).replace(/\s+/g, ' '), box: await box(ctf), limitBox: await box(D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Limit/ }) }).first()) }; o.closed.pic = await shot('01-new-customer-closed');
  await ctf.click(); await p.waitForTimeout(1500); const it = p.locator('.q-menu:visible .q-item').filter({ hasText: /Default/ }).first(); o.list = { text: (await it.innerText().catch(() => '')).replace(/\s+/g, ' '), box: await box(it) }; o.list.pic = await shot('02-new-customer-list'); await p.keyboard.press('Escape'); await p.waitForTimeout(500);
  const nm = 'ZZ CT NameOnly ' + T; await D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Name/ }) }).first().locator('input').fill(nm);
  await D.locator('button').filter({ hasText: /^\s*Save\s*$/ }).last().click(); await p.waitForTimeout(5000); for (let i = 0; i < 3 && (await p.locator('.q-dialog:visible').count()); i++) { await p.keyboard.press('Escape'); await p.waitForTimeout(800); }
  const l = await m.call('/api/customers?search=' + encodeURIComponent(nm), null, 'GET'); const id = JSON.stringify(l.j).match(/"(?:company_)?id":"([0-9a-f-]{36})"/)?.[1]; o.id = !!id;
  await p.goto(`https://${s.HOST}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); const card = p.locator('main .q-card, main [class*=card]').first(); o.card = { text: (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 200), box: await box(card), nameBox: await box(p.locator('main').getByText(nm).first()) }; o.card.pic = await shot('03-card-name-only');
  await p.locator('main').getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(3500); const E = p.locator('.q-dialog:visible').last(); const et = E.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Terms/ }) }).first(); const el = E.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Limit/ }) }).first();
  o.edit = { term: (await et.innerText()).replace(/\s+/g, ' '), termBox: await box(et), limit: (await el.innerText()).replace(/\s+/g, ' '), limitVal: await el.locator('input').inputValue().catch(() => null), limitBox: await box(el) }; o.edit.pic = await shot('04-edit-name-only');
  const v = await m.call('/api/customers/view/' + id, null, 'GET'); o.stored = { term: v.j?.data?.company?.credit_term, limit: v.j?.data?.company?.credit_limit };
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 3000)); await s.close(); process.exit(0);
