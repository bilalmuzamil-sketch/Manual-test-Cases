// s01_releaseday.mjs — 7 Dec 2026, run 66 on STAGING, read-only first: 333963 (Active tab = exactly the 12 standard terms, count 12; Inactive "No inactive terms", 0),
// 333993 (page menu > Audit Log empty: "No history here. Yet."), 333961 steps 1-5 (COD carries Default; no "Default changed" log row; New Customer prefilled with COD).
// Nothing is saved here; 333961's last steps (save a customer) run after these reads are captured.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s01/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = { utc: new Date().toISOString(), signedIn: s.signedIn, where: s.where };
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)] : null; };
try {
  o.header = (await p.locator('header').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(-70);
  const api = await s.call('/api/organizations/finance/credit-terms', null, 'GET'); const terms = api.j?.data?.credit_terms || []; o.api = { n: terms.length, list: terms.map((t) => [t.name, t.kind, t.is_active ?? t.active, t.is_default ?? t.default]).slice(0, 20), keys: Object.keys(api.j?.data || {}) };
  await p.goto(`https://${s.HOST}/administration/credit-terms`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
  o.tabs = (await p.locator('main [role=tab]').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim());
  o.rows = await p.evaluate(() => [...document.querySelectorAll('main tbody tr')].map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()));
  o.tableBox = await box(p.locator('main table').first()); o.pic1 = await s.shot('active');
  await p.locator('main [role=tab]', { hasText: 'Inactive' }).first().click(); await p.waitForTimeout(3000); o.inactive = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 300); o.pic2 = await s.shot('inactive');
  await p.locator('main [role=tab]', { hasText: 'Active' }).first().click(); await p.waitForTimeout(2000);
  const pm = p.locator('main button').filter({ hasText: /^\s*(more_horiz|more_vert)\s*$/ }).first(); await pm.click(); await p.waitForTimeout(1200); o.pageMenu = (await p.locator('.q-menu:visible .q-item').allInnerTexts()).map((x) => x.replace(/\s+/g, ' ').trim()); o.pic3 = await s.shot('page-menu');
  await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Audit Log' }).first().click(); await p.waitForTimeout(5000); o.logUrl = p.url().replace(/^https:\/\/[^/]+/, ''); o.log = (await p.locator('main, .q-dialog:visible').last().innerText()).replace(/\s+/g, ' ').slice(0, 500); o.logRows = await p.locator('main tbody tr, .q-dialog:visible tbody tr').count(); o.pic4 = await s.shot('audit-log'); await p.keyboard.press('Escape');
  await p.goto(`https://${s.HOST}/customers`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.getByRole('button', { name: /New Customer/i }).first().click(); await p.waitForTimeout(4000); const D = p.locator('.q-dialog:visible').last();
  const tf = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /^\s*Credit Terms/ }) }).first(); const lf = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Limit/ }) }).first();
  o.newCust = { term: (await tf.innerText().catch(() => 'no field')).replace(/\s+/g, ' '), termBox: await box(tf), limit: await lf.locator('input').inputValue().catch(() => null), limitBox: await box(lf) }; o.pic5 = await s.shot('new-customer'); await p.keyboard.press('Escape');
} catch (e) { o.ERR = String(e).slice(0, 300); o.errPic = await s.shot('error'); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 5000)); await s.close(); process.exit(0);
