// p147_897.mjs — 4 Dec 2026, run 66 333897: fresh Edit Customer screenshot (with field boxes) of "ZZ CT 897 Cust 0182", the customer the no-AP/AR user made; stored values read back.
import { qaStart } from './qalib.mjs'; import { MV } from './mvlib.mjs'; import fs from 'fs';
process.env.TZID = 'America/Edmonton';
const OUT = new URL('./p147/', import.meta.url).pathname; fs.mkdirSync(OUT, { recursive: true }); const s = await qaStart(OUT); const p = s.page; const m = MV(s); const o = {}; const nm = 'ZZ CT 897 Cust 0182';
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)].join(',') : null; };
try { await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000);
  const l = await m.call('/api/customers?search=' + encodeURIComponent(nm), null, 'GET'); const id = JSON.stringify(l.j).match(/"(?:company_)?id":"([0-9a-f-]{36})"/)?.[1]; o.id = !!id; o.cid = id;
  const v = await m.call('/api/customers/view/' + id, null, 'GET'); o.stored = { name: v.j?.data?.company?.name, term: v.j?.data?.company?.credit_term, limit: v.j?.data?.company?.credit_limit };
  await p.goto(`https://${s.HOST}/customers/${id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.locator('main').getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(3500); const E = p.locator('.q-dialog:visible').last();
  const et = E.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Terms/ }) }).first(); const el = E.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Limit/ }) }).first();
  o.term = { t: (await et.innerText()).replace(/\s+/g, ' '), box: await box(et) }; o.limit = { t: (await el.innerText()).replace(/\s+/g, ' '), v: await el.locator('input').inputValue(), box: await box(el) }; await p.screenshot({ path: OUT + '01-edit.png' }); o.pic = OUT + '01-edit.png';
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o)); await s.close(); process.exit(0);
