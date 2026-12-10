// s19.mjs — 10 Dec 2026, Bill To run 62 batch invoice tests on qb1 through the screen, now that AccountingHub is live: ShopView customer page of the payer →
// Invoices tab → tick both invoices → print icon → the batch PDF (bytes from the network, pdflib grabNext), pages rendered at 144 dpi (= 2x), and the
// Customer / Bill To / Remit Payment To blocks boxed from pdftotext -bbox-layout. Usage: ONLY=296724 node s19.mjs ; ONLY=296730 WANT_LOC='South Dallas Service Center' node s19.mjs
import { ui } from './btui.mjs'; import { PDF } from './pdflib.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process';
const S = { ...JSON.parse(fs.readFileSync('seed08.json')), ...(fs.existsSync('seedD90.json') ? JSON.parse(fs.readFileSync('seedD90.json')) : {}) }; const u = await ui(); const { p, snap, norm } = u; const pdf = PDF(u);
const facts = {}; const F = (item, step, v) => { (facts[item] ||= {})[step] = v; fs.writeFileSync(`ev/${item}/facts.json`, JSON.stringify(facts[item], null, 1)); };
// blocks of a PDF page: [{text, b:[x,y,w,h] in 2x pixels}]
const blocks = (pdfPath, page) => { const h = execFileSync('pdftotext', ['-bbox-layout', '-f', String(page), '-l', String(page), pdfPath, '-']).toString(); const out = [];
  for (const m of h.matchAll(/<block xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([\s\S]*?)<\/block>/g)) { const t = [...m[5].matchAll(/>([^<]*)<\/word>/g)].map((w) => w[1]).join(' ').replace(/&amp;/g, '&'); const [a, b, c, d] = m.slice(1, 5).map(Number); out.push({ text: t, b: [a * 2 - 6, b * 2 - 6, (c - a) * 2 + 12, (d - b) * 2 + 12].map(Math.round) }); }
  return out; };
// 10 Dec 2026: the ShopView customer page Invoices tab print icon prints a STATEMENT (/api/customers/<id>/statement-pdf, first try kept as ev/296724-statement);
// the batch invoice (S8-R8) is printed by AccountingHub's Invoices list "Print N selected" (AccountingInvoices.vue → printBatchInvoicePdf → POST /api/invoices/batch-pdf).
const run = async (item, payer, ks) => { u.test(item); const K = ks.map((k) => ({ k, sv: S[k].number, ah: S[k].number.replace('S12289-', 'S-') })); const PS = 3 + K.length; /* print step */
  // steps 1-4 exactly as the test words them, on the ShopView customer page (also sets the shop location, WANT_LOC)
  await u.custPage(S[payer].id); await p.waitForTimeout(2000); const hdr = p.locator('main').getByText(payer, { exact: true }).first();
  F(item, 1, { url: p.url(), header: norm(await p.locator('header').innerText()).slice(0, 200) }); await snap('customer-page', [{ loc: hdr, text: `Customer page of ${payer}` }], `Step 1: the customer page of ${payer}`);
  await p.locator('.q-tab, [role=tab], a').filter({ hasText: /^\s*Invoices\s*(\(\d+\))?\s*$/ }).first().click(); await p.waitForTimeout(8000); const crows = p.locator('main tbody tr:visible');
  for (const x of K) x.c = crows.filter({ hasText: x.sv }).first(); F(item, 2, { rows: (await crows.allInnerTexts()).map(norm) });
  await snap('invoices-tab', K.map((x) => ({ loc: x.c, text: `${x.sv} listed` })), `Step 2: Invoices tab lists ${K.length > 1 ? 'both invoices' : 'the invoice'}`);
  for (const [i, x] of K.entries()) { const st = 3 + i, r = x.c, nn = x.sv; await r.locator('.q-checkbox:visible').first().click(); await p.waitForTimeout(1200); const on = await r.locator('.q-checkbox[aria-checked=true]').count(); F(item, st, { ticked: on });
    await snap(`ticked-${st}`, [{ loc: r.locator('.q-checkbox').first(), kind: on ? 'good' : 'bad', text: on ? `${nn} ticked` : `${nn} NOT ticked` }], `Step ${st}: ${nn} ticked`); }
  const icons = p.locator('main button:visible').filter({ hasText: /^\s*(get_app|email|print)\s*$/ }); F(item, '5-customer-page-icons', (await icons.allInnerTexts()).map(norm));
  await snap('customer-page-icons', [{ loc: p.locator('main button:visible').filter({ hasText: /^\s*print\s*$/ }).first(), kind: 'good', text: 'This print icon prints the account statement, not a batch invoice' }], `Step ${PS}: on the customer page the print icon makes a statement; the batch invoice is printed from AccountingHub`);
  // step 5: the batch invoice, from AccountingHub > Sales > Invoices (the screen that prints one)
  await u.s.go('/accounting/sales/invoices'); await p.waitForTimeout(9000); const cf = p.locator('main button').filter({ hasText: /^Customer/ }).first();
  const rows = p.locator('main tbody tr:visible'); let ok = false;
  for (let t = 0; t < 3 && !ok; t++) { await cf.click(); await p.waitForTimeout(2500); const clr = p.locator('.q-menu:visible [data-test-id=filter_clear_selection_customer_id]'); if (await clr.count() && await clr.isEnabled()) { await clr.click().catch(() => {}); await p.waitForTimeout(2500); if (!(await p.locator('.q-menu:visible input').count())) { await cf.click(); await p.waitForTimeout(2500); } } /* 10 Dec: the filter is remembered between visits — clear it first */ await p.locator('.q-menu:visible input').first().fill(payer); await p.waitForTimeout(3500);
    const opt = p.locator(`.q-menu:visible [role=checkbox][aria-label="${payer}"]`).first(); F(item, '1-option', await opt.count()); if ((await opt.getAttribute('aria-checked')) !== 'true') await opt.click(); await p.waitForTimeout(2500);
    if (t === 0) await snap('customer-filter', [{ loc: opt, text: `Customer filter: ${payer} ticked` }], `Step ${PS}: AccountingHub > Sales > Invoices, Customer filter set to ${payer}`);
    await p.keyboard.press('Escape'); for (let w = 0; w < 15 && !ok; w++) { await p.waitForTimeout(2000); const tx = (await rows.allInnerTexts()); ok = tx.length > 0 && tx.every((x) => x.includes(payer)); } console.log('filter try', t + 1, ok); } const all = (await rows.allInnerTexts()).map(norm); F(item, '5-ah-rows', all);
  for (const x of K) x.r = rows.filter({ has: p.locator('td').filter({ hasText: new RegExp('^\\s*' + x.ah + '\\s*$') }) }).first();
  await snap('invoices', K.map((x) => ({ loc: x.r, text: `${x.ah} (work order invoice ${x.sv})` })), `Step ${PS}: AccountingHub lists the invoice${K.length > 1 ? 's' : ''} billed to ${payer}`);
  for (const { r, ah: nn } of K) { await r.locator('.q-checkbox:visible').first().click(); await p.waitForTimeout(1200); F(item, '5-ah-ticked-' + nn, await r.locator('.q-checkbox[aria-checked=true]').count()); }
  const pb = p.locator('main button:visible').filter({ hasText: /Print \d+ selected/ }).first(); F(item, PS + '-button', norm(await pb.innerText().catch(() => '')));
  await snap('ah-print', [...K.map((x) => ({ loc: x.r.locator('.q-checkbox').first(), text: `${x.ah} ticked` })), { loc: pb, text: norm(await pb.innerText().catch(() => 'no Print button')).replace(/^print /, '') }], `Step ${PS}: ticked in AccountingHub, then ${norm(await pb.innerText().catch(() => '')).replace(/^print /, '')}`);
  const g = await pdf.grabNext(() => pb.click()); if (!g.buf) { F(item, PS, 'no pdf'); return; } const base = `${u.dirOf()}Print-${PS}`; let np = 1; try { fs.writeFileSync(base + '.pdf', g.buf); np = Number((execFileSync('pdfinfo', [base + '.pdf']).toString().match(/Pages:\s+(\d+)/) || [0, 1])[1]); } catch {} const r = pdf.render(g.buf, base, np);
  F(item, PS, { url: g.url.replace(/https:\/\/[^/]+/, ''), pages: r.pngs.length, text: r.text });
  for (let i = 0; i < r.pngs.length; i++) { const bl = blocks(base + '.pdf', i + 1); const n = u.next(); const f = `${u.dirOf()}Screenshot-${n}-batch-p${i + 1}.png`; fs.copyFileSync(r.pngs[i], f);
    const mk = bl.filter((x) => /^(Customer|Bill To|Remit Payment To|Remit payment to)\b/i.test(x.text)).map((x) => ({ b: x.b, kind: 'good', text: x.text.slice(0, 90) }));
    u.push({ n, file: f, tag: `batch-p${i + 1}`, title: `Step ${PS}: batch invoice PDF, page ${i + 1}`, marks: mk, blocks: bl.slice(0, 40) }); } };
const ONLY = (process.env.ONLY || '296724').split(',');
if (ONLY.includes('296724')) await run(296724, 'BT-S8-8 Payer', ['S8-8-1', 'S8-8-2']).catch((e) => console.log('296724 ERR', e.message));
if (ONLY.includes('296730')) await run(296730, 'BT-S8-10 Payer', ['S8-10-1', 'S8-10-2']).catch((e) => console.log('296730 ERR', e.message));
if (ONLY.includes('396674')) await run(396674, 'BT-D-90 Payer', ['BT-D-90']).catch((e) => console.log('396674 ERR', e.message));
console.log('done'); process.exit(0);
