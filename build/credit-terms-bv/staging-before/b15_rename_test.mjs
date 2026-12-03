// QA lead, 3 Dec 2026: name everything made after the QA branch code. Renames the staging records SV-11638 names -> Test-SV-11638 (QA lead: "Test-{{Branchcode}}") (only the name /
// invoice number changes) and reads each back.
import { start, A } from './lib.mjs';
import fs from 'fs';
const OUT = 'b15'; const K = await start(OUT); const { r, page, T, dump, step, go, dlg, mclick, fld } = K;
const REC = JSON.parse(fs.readFileSync('records.json')); const save = () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1));
const NEWN = { customerA: 'Test-SV-11638 Customer A', codCustomer: 'Test-SV-11638 COD Customer', prepaidCustomer: 'Test-SV-11638 Prepaid Customer' };
for (const [key, nn] of Object.entries(NEWN)) await step(key, async () => { if (REC[key].name === nn) return; await page.goto(REC[key].url); await page.waitForTimeout(3500);
  await mclick(page.locator('main button:visible, main i').filter({ hasText: /^edit_note$/ }).first()); await page.waitForTimeout(2500); const nm = fld(dlg(), /^Name/).locator('input'); console.log('OLD', await nm.inputValue());
  await nm.fill(nn); await dlg().locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(4000); await page.reload(); await page.waitForTimeout(3500);
  const ok = (await page.locator('main').innerText()).includes(nn); console.log('RENAMED', key, nn, ok); if (ok) { REC[key].name = nn; save(); } await dump(key + '-renamed', true); });
await step('vendor', async () => { const nn = 'Test-SV-11638 Vendor A'; if (REC.vendorA.name === nn) return; await page.goto(REC.vendorA.url); await page.waitForTimeout(3500);
  await mclick(page.locator('main button:visible, main i').filter({ hasText: /^(edit|edit_note)$/ }).first()); await page.waitForTimeout(2500); const nm = fld(dlg(), /^Name/).locator('input'); console.log('OLD', await nm.inputValue()); await nm.fill(nn);
  await page.locator('.q-dialog .q-btn').filter({ hasText: 'Save' }).last().click(); await page.waitForTimeout(4000); console.log('NOTIF', JSON.stringify(await page.locator('.q-notification').allInnerTexts()), 'dialogs', await page.locator('.q-dialog:visible').count());
  await page.reload(); await page.waitForTimeout(3500); const ok = (await page.locator('main').innerText()).includes(nn); console.log('RENAMED vendorA', ok); if (ok) { REC.vendorA.name = nn; save(); } await dump('vendorA-renamed', true); });
await step('bill', async () => { const nn = 'Test-SV11638-A'; if (REC.billA.number === nn) return; await page.goto(REC.billA.url); await page.waitForTimeout(4000);
  await page.locator('[aria-label="Edit Vendor Invoice"]:visible').first().click(); await page.waitForTimeout(1500); const f = fld(page.locator('body'), /Invoice Number/i).locator('input'); console.log('OLD', await f.inputValue());
  await f.fill(nn); await page.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(3500); await page.reload(); await page.waitForTimeout(3500);
  const t = T(await page.locator('body').innerText()); const ok = t.includes(nn); console.log('RENAMED bill', ok, '| due', (t.match(/Due date (\w+ \d+, \d{4})/) || [])[1]); if (ok) { REC.billA.number = nn; save(); } await dump('billA-renamed', true); });
await r.browser?.close?.(); process.exit(0);
