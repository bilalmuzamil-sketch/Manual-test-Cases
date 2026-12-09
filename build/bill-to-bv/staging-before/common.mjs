// Shared record helpers for the Bill To release-day "before" values (Rule 121/122), 9 Dec 2026.
import fs from 'fs';
export const P = 'Test-SV-12289 ';
// REC_FILE=records-xx.json lets a second script run beside another: it reads records.json (+ its own file) and writes ONLY the keys it changed to its own file.
export function recs() { const rd = f => fs.existsSync(f) ? JSON.parse(fs.readFileSync(f)) : {}; const own = process.env.REC_FILE;
  if (!own) { const REC = rd('records.json'); return { REC, save: () => fs.writeFileSync('records.json', JSON.stringify(REC, null, 1)) }; }
  const base = rd('records.json'); const REC = { ...base, ...rd(own) }; const snap = Object.fromEntries(Object.entries(base).map(([k, v]) => [k, JSON.stringify(v)]));
  return { REC, save: () => { const out = {}; for (const [k, v] of Object.entries(REC)) if (snap[k] !== JSON.stringify(v)) out[k] = v; fs.writeFileSync(own, JSON.stringify(out, null, 1)); } }; }
export function kit(K, REC, save) { const { page, T, go, dlg, mclick, fld, dump, okNotes } = K;
  const findCustomer = async name => { await go('/customers'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill(name); await page.waitForTimeout(3500);
    const hit = page.locator('main').getByText(name, { exact: true }).first(); if (!(await hit.count())) return null; await hit.click(); await page.waitForTimeout(3500); return page.url(); };
  const customer = async (key, name, phone) => { if (REC[key]?.url) return REC[key].url; let url = await findCustomer(name);
    if (!url) { await go('/customers'); await page.getByRole('button', { name: 'New Customer' }).first().click(); await page.waitForTimeout(2500);
      await fld(dlg(), /^Name/).locator('input').fill(name); if (phone) await fld(dlg(), /^Phone/).locator('input').fill(phone); await dlg().locator('button:visible', { hasText: /^Save$/ }).click(); await page.waitForTimeout(4000); url = await findCustomer(name); }
    if (!url) throw new Error('customer not found after save: ' + name); REC[key] = { name, url }; save(); console.log('CUSTOMER', key, name, url); return url; };
  const ensureAsset = async (cu, contactName, assetName) => { const base = cu.replace(/\/(work-orders|contacts|assets|invoices|payments).*$/, ''); await page.goto(base + '/work-orders'); await page.waitForTimeout(3000); let txt = T(await page.locator('main').innerText());
    if (/Contacts 0\b|Contacts\b(?! \()/.test(txt) && !/Contacts \([1-9]/.test(txt)) { await page.goto(base + '/contacts'); await page.waitForTimeout(3000); await page.locator('button:visible').filter({ hasText: 'New Contact' }).first().click(); await page.waitForTimeout(2000);
      await fld(dlg(), /First name/i).locator('input').fill('Test-SV-12289'); await fld(dlg(), /Last name/i).locator('input').fill(contactName || 'Contact'); await dlg().locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(3000); }
    await page.goto(base + '/work-orders'); await page.waitForTimeout(3000); txt = T(await page.locator('main').innerText()); if (/Assets \([1-9]/.test(txt)) return;
    await page.locator('main .q-tab', { hasText: /^\s*Assets/ }).first().click(); await page.waitForTimeout(2500); await mclick(page.locator('main button:visible', { hasText: 'New Asset' }).first()); await page.waitForTimeout(2500);
    const labels = await dlg().locator('.q-field__label').allTextContents(); console.log('ASSET LABELS', JSON.stringify(labels)); await fld(dlg(), /^Contact/).click(); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(600);
    await mclick(fld(dlg(), /^Make/)); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(800);
    { const vin = fld(dlg(), /^VIN/).locator('input').first(); if (await vin.count()) { await vin.fill('TSV12289' + String(Date.now()).slice(-9)); } const un = fld(dlg(), /^Unit/).locator('input').first(); if (await un.count() && assetName) await un.fill(assetName); }
    for (const l of labels.filter(x => /\*/.test(x) && !/Contact|Make/.test(x))) { const f = fld(dlg(), new RegExp('^' + l.replace(/[*()]/g, '.').trim())); const inp = f.locator('input'); if (await inp.count() && !(await inp.first().inputValue())) await inp.first().fill(/year/i.test(l) ? '2020' : (assetName || 'Test-SV12289 1')); }
    await dlg().locator('button:visible', { hasText: /^(Save|Save & Close|Create)$/ }).first().click(); await page.waitForTimeout(3500); };
  return { findCustomer, customer, ensureAsset };
}
// Pick every "Pick" part, Complete the line(s), finish the work order (VIN / story windows), open Finance; optionally invoice with a typed date.
export function woFlow(K) { const { page, T, dlg, mclick, fld, dump, okNotes } = K;
  const typeDate = async (inp, v) => { await inp.click(); await inp.press('Control+a'); await inp.type(v, { delay: 60 }); await page.keyboard.press('Enter'); await page.waitForTimeout(2500); };
  const newWO = async (cu, title, amount, approve = true) => { await page.goto(cu); await page.waitForTimeout(3000); await mclick(page.getByRole('button', { name: /New Work Order/ }).first()); await page.waitForTimeout(2500);
    await mclick(fld(dlg(), /^Asset/i)); await page.waitForTimeout(1200); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(600); await dlg().locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(4000); await okNotes();
    const wo = page.url(); if (!/workorders/.test(wo)) throw new Error('no work order made: ' + wo); const D = page.locator('.q-dialog:visible'); if (!(await D.filter({ hasText: 'New Line' }).count())) { await mclick(page.locator('main button:visible', { hasText: /^New Line$/ }).first()); await page.waitForTimeout(2000); }
    await fld(D, /^Title/i).locator('input').first().fill(title); await page.keyboard.press('Tab'); await page.waitForTimeout(600);
    if (amount) { await mclick(fld(D, /Labor rate/i)); await page.waitForTimeout(1000); await page.keyboard.type('Fixed', { delay: 60 }); await page.waitForTimeout(1500); await mclick(page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*\S*\s*Fixed Line Total\s*$/ }).first()); await page.waitForTimeout(1000); await fld(D, /^Fixed Line Total/i).locator('input').fill(amount); await page.keyboard.press('Tab'); }
    if (approve) { await mclick(D.getByText('Line Approved', { exact: true }).first()); await page.waitForTimeout(500); } { const bs = D.locator('button:visible'); const tx = (await bs.allInnerTexts()).map(T); await mclick(bs.nth(tx.indexOf('Save & Close'))); } await page.waitForTimeout(3500);
    return wo.replace(/\/(lines|finance|parts).*$/, '/lines'); };
  const addPart = async (pn, price) => { const tbl = page.locator('[data-test-id=table_work_order_lines]'); await mclick(tbl.locator('button:visible, i').filter({ hasText: /^more_vert$/ }).first()); await page.waitForTimeout(1200);
    await page.locator('.q-menu:visible .q-item').filter({ hasText: /^\s*Request part\s*$/ }).first().click(); await page.waitForTimeout(2500); const D = dlg();
    await mclick(D.locator('[data-test-id=select_part]')); await page.waitForTimeout(500); await page.keyboard.type(pn, { delay: 80 }); await page.waitForTimeout(3000); await page.locator('.q-menu:visible .q-item').filter({ hasText: pn }).filter({ hasText: 'Inventory' }).first().click(); await page.waitForTimeout(2500);
    const bq = D.locator('input[data-test-id^=input_bin_quantity_], [data-test-id^=input_bin_quantity_] input').first(); if (await bq.count()) { await bq.fill('1'); await page.keyboard.press('Tab'); await page.waitForTimeout(800); }
    const sp = D.locator('input[data-test-id=input_workorder_part_sell_price], [data-test-id=input_workorder_part_sell_price] input').first(); await sp.fill(price); await page.keyboard.press('Tab'); await page.waitForTimeout(800);
    await mclick(D.locator('[data-test-id=button_workorder_part_save]').first()); await page.waitForTimeout(4000); await okNotes(); };
  const pickAll = async () => { for (let i = 0; i < 6; i++) { const b = page.locator('main button:visible').filter({ hasText: /^\s*Pick\s*$/ }); if (!(await b.count())) break; await mclick(b.first()); await page.waitForTimeout(2500);
      if (await dlg().count()) { console.log('PICK DLG', T(await dlg().innerText()).slice(0, 300)); const ok = dlg().locator('button:visible').filter({ hasText: /^(Pick|Save|Confirm|Ok|Save & Close)$/ }); if (await ok.count()) await mclick(ok.last()); await page.waitForTimeout(2500); } } };
  const complete = async () => { await mclick(page.locator('main button:visible', { hasText: /^Complete$/ }).first()); await page.waitForTimeout(3000);
    for (let i = 0; i < 4 && await dlg().count(); i++) { console.log('FINISH DLG', T(await dlg().innerText()).slice(0, 200)); const v = fld(dlg(), /^VIN/); if (await v.count() && !(await v.locator('input').inputValue())) await v.locator('input').fill('TSV12289' + String(Date.now()).slice(-9));
      if (/already exists for another customer/.test(T(await dlg().innerText()))) { console.log('VIN WARNING', T(await dlg().innerText()).slice(0, 400), JSON.stringify((await dlg().locator('button:visible').allInnerTexts()).map(T))); await dump('vin-warning'); throw new Error('duplicate VIN warning - stopped'); } const ta = dlg().locator('textarea:visible'); for (let j = 0; j < await ta.count(); j++) if (!(await ta.nth(j).inputValue())) { await ta.nth(j).click(); await page.keyboard.type('Test-SV-12289 tech story for the release-day before values', { delay: 15 }); await page.keyboard.press('Tab'); await page.waitForTimeout(1200); }
      const fin = dlg().locator('button:visible', { hasText: /Finish Work Order/ }); if (await fin.count()) await mclick(fin.first()); else await mclick(dlg().locator('button:visible').filter({ hasNotText: /^(close|Cancel)$/ }).last()); await page.waitForTimeout(3500); } };
  const finance = async wo => { await page.goto(wo.replace(/\/(lines|parts).*$/, '/finance')); await page.waitForTimeout(4500); await okNotes(); return T(await page.locator('main').last().innerText()); };
  const isInvoiced = t => /New Payment/.test(t) && !/Create Invoice/.test(t);
  const invoice = async (wo, invoiceDate) => { let t = await finance(wo); if (isInvoiced(t)) return t;
    for (let a = 0; a < 3 && !isInvoiced(t); a++) { if (invoiceDate) await typeDate(fld(page.locator('main').last(), /Invoice Date/i).locator('input'), invoiceDate);
      await mclick(page.locator('main button:visible').filter({ hasText: /^\s*Create Invoice\s*$/i }).first()); await page.waitForTimeout(7000);
      if (await dlg().count()) { console.log('AFTER CREATE INVOICE DLG', T(await dlg().innerText()).slice(0, 300));
        const ta = dlg().locator('textarea:visible'); if (await ta.count()) { for (let j = 0; j < await ta.count(); j++) if (!(await ta.nth(j).inputValue())) { await ta.nth(j).click(); await page.keyboard.type('Test-SV-12289 tech story for the release-day before values', { delay: 15 }); await page.keyboard.press('Tab'); await page.waitForTimeout(1200); }
          const v = fld(dlg(), /^VIN/); if (await v.count() && !(await v.locator('input').inputValue())) await v.locator('input').fill('TSV12289' + String(Date.now()).slice(-9));
          const b = dlg().locator('button:visible').filter({ hasText: /^\s*(Create Invoice|Finish Work Order)\s*$/ }); if (await b.count()) { await mclick(b.last()); await page.waitForTimeout(7000); } } }
      await page.reload(); await page.waitForTimeout(6000); await okNotes(); t = T(await page.locator('main').last().innerText()); console.log('INVOICE ATTEMPT', a + 1, isInvoiced(t) ? 'invoiced' : 'NOT invoiced'); }
    if (!isInvoiced(t)) throw new Error('invoice not created: ' + wo); return t; };
  const readInv = t => ({ number: (t.match(/Work Order (\S+)/) || [])[1], invoice: (t.match(/Invoice: (\S+)/) || [])[1], invoiceDate: (t.match(/Invoice Date: (\w+ \d+, \d{4})/i) || [])[1], dueDate: (t.match(/Due date: (\w+ \d+, \d{4})/) || [])[1] });
  return { typeDate, newWO, addPart, pickAll, complete, finance, invoice, readInv, isInvoiced };
}
// Reports -> Export Reports -> Customer Invoice -> Custom range -> Export. Returns {file|empty|error, request url}.
export async function exportInvoices(K, start, end, saveTo) { const { page, T, dlg, mclick, fld, pick, go } = K; await go('/reports'); await page.waitForTimeout(2000);
  await mclick(page.locator('.nav-left-section').getByText('Export Reports').first()); await page.waitForTimeout(2000);
  await mclick(fld(dlg(), /Report Name/)); await page.waitForTimeout(800); await pick('Customer Invoice'); await mclick(fld(dlg(), /Date range/)); await page.waitForTimeout(800); await pick('Custom'); await page.waitForTimeout(800);
  for (const [re, v] of [[/^Start/, start], [/^End/, end]]) { const inp = fld(dlg(), re).locator('input'); await inp.click(); await inp.press('Control+a'); await inp.type(v, { delay: 50 }); await page.keyboard.press('Tab'); await page.waitForTimeout(600); }
  let reqUrl = null; const onReq = q => { if (/reporting\/export\/customer_invoice/.test(q.url())) reqUrl = q.url(); }; page.on('request', onReq);
  const dlP = page.waitForEvent('download', { timeout: 120000 }).catch(() => null); const rsP = page.waitForResponse(x => /reporting\/export\/customer_invoice/.test(x.url()), { timeout: 120000 }).catch(() => null); await mclick(dlg().locator('button:visible').filter({ hasText: /^\s*Export\s*$/ }).first());
  const rs = await rsP; let rows = null; if (rs) { try { const j = await rs.json(); rows = Array.isArray(j?.data) ? (j.data.join('').trim() ? j.data.join('').trim().split('\n').length - 1 : 0) : JSON.stringify(j).slice(0, 200); } catch (e) { rows = 'unreadable ' + rs.status(); } } await page.waitForTimeout(1500);
  const dl = rs && rows !== 0 ? await Promise.race([dlP, new Promise(res => setTimeout(() => res(null), 15000))]) : null; page.off('request', onReq); const toast = T((await page.locator('.q-notification').allInnerTexts()).join(' | '));
  const out = { start, end, reqUrl, toast, responseRows: rows, httpStatus: rs && rs.status() }; if (dl) { out.suggested = dl.suggestedFilename(); if (saveTo) { await dl.saveAs(saveTo); out.file = saveTo; } } else out.empty = /Empty export/.test(toast);
  await page.keyboard.press('Escape').catch(() => {}); return out; }
