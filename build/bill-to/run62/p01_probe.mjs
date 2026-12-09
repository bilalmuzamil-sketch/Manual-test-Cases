// p01_probe.mjs — 9 Dec 2026, Bill To run 62: is the Bill To feature on qb1? Create two customers (API, same call as New Customer), open the branch's
// Edit Customer window, read the "Bill Invoices To" field, set it to the payer through the UI and record the request the app sends (field names for seeding).
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import { MV } from '../../credit-terms/run66/mvlib.mjs'; import fs from 'fs';
process.env.QAFILE = '/tmp/qa-cookies/qb1-full.json'; const OUT = new URL('./p01/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page; s.API = process.env.APIH || 'sv12289api.qa.shopview.com'; const m = MV(s); const o = { at: new Date().toISOString() };
o.ver = await p.evaluate(() => document.querySelector('meta[name=app-version]')?.content);
const T = Date.now().toString().slice(-5); const pay = await m.createCustomer(`ZZBT Probe Payer ${T}`, null, null); const br = await m.createCustomer(`ZZBT Probe Branch ${T}`, null, null); o.pay = pay; o.br = br;
const reqs = []; p.on('request', (r) => { if (/customers\/(change|create)|bill/i.test(r.url()) && r.method() !== 'GET') reqs.push([r.method(), r.url().replace(/^https:\/\/[^/]+/, ''), (r.postData() || '').slice(0, 1500)]); });
await s.go(`/customers/${br.id}`); await p.waitForTimeout(4000); o.card = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 700); await s.shot('branch-page');
const edit = p.locator('i').filter({ hasText: /^edit_note$/ }).first(); try { await edit.click({ timeout: 8000 }); await p.waitForTimeout(2500); } catch (e) { o.editErr = String(e).slice(0, 100); }
const dlg = p.locator('.q-dialog:visible').last(); o.dlgText = (await dlg.innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 900); await s.shot('edit-customer');
try { const f = dlg.locator('label').filter({ hasText: 'Bill Invoices To' }).first(); await f.click(); await p.waitForTimeout(1500); await p.keyboard.type(`ZZBT Probe Payer ${T}`, { delay: 30 }); await p.waitForTimeout(2500);
  o.opts = await p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()).slice(0, 10)); await s.shot('bill-to-options');
  await p.locator('.q-menu:visible .q-item').filter({ hasText: `ZZBT Probe Payer ${T}` }).first().click(); await p.waitForTimeout(1000);
  await dlg.getByRole('button', { name: /^save$/i }).click(); await p.waitForTimeout(4000); } catch (e) { o.setErr = String(e).slice(0, 200); }
o.reqs = reqs; o.after = (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 700); await s.shot('branch-after');
fs.writeFileSync(OUT + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o).slice(0, 4000)); await s.close(); process.exit(0);
