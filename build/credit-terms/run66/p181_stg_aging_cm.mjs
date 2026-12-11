// p181_stg_aging_cm.mjs — 11 Dec 2026, 333969 follow-up: A/R Aging Detail and A/R Aging Collection on Staging filtered to the p180 customer (credit CM2-4789
// dated Oct 20, 2026, Net 30): open "Customer: All customers", type the name, pick it, read the credit memo's Due Date; also record the report's own data calls.
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./p181/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; const o = {}; const NAME = process.env.CUS || 'ZZ CT969 Cm 3424';
const calls = []; p.on('response', (r) => { if (/aging/i.test(r.url())) calls.push(r.url().replace(/^https:\/\/[^/]+/, '')); });
for (const rep of ['ar-aging-detail', 'ar-aging-collection']) { const r = (o[rep] = {});
  try { await p.goto(`https://${s.HOST}/reports/${rep}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000);
    await p.getByRole('button', { name: /Customer: All customers/ }).first().click(); await p.waitForTimeout(2000); r.picMenu = await s.shot(rep + '-menu');
    r.inputs = await p.locator('.q-menu:visible input, .q-dialog:visible input').evaluateAll((es) => es.map((e) => e.getAttribute('aria-label') || e.placeholder || e.type));
    const inp = p.locator('.q-menu:visible input, .q-dialog:visible input').first(); await inp.click(); await p.keyboard.type(NAME, { delay: 60 }); await p.waitForTimeout(5000);
    r.opts = (await p.locator('.q-menu:visible .q-item, .q-dialog:visible .q-item, [role="option"]').allInnerTexts().catch(() => [])).slice(0, 10); r.picTyped = await s.shot(rep + '-typed');
    const it = p.locator('.q-menu:visible').getByText(NAME, { exact: true }).first(); /* the option is a checkbox row, not a q-item */ r.found = await it.count(); if (r.found) { await it.click(); await p.waitForTimeout(1000); }
    await p.keyboard.press('Escape'); await p.waitForTimeout(8000); r.chip = await p.getByRole('button', { name: /Customer:/ }).first().innerText().catch(() => null);
    const ex = p.locator('button[aria-label^="Expand"]'); for (let i = 0; i < Math.min(await ex.count(), 5); i++) { await ex.nth(i).click().catch(() => {}); await p.waitForTimeout(1500); }
    r.rows = (await p.locator('main tbody tr').evaluateAll((trs) => trs.map((tr) => tr.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean))).slice(0, 15); r.pic = await s.shot(rep);
  } catch (e) { r.ERR = String(e).slice(0, 300); r.errPic = await s.shot(rep + '-err'); } }
o.calls = [...new Set(calls)].slice(0, 12); fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); await s.close(); console.log(JSON.stringify(o, null, 1).slice(0, 3500));
