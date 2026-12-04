// p14_newcust2.mjs — 4 Dec 2026, run 66 S5 follow-up: term B (day 5, active) for 333881; full Credit Terms list to the end; 333882 COD lock; read customer 885's page.
import { qaStart } from './qalib.mjs'; import { CT } from './ctlib.mjs'; import fs from 'fs';
const OUT = new URL('./p14/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; const c = CT(s); const o = {};
const NAME885 = process.env.N885;
o.mkB = await c.create('ZZ B Day 5', 'day', 5); await c.open(); o.active = await c.names();
await c.open('Inactive'); o.inactive = await c.names();
const openNC = async () => { await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(4000); await p.getByRole('button', { name: /New Customer/i }).first().click(); await p.waitForTimeout(4000); return p.locator('.q-dialog:visible').last(); };
const field = (d, label) => d.locator(`.q-field:has(.q-field__label:text-is("${label}"))`).first();
const readF = async (d) => { const ct = field(d, 'Credit Terms'), cl = field(d, 'Credit Limit'); return { ct: (await ct.innerText()).replace(/\s+/g, ' ').trim(), cl: await cl.locator('input').inputValue(), clDisabled: await cl.evaluate((e) => /disabled/.test(e.className) || !!e.querySelector('input:disabled')) }; };
const wheel = async (dy, n = 1) => { const m = p.locator('.q-menu:visible').last(); const b = await m.boundingBox(); if (!b) return; await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2); for (let i = 0; i < n; i++) { await p.mouse.wheel(0, dy); await p.waitForTimeout(250); } await p.waitForTimeout(400); };
const items = () => p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
const toTop = async () => { for (let i = 0; i < 30; i++) { await wheel(-600, 3); const it = await items(); if (it[0] && /^COD/.test(it[0])) return true; } return false; };
const choose = async (d, name) => { await field(d, 'Credit Terms').click(); await p.waitForTimeout(1200); await toTop(); const re = new RegExp('^\\s*' + name.replace(/ /g, '\\s+') + '(\\s+Default)?\\s*$');
  for (let i = 0; i < 60; i++) { const it = p.locator('.q-menu:visible .q-item').filter({ hasText: re }).first(); if (await it.count()) { await it.scrollIntoViewIfNeeded(); await it.click(); await p.waitForTimeout(900); return true; } await wheel(150); } await p.keyboard.press('Escape'); return false; };
const typeLimit = async (d, v) => { const i = field(d, 'Credit Limit').locator('input'); await i.click(); await i.fill(String(v)); await p.waitForTimeout(500); return i.inputValue(); };
// 333881 full list
let d = await openNC(); o.f0 = await readF(d); await field(d, 'Credit Terms').click(); await p.waitForTimeout(1500); o.top = await toTop(); o.picTop = await s.shot('dropdown-top');
const seen = []; let still = 0; for (let i = 0; i < 120 && still < 8; i++) { const n0 = seen.length; for (const t of await items()) if (!seen.includes(t)) seen.push(t); still = seen.length === n0 ? still + 1 : 0; await wheel(150); }
o.options = seen; o.picBottom = await s.shot('dropdown-bottom'); await p.keyboard.press('Escape'); await p.waitForTimeout(800);
// 333882
o.ch882a = await choose(d, 'Net 30'); o.v882 = await typeLimit(d, 500); o.f882a = await readF(d); o.pic882a = await s.shot('limit-500');
o.ch882 = await choose(d, 'COD'); o.f882 = await readF(d); await field(d, 'Credit Limit').hover(); await p.waitForTimeout(1200); o.tip882 = await p.locator('.q-tooltip:visible').last().innerText().catch(() => ''); o.pic882 = await s.shot('cod-locks-limit-hover');
await p.keyboard.press('Escape'); await p.waitForTimeout(800);
// 333885 read customer page
if (NAME885) { await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3500); await p.getByRole('button', { name: /^Search$/ }).first().click().catch(() => p.getByText('Search', { exact: true }).first().click()); await p.waitForTimeout(1200);
  const inp = p.locator('input:visible').filter({ hasNot: p.locator('[readonly]') }); await p.keyboard.type(NAME885.slice(0, 26)); await p.waitForTimeout(3000); o.searchPic = await s.shot('customer-search');
  await p.getByText(NAME885).first().click(); await p.waitForTimeout(5000); o.custUrl = p.url();
  const txt = (await p.locator('main, .q-page').first().innerText()).split('\n').map((x) => x.trim()).filter(Boolean); o.card = txt.filter((x, i, a) => /credit/i.test(x) || /credit/i.test(a[i - 1] || '')).slice(0, 16); o.pic885 = await s.shot('customer-page-885'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 7000)); await s.close(); process.exit(0);
