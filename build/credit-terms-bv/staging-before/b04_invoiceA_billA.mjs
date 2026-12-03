// Invoice A for customer A (today's date) and vendor invoice A for vendor A (received today). Reads term and due dates back.
import { start } from './lib.mjs';
import { woKit } from './wolib.mjs';
import fs from 'fs';
const OUT = 'b04'; const K = await start(OUT); const { r, page, T, dump, step, go, dlg, mclick, fld, pick, location } = K; const { makeWO, typeDate } = woKit(K);
const REC = JSON.parse(fs.readFileSync('records.json')); const save = () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1));
console.log('LOCATION', await location());
const today = new Date(); const mdY = `${String(today.getUTCMonth() + 1).padStart(2, '0')}/${String(today.getUTCDate()).padStart(2, '0')}/${today.getUTCFullYear()}`;
await step('invoiceA', async () => { if (REC.invoiceA?.invoiced) return; REC.invoiceA = await makeWO(REC.customerA.url, '250', mdY); save(); console.log('INVOICE A', JSON.stringify(REC.invoiceA)); });
await step('billA', async () => { if (REC.billA?.dueDate) return; await go('/parts/deliveries'); await page.waitForTimeout(2500); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill('ZZAUTO-CT121-A'); await page.waitForTimeout(3500);
  const vr = page.locator('main tbody tr').filter({ hasText: 'ZZAUTO-CT121-A' }).first(); const rowt = T(await vr.innerText()); console.log('VI ROW', rowt); const hdr = (await page.locator('main thead th').allInnerTexts()).map(T); console.log('VI HDR', JSON.stringify(hdr));
  await mclick(vr.locator('td').nth(1)); await page.waitForTimeout(3500); const t = T(await page.locator('body').innerText()); await dump('billA-page', true);
  REC.billA = { number: 'ZZAUTO-CT121-A', vendor: 'ZZAUTOTEST CT-R121 Vendor A', url: page.url(), listRow: rowt, invoiceDate: (t.match(/Invoice date (\w+ \d+, \d{4})/i) || [])[1], dueDate: (t.match(/Due date (\w+ \d+, \d{4})/i) || [])[1] }; save(); console.log('BILL A', JSON.stringify(REC.billA)); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
