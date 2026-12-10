// sdB.mjs — 10 Dec 2026, Bill To run 62 Design group B (work order / part sale customer card, Authorizer list, New Work Order, phone, log):
// 296888–296896 as Admin at Fort Worth, 1440 wide (296895 at 390). Records seedB.json (BT-D-17 … BT-D-25). Styles read with getComputedStyle.
import { session, customer, asset, workOrder, partSale, billTo, contact, namedContact } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i));
const a = await session(); const u = await ui(); const { p, snap, dlg, menuItems, body, norm, openJob } = u; const COUNTER = 'Bowline Energy Services';
const seeded = fs.existsSync('seedB.json') ? JSON.parse(fs.readFileSync('seedB.json', 'utf8')) : {}; const save = () => fs.writeFileSync('seedB.json', JSON.stringify(seeded, null, 1));
const C = async (name, contacts = []) => { if (!seeded[name]) { const r = await customer(a, name); if (r.status !== 201) throw new Error('seed ' + name + ' ' + JSON.stringify(r).slice(0, 200)); seeded[name] = { id: r.id, contacts: {} }; save(); }
  for (const cn of contacts) if (!seeded[name].contacts[cn]) { const [f, ...l] = cn.split(' '); const c = await namedContact(a, seeded[name].id, f, l.join(' ')); if (!c.id) throw new Error('contact ' + cn + ' ' + c.err); seeded[name].contacts[cn] = c.id; save(); } return seeded[name]; };
const WO = async (key, cust, payer) => { if (seeded[key]) return seeded[key]; const as = await asset(a, seeded[cust].id, key.replace('WO ', '') + ' Unit'); const w = await workOrder(a, seeded[cust].id, as.vehicle_id, as.contact_id); if (!w.id) throw new Error('wo ' + key + ' ' + JSON.stringify(w).slice(0, 200)); if (payer) await billTo(a, w.id, seeded[payer].id); seeded[key] = { id: w.id, number: w.number }; save(); return seeded[key]; };
const PS = async (key, cust, payer) => { if (seeded[key]) return seeded[key]; const ct = await contact(a, seeded[cust].id); const r = await partSale(a, seeded[cust].id, ct); if (!r.id) throw new Error('ps ' + key + ' ' + r.raw); if (payer) await billTo(a, r.id, seeded[payer].id); seeded[key] = { id: r.id }; save(); return seeded[key]; };
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
async function T(item, fn) { if (!run(item)) return; u.test(item); try { await fn(); } catch (e) { F(item, 'ERR', String(e).slice(0, 400)); await snap('error', [], 'error state'); } try { await p.keyboard.press('Escape'); await p.waitForTimeout(400); } catch {} console.log(item, 'done'); }
const BT = (q = p) => q.locator('label').filter({ hasText: /^\s*Bill To/ }).first(); const AU = (q = p) => q.locator('label').filter({ hasText: /^\s*Authorizer/ }).first();
const card = () => p.locator('text=Authorizer').first().locator('xpath=ancestor::div[contains(@class,"q-card")][1]');
const order = () => card().evaluate((c) => [...c.querySelectorAll('label, .text-caption, .q-field__label, span, div')].filter((e) => !e.children.length).map((e) => [e.innerText.trim(), Math.round(e.getBoundingClientRect().y)]).filter((t) => /^(Contact|Phone|Authorizer|Bill To|IBS#?)$/.test(t[0])));
// style of a card row: its small label + its value text + whether a border/arrow shows at rest
const rowStyle = (lab) => card().evaluate((c, lab) => { const L = [...c.querySelectorAll('*')].find((e) => !e.children.length && e.innerText.trim() === lab); if (!L) return null; const fld = L.closest('label') || L.parentElement; const s = (e) => { if (!e) return null; const k = getComputedStyle(e); return { color: k.color, size: k.fontSize, weight: k.fontWeight }; };
  const val = fld.querySelector('input') || [...fld.querySelectorAll('*')].find((e) => !e.children.length && e.innerText.trim() && e !== L); const ctl = fld.querySelector('.q-field__control'); const kc = ctl && getComputedStyle(ctl, '::before');
  return { label: s(L), value: s(val), valueText: val ? (val.value ?? val.innerText).trim() : null, border: kc ? [kc.borderStyle, kc.borderWidth, kc.borderColor] : null, arrows: [...fld.querySelectorAll('i')].filter((i) => i.offsetParent).map((i) => i.innerText.trim()), buttons: fld.querySelectorAll('button').length }; }, lab);
const items2 = () => p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => { const lines = [...e.querySelectorAll('.q-item__label')].map((l) => { const k = getComputedStyle(l); return [l.innerText.trim(), k.fontSize, k.color]; }); return lines.length ? lines : [[e.innerText.trim()]]; }));
const woURL = (id) => `/workorders/${id}`; const psURL = (id) => `/parts/part-sale/${id}/part-requests`;
const head = async () => norm((await body()).slice(0, 500));

await T(296888, async () => { await C('BT-D-17 Customer'); const J = await WO('WO D-17', 'BT-D-17 Customer'); await openJob(woURL(J.id));
  F(296888, 1, { order: await order(), bt: await rowStyle('Bill To'), au: await rowStyle('Authorizer'), ph: await rowStyle('Phone') });
  await snap('card', [{ loc: card(), text: 'Contact, Phone, Authorizer, Bill To' }, { loc: BT(), text: 'Bill To: small grey label, This customer, no border/arrow at rest' }], 'Work order customer card'); });

await T(296889, async () => { await C('BT-D-18 Customer'); const J = await WO('WO D-18', 'BT-D-18 Customer'); const cs = (await a.call('/api/customers?search=' + encodeURIComponent(COUNTER))).j?.data?.collection || [];
  F(296889, 'counter', cs.map((x) => [x.name, x.is_system_default])); await openJob(woURL(J.id));
  await BT().click(); await p.waitForTimeout(2500); F(296889, 1, (await menuItems()).slice(0, 4)); await snap('open', [{ loc: p.locator('.q-menu:visible').last(), text: 'The list opens' }], 'Bill To list open');
  const mb = async () => { const m = p.locator('.q-menu:visible').last(); const b = await m.boundingBox().catch(() => null); const f = await BT().boundingBox(); return { menuY: b && Math.round(b.y), menuBottom: b && Math.round(b.y + b.height), fieldY: Math.round(f.y), fieldBottom: Math.round(f.y + f.height) }; };
  await BT().locator('input').fill('Abbott'); await p.waitForTimeout(3000); const l2 = await menuItems(); F(296889, 2, { list: l2, az: JSON.stringify(l2.slice(1)) === JSON.stringify([...l2.slice(1)].sort((x, y) => x.localeCompare(y, 'en', { sensitivity: 'base' }))), pos: await mb() });
  await snap('typed', [{ loc: p.locator('.q-menu:visible .q-item').first(), text: '(this customer) first' }, { loc: p.locator('.q-menu:visible .q-item').nth(1), text: 'Then the matches A to Z' }], 'After typing Abbott (Vald matches no customer on qb1)');
  await BT().locator('input').fill('zzqx'); await p.waitForTimeout(3000); F(296889, 3, { list: await menuItems(), noResults: await p.locator('text=/no results|no options|no match/i').count() });
  await snap('zzqx', [{ loc: p.locator('.q-menu:visible .q-item').first(), text: 'Only (this customer); no "no results" message' }], 'After typing zzqx');
  await BT().locator('input').fill(COUNTER); await p.waitForTimeout(3000); F(296889, 4, { list: await menuItems() });
  await snap('counter', [{ loc: p.locator('.q-menu:visible .q-item').first(), text: `Only (this customer); ${COUNTER} (Counter Sale) not offered` }], `After typing ${COUNTER}`); });

await T(296890, async () => { await C('BT-D-19 Customer'); await C('BT-D-19 Payer'); const J = await WO('WO D-19', 'BT-D-19 Customer'); await openJob(woURL(J.id)); const h0 = await head();
  await BT().click(); await p.waitForTimeout(2500); F(296890, 1, (await menuItems()).slice(0, 3)); await snap('open', [{ loc: p.locator('.q-menu:visible').last(), text: 'The list opens' }], 'Bill To list open');
  await BT().locator('input').fill('BT-D-19 Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-D-19 Payer' }).first().click();
  const toasts = []; for (let k = 0; k < 8; k++) { const t = await p.locator('.q-notification:visible, .q-notifications__list *:visible').allInnerTexts().catch(() => []); for (const x of t) if (x.trim() && !toasts.includes(x.trim())) toasts.push(x.trim()); await p.waitForTimeout(250); }
  const h1 = await head(); F(296890, 2, { field: norm(await BT().innerText()), menus: await p.locator('.q-menu:visible').count(), dialogs: await p.locator('.q-dialog:visible').count(), toasts, headSame: h0 === h1, h0, h1, style: await rowStyle('Bill To'), au: await rowStyle('Authorizer') });
  const saved = (await a.call('/api/work-orders/' + J.id)).j?.data; F(296890, 'saved', JSON.stringify(saved || {}).match(/"bill_to[^,]*,[^,]*/g)?.slice(0, 4));
  await snap('picked', [{ loc: BT(), text: 'Bill To: BT-D-19 Payer, card value style; no message, no toast' }, { loc: p.locator('main').first(), box: [0, 0, 2880, 260], text: 'Header unchanged' }], 'BT-D-19 Payer picked'); });

await T(296891, async () => { await C('BT-D-20 Customer', ['Ada Twenty', 'Ben Twenty']); await C('BT-D-20 Payer', ['Cy Payer']); const J = await WO('WO D-20', 'BT-D-20 Customer', 'BT-D-20 Payer'); await openJob(woURL(J.id));
  await AU().click(); await p.waitForTimeout(2500); F(296891, 1, await items2()); await snap('open', [{ loc: p.locator('.q-menu:visible .q-item').first(), text: 'No authorizer, one line' }, { loc: p.locator('.q-menu:visible .q-item').nth(1), text: 'Contact name, then BT-D-20 Customer in smaller grey text' }], 'Authorizer list open');
  const m = p.locator('.q-menu:visible').last(); await m.evaluate((e) => { e.scrollTop = e.scrollHeight; e.querySelectorAll('*').forEach((x) => { if (x.scrollHeight > x.clientHeight) x.scrollTop = x.scrollHeight; }); }); await p.waitForTimeout(1000);
  F(296891, 2, await items2()); await snap('bottom', [{ loc: p.locator('.q-menu:visible .q-item').last(), text: "BT-D-20 Payer's contact last, BT-D-20 Payer on its second line" }], 'Scrolled to the bottom'); });

await T(296892, async () => { await C('BT-D-21 Customer', ['Dee TwentyOne', 'Eli TwentyOne']); const J = await WO('WO D-21', 'BT-D-21 Customer'); await openJob(woURL(J.id));
  await AU().click(); await p.waitForTimeout(2500); F(296892, 1, await items2()); await snap('open', [{ loc: p.locator('.q-menu:visible').last(), text: 'No authorizer and the contacts, one line each, no customer name under them' }], 'Authorizer list open'); });

await T(296893, async () => { await C('BT-D-22 Customer'); await C('BT-D-22 Payer'); const J = await PS('PS D-22', 'BT-D-22 Customer', 'BT-D-22 Payer'); await openJob(psURL(J.id));
  F(296893, 1, { order: await order(), bt: await rowStyle('Bill To'), au: await rowStyle('Authorizer'), head: (await head()).slice(0, 200) });
  await snap('card', [{ loc: card(), text: 'Contact, Phone, Authorizer, then Bill To' }, { loc: BT(), text: 'Bill To: BT-D-22 Payer, grey label above the value' }], 'Part sale customer card'); });

await T(296894, async () => { await C('BT-D-23 Payer'); if (!seeded['BT-D-23 Branch']) { const r = await customer(a, 'BT-D-23 Branch', seeded['BT-D-23 Payer'].id); seeded['BT-D-23 Branch'] = { id: r.id, contacts: {} }; save(); await asset(a, r.id, 'D-23 Unit'); }
  if (!seeded['WO D-23']) await WO('WO D-23', 'BT-D-23 Branch'); /* an open work order, so 'View open work orders' shows as in the design (Buda had 30) */
  await u.s.go('/workorders'); await p.waitForTimeout(2500); await p.locator('[data-test-id=button_new_work_order]').first().click(); await p.waitForTimeout(2500); const d = dlg();
  const labs = async () => d.locator('label, button, .q-checkbox, .q-toggle').evaluateAll((es) => es.filter((e) => e.offsetParent).map((e) => e.innerText.replace(/\s+/g, ' ').trim()).filter(Boolean));
  F(296894, 1, { text: norm(await d.innerText()), labels: await labs() }); await snap('new-wo', [{ loc: d, text: 'New Work Order: Customer, Asset, Asset Here?, View open work orders, Save' }], 'New Work Order window');
  const f = d.locator('label').filter({ hasText: 'Customer' }).first(); await f.click(); await p.waitForTimeout(2000); await f.locator('input').fill('BT-D-23 Branch'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-D-23 Branch' }).first().click(); await p.waitForTimeout(2500);
  const fa = d.locator('label').filter({ hasText: 'Asset' }).first(); await fa.click(); await p.waitForTimeout(2000); await p.locator('.q-menu:visible .q-item').first().click().catch(() => {}); await p.waitForTimeout(2500);
  for (let k = 1; k < 4 && !(await d.getByText(/View open/).count()); k++) { await fa.click(); await p.waitForTimeout(2000); await p.locator('.q-menu:visible .q-item').nth(k).click().catch(() => {}); await p.waitForTimeout(3000); } /* the link shows only for an asset with an open work order (WorkOrderDialog: vehicle_id && count > 0) */
  F(296894, 2, { text: norm(await d.innerText()), labels: await labs(), billTo: await d.locator('label').filter({ hasText: /Bill To/ }).count() }); await snap('picked', [{ loc: d.locator('label').filter({ hasText: 'Customer' }).first(), text: 'BT-D-23 Branch picked' }, { loc: d.locator('label').filter({ hasText: 'Asset' }).first(), text: 'Asset picked' }, { loc: d.getByText(/View open/).first(), text: 'View open work orders' }, { loc: d, text: 'No Bill To field; same fields and layout' }], 'Customer and asset picked'); });

await T(296895, async () => { await C('BT-D-24 Customer'); await C('BT-D-24 Payer'); const J = await WO('WO D-24', 'BT-D-24 Customer', 'BT-D-24 Payer');
  await p.setViewportSize({ width: 390, height: 844 }); await openJob(woURL(J.id)); F(296895, 1, { w: await p.evaluate(() => innerWidth), head: (await head()).slice(0, 160) }); await snap('phone', [{ loc: p.locator('[data-test-id=button_toggle_work_order_details]').first(), text: 'Phone layout: Show Details' }], 'Work order at 390 wide');
  const det = p.locator('[data-test-id=button_toggle_work_order_details]').first(); if (await det.count()) { await det.click(); await p.waitForTimeout(1500); } await BT().scrollIntoViewIfNeeded().catch(() => {});
  F(296895, 2, { order: await order(), bt: norm(await BT().innerText()) }); await snap('details', [{ loc: AU(), text: 'Authorizer' }, { loc: BT(), text: 'Then Bill To: BT-D-24 Payer' }], 'Show Details - customer card'); await p.setViewportSize({ width: 1440, height: 900 }); });

await T(296896, async () => { await C('BT-D-25 Customer'); await C('BT-D-25 Payer'); const J = await WO('WO D-25', 'BT-D-25 Customer'); await openJob(woURL(J.id)); F(296896, 1, (await head()).slice(0, 160)); await snap('open', [{ loc: BT(), text: 'Bill To: This customer' }], 'Work order opens');
  await BT().click(); await p.waitForTimeout(2200); await BT().locator('input').fill('BT-D-25 Payer'); await p.waitForTimeout(2500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'BT-D-25 Payer' }).first().click(); await p.waitForTimeout(3000);
  F(296896, 2, norm(await BT().innerText())); await snap('picked', [{ loc: BT(), text: 'Bill To: BT-D-25 Payer' }], 'BT-D-25 Payer picked');
  await p.locator('main i:visible').filter({ hasText: /^more_vert$/ }).first().click(); await p.waitForTimeout(1200); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Audit Log' }).first().click(); await p.waitForTimeout(4000);
  const d = p.locator('.q-dialog:visible').last(); const row = d.locator('tbody tr').first();
  F(296896, 3, { title: norm(await d.locator('.text-h6, .q-card__section').first().innerText().catch(() => '')), first: norm(await row.innerText()), detail: await row.evaluate((r) => { const td = [...r.querySelectorAll('td')]; return td.map((c) => ({ t: c.innerText.trim(), b: [...c.querySelectorAll('b, strong')].map((x) => x.innerText.trim()), links: [...c.querySelectorAll('a')].map((x) => { const k = getComputedStyle(x); return [x.innerText.trim(), k.color, k.textDecorationLine, x.getAttribute('href')]; }) })); }) });
  await snap('log', [{ loc: row, text: 'Newest row: Bill To changed; Bill To: BT-D-25 Customer → BT-D-25 Payer as links' }], 'Work Order Log'); });
await u.close?.(); process.exit(0);
