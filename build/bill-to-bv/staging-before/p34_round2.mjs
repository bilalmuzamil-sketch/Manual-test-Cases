// Round 2 (9 Dec 2026, evening) — staging "before" records for three Bill To release-day tests (Rule 121/122). Run with REC_FILE=records-round2.json.
//  rel13 (TMS 10005947): customer BT-REL-13 Solo + Contact 1/2, Approved work order with Contact 1, one $10.00 deposit, Customer card screenshot (Change Customer).
//  s910  (TMS 10005180, Vladimir's — records only): customer BT-S9-10 Solo, contacts Zack Young then Bella Baker, invoiced work order, invoice email window.
//  reg13 (TMS 10005354): vendor + contact + purchase order, customer + contact + unpaid invoice; PO / statement / reminder email windows.
// NO EMAIL IS EVER SENT: every email window is closed with Escape / close / Cancel, and a button whose text contains "Send" is never clicked.
import { start } from './lib.mjs';
import { P, recs, kit, woFlow } from './common.mjs';
import fs from 'fs';
const OUT = 'p34'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, fld, pick, location, r, okNotes, go } = K; const { REC, save } = recs(); const { customer, findCustomer } = kit(K, REC, save); const W = woFlow(K);
const only = process.env.ONLY ? process.env.ONLY.split(',') : null; const want = n => !only || only.includes(n);
const btns = async root => JSON.stringify((await root.locator('button:visible').allInnerTexts()).map(T).filter(Boolean));
const labels = async root => JSON.stringify((await root.locator('.q-field__label').allTextContents()).map(T));
const now = () => new Date().toISOString();
console.log('LOCATION', await K.ensureLoc());
const base = u => u.replace(/\/(work-orders|contacts|assets|invoices|payments|deposits|part-sales).*$/, '');
const custTab = async (cu, re) => { await page.goto(base(cu) + '/work-orders'); await page.waitForTimeout(3500); await page.locator('main .q-tab', { hasText: re }).first().click(); await page.waitForTimeout(3500); return T(await page.locator('main').innerText()); };
// Contact with an email address, added through Contacts -> New Contact (skipped when the name is already listed).
const addContact = async (cu, first, last, email) => { const t0 = await custTab(cu, /^\s*Contacts/); if (t0.includes(`${first} ${last}`)) return 'exists';
  await page.locator('button:visible').filter({ hasText: 'New Contact' }).first().click(); await page.waitForTimeout(2000); const D = dlg();
  await fld(D, /First name/i).locator('input').fill(first); await fld(D, /Last name/i).locator('input').fill(last); await fld(D, /^Email/i).locator('input').fill(email); await page.keyboard.press('Tab'); await page.waitForTimeout(500);
  await D.locator('button:visible').filter({ hasText: /^\s*Save\s*$/ }).first().click(); await page.waitForTimeout(3500); const t = await custTab(cu, /^\s*Contacts/); if (!t.includes(`${first} ${last}`)) throw new Error('contact not listed: ' + first + ' ' + last); console.log('CONTACT', first, last, email); return 'made'; };
// Asset with a fresh serial and a named contact (no duplicate-serial window).
const addAsset = async (cu, contact, unit) => { let t = await custTab(cu, /^\s*Assets/); if (t.includes(unit.toUpperCase()) || t.includes(unit)) return 'exists';
  await mclick(page.locator('main button:visible', { hasText: 'New Asset' }).first()); await page.waitForTimeout(2500); const D = dlg();
  await fld(D, /^Contact/).click(); await page.waitForTimeout(1200); const its = page.locator('.q-menu:visible .q-item'); const tx = (await its.allInnerTexts()).map(T); console.log('ASSET CONTACT OPTS', JSON.stringify(tx)); const i = tx.findIndex(x => x.includes(contact)); await its.nth(i < 0 ? 0 : i).click(); await page.waitForTimeout(600);
  const vin = fld(D, /^VIN/).locator('input').first(); await vin.click(); await page.keyboard.type('TSV12289' + String(Date.now()).slice(-9), { delay: 30 }); await page.keyboard.press('Tab'); await page.waitForTimeout(2500);
  if (await page.locator('.q-dialog:visible').filter({ hasText: 'already exists' }).count()) throw new Error('duplicate serial window - stopped');
  await mclick(fld(D, /^Make/)); await page.waitForTimeout(1500); await page.locator('.q-menu:visible .q-item').first().click(); await page.waitForTimeout(800); await fld(D, /^Unit/).locator('input').first().fill(unit); const y = fld(D, /^Year/).locator('input').first(); if (await y.count() && !(await y.inputValue())) await y.fill('2020');
  await D.locator('button:visible', { hasText: /^(Save|Save & Close|Create)$/ }).first().click(); await page.waitForTimeout(4000); t = await custTab(cu, /^\s*Assets/); if (!(t.includes(unit.toUpperCase()) || t.includes(unit))) { await dump('asset-fail', true); throw new Error('asset not listed: ' + unit); } return 'made'; };
const custCard = async name => page.locator('.q-card').filter({ hasText: name }).filter({ has: page.locator('[aria-label="Change Customer"]') }).first();
// Open an email window, save its text, ticks and a screenshot, then close it WITHOUT sending.
const emailWindow = async (open, tag, png) => { await open(); await page.waitForTimeout(5000); const D = dlg(); if (!(await D.count())) throw new Error('no email window opened: ' + tag);
  const text = T(await D.innerText()); const ticks = await D.locator('[role=checkbox]').evaluateAll(es => es.map(e => [e.getAttribute('aria-checked'), (e.closest('tr') || e.closest('.q-item') || e.parentElement)?.innerText?.replace(/\s+/g, ' ').trim().slice(0, 120)]));
  await page.screenshot({ path: png }); await dump(tag + '-email-window'); fs.writeFileSync(png.replace(/\.png$/, '.txt'), page.url() + '\n' + text + '\n\nTICK BOXES ' + JSON.stringify(ticks));
  const before = await btns(D); for (let i = 0; i < 3 && await page.locator('.q-dialog:visible').count(); i++) { await page.keyboard.press('Escape'); await page.waitForTimeout(1200); if (await page.locator('.q-dialog:visible').count()) { const c = dlg().locator('button:visible').filter({ hasText: /^\s*(close|Cancel)\s*$/ }); if (await c.count()) { await mclick(c.first()); await page.waitForTimeout(1200); } } }
  const closed = !(await page.locator('.q-dialog:visible').count()); console.log('EMAIL WINDOW', tag, 'closed:', closed, 'buttons:', before, 'ticks:', JSON.stringify(ticks)); if (!closed) throw new Error('email window did not close: ' + tag);
  return { text: text.slice(0, 2000), ticks, screenshot: png, takenAt: now(), closedWithoutSending: closed }; };
const invoiced = async (key, custKey, title, amount) => { if (REC[key]?.invoiced) return; if (!REC[key]?.url) { REC[key] = { url: await W.newWO(REC[custKey].url, title, amount) }; save(); }
  await page.goto(REC[key].url); await page.waitForTimeout(4000); if (!/Closed |Create Invoice/.test(T(await page.locator('main').innerText()))) await W.complete();
  const t = await W.invoice(REC[key].url, null); Object.assign(REC[key], W.readInv(t), { invoiced: true, total: (t.match(/Total \$?([\d,.]+)/) || [])[1] }); save(); console.log('INVOICED', key, JSON.stringify(REC[key])); await dump(key + '-finance', true); };

// ---------- BT-REL-13 (10005947) ----------
if (want('rel13')) await step('rel13', async () => { const C = P + 'BT-REL-13 Solo'; await customer('r2Rel13Customer', C, '4035550413');
  await addContact(REC.r2Rel13Customer.url, 'Test-SV-12289', 'BT-REL-13 Contact 1', 'test-sv12289-bt-rel-13-c1@example.com'); await addContact(REC.r2Rel13Customer.url, 'Test-SV-12289', 'BT-REL-13 Contact 2', 'test-sv12289-bt-rel-13-c2@example.com');
  REC.r2Rel13Customer.contacts = ['Test-SV-12289 BT-REL-13 Contact 1', 'Test-SV-12289 BT-REL-13 Contact 2']; save(); await addAsset(REC.r2Rel13Customer.url, 'BT-REL-13 Contact 1', P + 'BT-REL-13 Unit');
  if (!REC.r2Rel13WO?.url) { REC.r2Rel13WO = { url: await W.newWO(REC.r2Rel13Customer.url, P + 'BT-REL-13 line', '50') }; save(); }
  let t = await W.finance(REC.r2Rel13WO.url); REC.r2Rel13WO.number = (t.match(/Work Order (\S+)/) || [])[1]; save();
  const left = T(await page.locator('.q-card').filter({ hasText: C }).first().innerText().catch(() => '')); REC.r2Rel13WO.cardBefore = left; save(); console.log('REL13 CARD', left);
  if (!/BT-REL-13 Contact 1/.test(left)) console.log('WARNING: work order contact is not Contact 1');
  if (!REC.r2Rel13WO.deposit) { await mclick(page.locator('main button:visible').filter({ hasText: /^\s*Add Deposit\s*$/ }).first()); await page.waitForTimeout(3000); const D = dlg(); console.log('DEPOSIT DLG', T(await D.innerText()).slice(0, 300), await labels(D), await btns(D));
    await mclick(fld(D, /Payment Method/i)); await page.waitForTimeout(1200); const o = (await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T); console.log('PAY METHODS', JSON.stringify(o)); const m = o.find(x => /^(check\s*)?Cash$/.test(x)) || o[0]; await pick(m.replace(/^check\s*/, ''));
    const amt = fld(D, /Deposit Amount/i).locator('input').first(); await amt.click(); await amt.press('Control+a'); await amt.type('10.00', { delay: 60 }); await page.keyboard.press('Tab'); await page.waitForTimeout(500);
    const ref = fld(D, /Reference/i).locator('input').first(); if (await ref.count()) await ref.fill('Test-SV12289-REL13'); const memo = fld(D, /Memo/i).locator('input, textarea').first(); if (await memo.count()) await memo.fill('Test-SV-12289 BT-REL-13 deposit'); await page.keyboard.press('Tab'); await page.waitForTimeout(800);
    await dump('rel13-deposit-filled'); await mclick(D.locator('button:visible').filter({ hasText: /^\s*Record Deposit\s*$/ }).first()); await page.waitForTimeout(6000); console.log('AFTER DEPOSIT', await page.locator('.q-dialog:visible').count(), T((await page.locator('.q-notification').allInnerTexts()).join(' | ')));
    if (await page.locator('.q-dialog:visible').count()) { console.log('DLG LEFT', T(await dlg().innerText()).slice(0, 400), await btns(dlg())); await dump('rel13-after-deposit-dlg'); }
    REC.r2Rel13WO.deposit = { amount: '10.00', method: m.replace(/^check\s*/, ''), reference: 'Test-SV12289-REL13', memo: 'Test-SV-12289 BT-REL-13 deposit', at: now() }; save(); }
  t = await W.finance(REC.r2Rel13WO.url); REC.r2Rel13WO.financeText = t.slice(0, 2500); save(); await dump('rel13-finance-after-deposit', true);
  // Customer card with Change Customer (hover shows the button; its state is read from the element itself).
  const card = await custCard(C); await card.scrollIntoViewIfNeeded(); await card.hover(); await page.waitForTimeout(800); const b = card.locator('[aria-label="Change Customer"]').first();
  const st = await b.evaluate(e => ({ disabled: e.disabled === true || e.getAttribute('aria-disabled') === 'true' || e.classList.contains('disabled'), cls: e.className, tabindex: e.getAttribute('tabindex') }));
  await b.hover({ force: true }).catch(() => {}); await page.waitForTimeout(1200); const tip = T((await page.locator('.q-tooltip:visible').allInnerTexts().catch(() => [])).join(' | '));
  await card.screenshot({ path: 'BT-REL-13-customer-card-before.png' }); await page.screenshot({ path: 'BT-REL-13-finance-tab-before.png' }); const ct = T(await card.innerText());
  fs.writeFileSync('BT-REL-13-customer-card-before.txt', `${page.url()}\nwork order ${REC.r2Rel13WO.number}\nCARD TEXT: ${ct}\nCHANGE CUSTOMER BUTTON: ${JSON.stringify(st)}\nTOOLTIP: ${tip}\ntaken ${now()}\n`);
  REC.r2Rel13WO.customerCard = { text: ct, changeCustomer: st, tooltip: tip, screenshot: 'BT-REL-13-customer-card-before.png', page: 'BT-REL-13-finance-tab-before.png', takenAt: now() }; REC.r2Rel13WO.status = T(await page.locator('.q-badge').first().innerText().catch(() => '')); save();
  console.log('REL13', JSON.stringify({ n: REC.r2Rel13WO.number, status: REC.r2Rel13WO.status, card: ct, st, tip })); });

// ---------- BT-S9-10 (10005180, Vladimir's: records only) ----------
if (want('s910')) await step('s910', async () => { const C = P + 'BT-S9-10 Solo'; await customer('r2S910Customer', C, '4035550910');
  await addContact(REC.r2S910Customer.url, 'Zack', 'Young BT-S9-10', 'test-sv12289-bt-s9-10-zack@example.com'); await addContact(REC.r2S910Customer.url, 'Bella', 'Baker BT-S9-10', 'test-sv12289-bt-s9-10-bella@example.com');
  REC.r2S910Customer.contactsInOrderAdded = ['Zack Young BT-S9-10', 'Bella Baker BT-S9-10']; save(); await addAsset(REC.r2S910Customer.url, 'Zack Young', P + 'BT-S9-10 Unit');
  await invoiced('r2S910WO', 'r2S910Customer', P + 'BT-S9-10 line', '60');
  if (!REC.r2S910WO.emailWindow) { await W.finance(REC.r2S910WO.url); REC.r2S910WO.emailWindow = await emailWindow(() => mclick(page.locator('main [aria-label="Send email"]').first()), 's910', 'BT-S9-10-invoice-email-window-before.png'); save(); } });

// ---------- BT-REG-13 (10005354) ----------
if (want('reg13cust')) await step('reg13cust', async () => { const C = P + 'BT-REG-13 Customer'; await customer('r2Reg13Customer', C, '4035550513');
  await addContact(REC.r2Reg13Customer.url, 'Test-SV-12289', 'BT-REG-13 Contact', 'test-sv12289-bt-reg-13-customer@example.com'); REC.r2Reg13Customer.contact = 'Test-SV-12289 BT-REG-13 Contact'; save();
  await addAsset(REC.r2Reg13Customer.url, 'BT-REG-13 Contact', P + 'BT-REG-13 Unit'); await invoiced('r2Reg13WO', 'r2Reg13Customer', P + 'BT-REG-13 line', '70');
  if (!REC.r2Reg13Customer.statementWindow) { await custTab(REC.r2Reg13Customer.url, /^\s*Invoices/); await dump('reg13-invoices-tab', true); REC.r2Reg13Customer.invoicesTab = T(await page.locator('main').innerText()).slice(0, 1500);
    REC.r2Reg13Customer.statementWindow = await emailWindow(() => mclick(page.locator('main [aria-label="Email statement"]').first()), 'reg13-statement', 'BT-REG-13-statement-email-window-before.png'); save(); } });
if (want('reg13vendor')) await step('reg13vendor', async () => { const V = P + 'BT-REG-13 Vendor';
  if (!REC.r2Reg13Vendor?.url) { await go('/parts/vendors'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill(V); await page.waitForTimeout(3500);
    if (!(await page.locator('main').getByText(V, { exact: true }).count())) { await mclick(page.locator('main button:visible').filter({ hasText: /^\s*New Vendor\s*$/ }).first()); await page.waitForTimeout(2500); const D = dlg(); console.log('VENDOR LABELS', await labels(D), await btns(D));
      await fld(D, /^Name/).locator('input').fill(V); await fld(D, /^Telephone/).locator('input').fill('4035550613').catch(() => {}); await page.keyboard.press('Tab'); await page.waitForTimeout(500); await dump('reg13-vendor-filled');
      await mclick(D.locator('[aria-label="Save and close"], button:visible').filter({ hasText: /Save/ }).first()); await page.waitForTimeout(4000); if (await page.locator('.q-dialog:visible').count()) { await dump('reg13-vendor-save-dlg'); throw new Error('vendor window still open: ' + T(await dlg().innerText()).slice(0, 300)); }
      await go('/parts/vendors'); await page.locator('main').getByText('Search', { exact: true }).first().click(); await page.waitForTimeout(500); await page.locator('main input:visible').first().fill(V); await page.waitForTimeout(3500); }
    await page.locator('main').getByText(V, { exact: true }).first().click(); await page.waitForTimeout(4000); REC.r2Reg13Vendor = { name: V, url: page.url() }; save(); console.log('VENDOR', page.url()); }
  if (!REC.r2Reg13Vendor.contact) { await page.goto(REC.r2Reg13Vendor.url); await page.waitForTimeout(4000); await page.locator('main .q-tab', { hasText: /Contacts/ }).first().click(); await page.waitForTimeout(3000);
    if (!/BT-REG-13 Vendor Contact/.test(T(await page.locator('main').innerText()))) { await mclick(page.locator('main button:visible').filter({ hasText: /^\s*Add contact\s*$/i }).first()); await page.waitForTimeout(2500); const D = dlg(); const L = await labels(D); console.log('VENDOR CONTACT LABELS', L, await btns(D));
      if (/First name/i.test(L)) { await fld(D, /First name/i).locator('input').fill('Test-SV-12289'); await fld(D, /Last name/i).locator('input').fill('BT-REG-13 Vendor Contact'); } else await fld(D, /Name/i).locator('input').first().fill(P + 'BT-REG-13 Vendor Contact');
      await fld(D, /^Email/i).locator('input').fill('test-sv12289-bt-reg-13-vendor@example.com'); await page.keyboard.press('Tab'); await page.waitForTimeout(500); await dump('reg13-vendor-contact-filled');
      await mclick(D.locator('button:visible').filter({ hasText: /^\s*(Save|Save and close|Save & Close)\s*$/i }).first()); await page.waitForTimeout(4000); }
    const t = T(await page.locator('main').innerText()); await dump('reg13-vendor-contacts', true); if (!/BT-REG-13 Vendor Contact/.test(t)) throw new Error('vendor contact not listed'); REC.r2Reg13Vendor.contact = { name: 'Test-SV-12289 BT-REG-13 Vendor Contact', email: 'test-sv12289-bt-reg-13-vendor@example.com' }; save(); } });
if (want('reg13po')) await step('reg13po', async () => { const V = P + 'BT-REG-13 Vendor';
  if (!REC.r2Reg13PO?.url) { await go('/parts/orders'); await mclick(page.locator('main button:visible').filter({ hasText: /^\s*New PO\s*$/ }).first()); await page.waitForTimeout(3000); const D = dlg(); console.log('PO LABELS', await labels(D), await btns(D));
    await mclick(D.locator('[data-test-id=select_order_vendor]').first()); await page.waitForTimeout(800); await page.keyboard.type('BT-REG-13', { delay: 70 }); await page.waitForTimeout(3000); const vo = page.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-REG-13 Vendor' }); console.log('VENDOR OPTS', JSON.stringify((await page.locator('.q-menu:visible .q-item').allInnerTexts()).map(T).slice(0, 8))); await vo.first().click(); await page.waitForTimeout(1500);
    const pn = fld(D, /^Part number/); await mclick(pn); await page.waitForTimeout(600); await page.keyboard.type('1616-12-12', { delay: 70 }); await page.waitForTimeout(3000); const po = page.locator('.q-menu:visible .q-item'); const pt = (await po.allInnerTexts()).map(T); console.log('PART OPTS', JSON.stringify(pt.slice(0, 6))); if (await po.count()) { await po.filter({ hasText: '1616-12-12' }).first().click().catch(async () => po.first().click()); await page.waitForTimeout(1500); } else await page.keyboard.press('Tab');
    const d0 = fld(D, /^Description/).locator('input, textarea').first(); if (await d0.count() && !(await d0.inputValue())) await d0.fill(P + 'BT-REG-13 PO item');
    const q = fld(D, /^Quantity/).locator('input').first(); await q.click(); await q.press('Control+a'); await q.type('1'); const c = fld(D, /^Cost/).locator('input').first(); await c.click(); await c.press('Control+a'); await c.type('10'); await page.keyboard.press('Tab'); await page.waitForTimeout(800);
    await dump('reg13-po-item-filled'); await mclick(D.locator('[data-test-id=button_add_order_item]').first()); await page.waitForTimeout(2500); await dump('reg13-po-item-added');
    await mclick(D.locator('[data-test-id=button_save_and_close_order]').first()); await page.waitForTimeout(5000); console.log('AFTER PO SAVE', page.url(), await page.locator('.q-dialog:visible').count(), T((await page.locator('.q-notification').allInnerTexts()).join(' | ')));
    if (await page.locator('.q-dialog:visible').count()) { await dump('reg13-po-save-dlg'); throw new Error('PO window still open: ' + T(await dlg().innerText()).slice(0, 300)); }
    await go('/parts/orders'); const row = page.locator('main tr, main .q-item').filter({ hasText: 'BT-REG-13 Vendor' }).first(); const rt = T(await row.innerText().catch(() => '')); console.log('PO ROW', rt); await mclick(row); await page.waitForTimeout(4500);
    REC.r2Reg13PO = { url: page.url(), row: rt }; save(); await dump('reg13-po-page', true); REC.r2Reg13PO.number = (T(await page.locator('main').innerText()).match(/\b(PO[\w-]*\d+)\b/) || [])[1] || (rt.match(/\b(PO[\w-]*\d+|\d{3,})\b/) || [])[1]; save(); console.log('PO', JSON.stringify(REC.r2Reg13PO)); }
  if (!REC.r2Reg13PO.emailWindow) { await page.goto(REC.r2Reg13PO.url); await page.waitForTimeout(5000); REC.r2Reg13PO.pageText = T(await page.locator('main').innerText()).slice(0, 1500); save();
    REC.r2Reg13PO.emailWindow = await emailWindow(() => mclick(page.locator('main [data-test-id=button_email_purchase_order_pdf]').first()), 'reg13-po', 'BT-REG-13-purchase-order-email-window-before.png'); save(); } });
// Reminder: survey the asset's Maintenance tab, Customers -> Maintenance reminders, and Administration's schedules (read only).
if (want('reg13survey')) await step('reg13survey', async () => { await custTab(REC.r2Reg13Customer.url, /^\s*Assets/); await page.locator('main').getByText(/BT-REG-13 UNIT/i).first().click(); await page.waitForTimeout(4500); REC.r2Reg13Asset = { url: page.url() }; save();
  const mt = page.locator('main .q-tab', { hasText: /^\s*Maintenance/ }); if (await mt.count()) { await mt.first().click(); await page.waitForTimeout(3500); } console.log('ASSET MAINT', page.url(), await btns(page.locator('main'))); await dump('reg13-asset-maintenance', true);
  await go('/customers'); const tab = page.locator('main .q-tab', { hasText: /Maintenance reminders/ }); console.log('MAINT TAB N', await tab.count()); if (await tab.count()) { await tab.first().click(); await page.waitForTimeout(4000); } await dump('customers-maintenance-reminders', true);
  await go('/administration/maintenance-schedules'); console.log('SCHEDULES URL', page.url(), await btns(page.locator('main'))); await dump('admin-maintenance-schedules', true); });
console.log('LOCATION END', await K.ensureLoc()); await r.browser?.close?.(); process.exit(0);
