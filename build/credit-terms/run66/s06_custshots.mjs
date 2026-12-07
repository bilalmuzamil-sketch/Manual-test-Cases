// s06_custshots.mjs — 7 Dec 2026, run 66 on STAGING: on-screen evidence for 334091 / 334092 WITHOUT saving anything. Edit Customer of "Test-SV-11638 Customer A" is
// opened and closed with Escape (its card shows no Credit term line: no address). "Test-SV-11638 COD Customer" is NOT opened in Edit Customer (S5-R9: that would show
// $0.00 and a save would store $0, destroying the release-day record); its limit is read from A/R Aging Collection / Over Credit screens if any shows it, else from the record.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s06/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {};
const box = async (loc) => { const b = await loc.boundingBox().catch(() => null); return b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)] : null; };
try {
  await p.goto(`https://${s.HOST}/customers/77a8cbe0-120c-40e0-86e3-887ea791ffc3`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.locator('main').getByText('edit_note', { exact: true }).first().click(); await p.waitForTimeout(4000);
  const D = p.locator('.q-dialog:visible').last(); const tf = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Terms/ }) }).first(); const lf = D.locator('.q-field').filter({ has: p.locator('.q-field__label', { hasText: /Credit Limit/ }) }).first();
  o.custA = { term: (await tf.innerText()).replace(/\s+/g, ' '), termBox: await box(tf), limit: await lf.locator('input').inputValue(), limitBox: await box(lf) }; o.custA.pic = OUT + '01-custA-edit.png'; await p.screenshot({ path: o.custA.pic });
  await D.locator('button').filter({ hasText: /close/ }).first().click().catch(() => p.keyboard.press('Escape')); await p.waitForTimeout(1500); o.custAClosedWithoutSave = !(await p.locator('.q-dialog:visible').count());
  await p.goto(`https://${s.HOST}/reports/ar-aging-collection`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); o.arHeads = (await p.locator('main thead th').allInnerTexts()).map((x) => x.trim()).filter(Boolean); o.arPic = OUT + '02-ar-collection.png'; await p.screenshot({ path: o.arPic });
  const v = await s.call('/api/customers/view/f0cc7ed2-85ee-4fc0-bb7a-058b6ff7fc17', null, 'GET'); o.cod = { term: v.j?.data?.company?.credit_term, limit: v.j?.data?.company?.credit_limit, updated: v.j?.data?.company?.updated_at };
} catch (e) { o.ERR = String(e).slice(0, 300); }
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 2500)); await s.close(); process.exit(0);
