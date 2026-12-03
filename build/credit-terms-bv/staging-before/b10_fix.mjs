// (1) Invoice work order 73365d3a with Invoice Date Oct 5, 2026; (2) reverse INV-S2-43181 (made with today's date by mistake);
// (3) delete the empty work order be5f6b78 (no lines; left by a stalled run). All on ZZAUTOTEST CT-R121 Prepaid Customer.
import { start, A } from './lib.mjs';
import fs from 'fs';
const OUT = 'b10'; const K = await start(OUT); const { r, page, T, dump, step, fld, mclick, dlg } = K;
const REC = JSON.parse(fs.readFileSync('records.json')); const save = () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1));
const fin = async id => { await page.goto(A + '/workorders/' + id + '/finance'); await page.waitForTimeout(5000); };
const read = async () => { const t = T(await page.locator('main').innerText()); return { invoice: (t.match(/Invoice: (\S+)/) || [])[1], invoiceDate: (t.match(/Invoice Date: (\w+ \d+, \d{4})/) || [])[1], dueDate: (t.match(/Due date: (\w+ \d+, \d{4})/) || [])[1], terms: (t.match(/Authorizer (\S+) (.+?) (\w{3} \d+, \d{4})/) || [])[2], hasCreate: /Create Invoice/.test(t), hasNewPayment: /New Payment/.test(t) }; };
await step('oct5', async () => { if (REC.prepaidInvoice?.invoiceDate === 'Oct 5, 2026') return; await fin('73365d3a-210e-47c3-bad3-b46a7e7db10d');
  const inp = fld(page.locator('body'), /Invoice Date/i).locator('input'); await inp.click({ clickCount: 3 }); await page.keyboard.press('Control+a'); await page.keyboard.type('10/05/2026', { delay: 80 }); await page.keyboard.press('Enter'); await page.waitForTimeout(1200);
  await page.locator('main').getByText('Customer PO').first().click().catch(() => {}); await page.waitForTimeout(2500); console.log('PREVIEW', JSON.stringify(await read()));
  if ((await read()).invoiceDate !== 'Oct 5, 2026') throw new Error('date did not take'); await mclick(page.locator('button').filter({ hasText: /Create invoice/i }).first()); await page.waitForTimeout(5000); await page.reload(); await page.waitForTimeout(5000);
  const v = await read(); console.log('OCT5 INVOICE', JSON.stringify(v)); await dump('oct5-invoice', true); REC.prepaidInvoice = { url: A + '/workorders/73365d3a-210e-47c3-bad3-b46a7e7db10d/finance', workOrder: 'S2-43182', ...v }; save(); });
await step('reverse', async () => { await fin('e79c57f9-2725-4cca-badf-8ebd34de8871'); const before = await read(); console.log('43181 BEFORE', JSON.stringify(before)); if (!before.hasNewPayment) { console.log('already reversed'); return; }
  await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).nth(1).click(); await page.waitForTimeout(900); console.log('MENU', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T)));
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Reverse\s*$/ }).first().click(); await page.waitForTimeout(1500); console.log('WARN', JSON.stringify(T(await dlg().innerText())));
  await dlg().locator('button').filter({ hasText: /^\s*Reverse\s*$/i }).first().click(); await page.waitForTimeout(5000); await page.reload(); await page.waitForTimeout(5000); console.log('43181 AFTER', JSON.stringify(await read())); await dump('reversed', true); REC.reversedExtra = { workOrder: 'S2-43181', note: 'invoiced with today by mistake, then reversed' }; save(); });
await step('delete-empty', async () => { await page.goto(A + '/workorders/be5f6b78-f145-468d-88d0-c910c12c0a84/lines'); await page.waitForTimeout(5000); const t = T(await page.locator('main').innerText()); console.log('EMPTY WO', JSON.stringify(t.slice(0, 200)));
  if (!/Lines \(0\)|Lines$|Lines /.test(t)) console.log('lines check', (t.match(/Lines \(\d+\)/) || [])[0]); if (/Lines \([1-9]/.test(t)) { console.log('has lines; not deleting'); return; }
  await page.locator('main button:visible').filter({ hasText: /^more_vert$/ }).first().click(); await page.waitForTimeout(900); console.log('WOMENU', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T)));
  await page.locator('.q-menu:visible .q-item').filter({ hasText: /Delete Work Order/ }).first().click(); await page.waitForTimeout(1500); console.log('DEL DLG', JSON.stringify(T(await dlg().innerText())));
  await dlg().locator('button').filter({ hasText: /^\s*(Delete|Delete Work Order|Yes|Confirm)\s*$/i }).last().click(); await page.waitForTimeout(4000); console.log('AFTER DELETE URL', page.url()); REC.deletedEmptyWO = 'be5f6b78 (no lines)'; save(); });
await r.browser?.close?.(); process.exit(0);
