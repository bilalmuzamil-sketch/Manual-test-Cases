// q25_qbterm.mjs — 7 Dec 2026, run 66 333927 precondition: in sandbox STAGING Canada (WHICH=stgcanada) create a term NAME as a standard term due in DAYS days
// (Settings > All lists > Terms > New), then read it back. QA lead: "CRUD anything QB". Pictures in qb/q25-<TAG>/.
import { qbStart } from './qblib.mjs'; import fs from 'fs';
const NAME = process.env.NAME, DAYS = process.env.DAYS || '20', TAG = process.env.TAG || 'x'; const OUT = new URL(`./qb/q25-${TAG}/`, import.meta.url).pathname; const q = await qbStart(OUT, process.env.WHICH || 'stgcanada'); const p = q.page; const o = { NAME, DAYS };
const H = 'https://sandbox.qbo.intuit.com';
try { await p.goto(`${H}/app/terms`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(14000); const ck = p.getByRole('button', { name: 'I Understand' }); if (await ck.count()) await ck.click().catch(() => {});
  await p.getByRole('button', { name: /^New$/ }).first().click(); await p.waitForTimeout(5000); o.form1 = (await q.text()).slice(-900); o.pic1 = await q.shot('new-term-form');
  o.inputs = await p.evaluate(() => [...document.querySelectorAll('input')].filter((e) => e.offsetParent).map((e) => [e.type, e.name, e.id, e.getAttribute('aria-label'), e.placeholder, (e.closest('label')?.innerText || '').slice(0, 60)]));
  const nm = p.locator('input[name="displayName"]').first(); await nm.fill(NAME);
  await p.locator('input[type=radio]').first().check({ force: true }).catch(() => {});
  const days = p.locator('input[name="dueDays"]').first(); o.daysField = await days.count(); if (o.daysField) { await days.fill(''); await days.fill(DAYS); }
  o.pic2 = await q.shot('filled'); await p.getByRole('button', { name: /^Save$/ }).first().click(); await p.waitForTimeout(8000); o.pic3 = await q.shot('saved');
  await p.goto(`${H}/app/terms`, { waitUntil: 'domcontentloaded', timeout: 90000 }); await p.waitForTimeout(12000); o.terms = await p.evaluate(() => [...document.querySelectorAll('tr, [role=row]')].map((r) => r.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean)); o.pic4 = await q.shot('terms-after');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await q.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await q.close(); process.exit(0);
