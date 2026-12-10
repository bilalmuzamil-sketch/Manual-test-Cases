// s19api.mjs — 10 Dec 2026, Bill To run 62 section 19 (Public API) ON THE QA SITE qb1, now that the organization has the "openapi" feature (p81, L0799).
// Seeds the records each test names (Fort Worth, admin session), sends every request the steps name with the Open API key in /tmp/svapi/key (never
// printed), keeps every response in ev/<item>/calls.json, and renders each request + response as a picture (ev/<item>/Screenshot-N-<tag>.png, the
// fields the test reads highlighted). 296836 steps 3–4 and 296833 (changelog) are read in the browser. Usage: node s19api.mjs [ONLY=296830,…]
import { session, customer, asset, workOrder, billTo, makeComplete, invoiceWO, namedContact, view, API, APP } from './btapi.mjs'; import { ui } from './btui.mjs';
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg;
const KEY = fs.readFileSync('/tmp/svapi/key', 'utf8').trim(); const BASE = `https://${API}/api/v1`; const ONLY = (process.env.ONLY || '').split(',').filter(Boolean);
const FN = 'seed19api.json'; const S = fs.existsSync(FN) ? JSON.parse(fs.readFileSync(FN, 'utf8')) : {}; const save = () => fs.writeFileSync(FN, JSON.stringify(S, null, 1));
const a = await session();
const api = async (method, path, body) => { const r = await fetch(BASE + path, { method, headers: { Authorization: 'Bearer ' + KEY, Accept: 'application/json', 'Content-Type': 'application/json', 'Idempotency-Key': 'zz-bt-' + Date.now() + Math.random() }, body: body ? JSON.stringify(body) : undefined }); const t = await r.text(); let j; try { j = JSON.parse(t); } catch { j = t.slice(0, 500); } return { method, path, body, status: r.status, j }; };
// ---- seeding helpers -------------------------------------------------------------------------------------------------------------------------------
const cust = async (n, billToId) => { if (!S[n]) { const r = await customer(a, n, billToId || null); if (!r.id) throw new Error('customer ' + n + ' ' + r.status); S[n] = { id: r.id }; save(); } return S[n].id; };
const job = async (k, custName, payerName, state) => { if (S[k]?.done) return S[k]; const cid = S[custName].id; const as = await asset(a, cid, k + ' Unit'); const id = (await workOrder(a, cid, as.vehicle_id, as.contact_id)).id;
  if (payerName) await billTo(a, id, S[payerName].id); const o = { id, vehicle_id: as.vehicle_id };
  if (state === 'invoiced') { await makeComplete(a, id); o.inv = await invoiceWO(a, id); }
  const w = await view(a, id); Object.assign(o, { number: w.display_number, status: w.status, bill_to: w.bill_to_company_name, invoice_id: w.invoice_id, done: true }); S[k] = o; save(); return o; };
// ---- pictures: one page per call, the request line, the status and the response with the named fields highlighted ------------------------------------
const br = await chromium.launch(); const pg = await (await br.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 })).newPage();
const esc = (x) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;');
async function pic(dir, n, tag, title, call, hl = [], note = '') {
  const txt = JSON.stringify(call.j, null, 2).split('\n'); const keep = txt.length > 70 ? txt.filter((l, i) => i < 4 || hl.some((h) => l.includes(h))).slice(0, 70) : txt;
  const lines = keep.map((l) => { const on = hl.some((h) => l.includes(h)); return `<div class="${on ? 'hl' : ''}">${esc(l)}${on ? '' : ''}</div>`; }).join('');
  const html = `<html><body style="font-family:Inter,Arial;margin:0;background:#f5f6f8"><div style="background:#1f2937;color:#fff;padding:14px 22px;font-size:20px">Screenshot ${n}: ${esc(title)}</div>
  <div style="padding:18px 22px"><div style="font:16px monospace;background:#fff;border:1px solid #ccc;padding:10px"><b>${call.method}</b> ${esc(BASE + call.path)}<br>Authorization: Bearer svk_live_•••• (key "ZZ BT run62")${call.body ? '<br>Body: ' + esc(JSON.stringify(call.body)) : ''}</div>
  <div style="margin:12px 0;font:bold 18px Arial;color:${call.status < 300 ? '#16794c' : '#b42318'}">Response ${call.status}</div>${note ? `<div style="margin:6px 0 10px;font:15px Arial;color:#333">${esc(note)}</div>` : ''}
  <div style="font:13px monospace;background:#fff;border:1px solid #ccc;padding:10px;white-space:pre">${lines}${txt.length > keep.length ? '<div style="color:#777">… ' + (txt.length - keep.length) + ' other lines not shown (full response in calls.json)</div>' : ''}</div></div>
  <style>.hl{background:#d1fadf;outline:2px solid #16a34a;font-weight:bold}</style></body></html>`;
  await pg.setViewportSize({ width: 1440, height: 300 }); await pg.setContent(html); const h = await pg.evaluate(() => document.body.scrollHeight); await pg.setViewportSize({ width: 1440, height: Math.min(Math.max(h + 10, 300), 3000) });
  const f = `${dir}Screenshot-${n}-${tag}.png`; await pg.screenshot({ path: f, fullPage: true }); return f; }
const T = {}; const want = (i) => !ONLY.length || ONLY.includes(String(i));
const run = async (item, fn) => { if (!want(item)) return; const dir = `ev/${item}/`; fs.mkdirSync(dir, { recursive: true }); const F = { item, calls: [] }; try { await fn(dir, F); } catch (e) { F.ERR = String(e).slice(0, 400); } fs.writeFileSync(dir + 'calls.json', JSON.stringify(F, null, 1)); T[item] = F.ERR || 'ok'; console.log(item, F.ERR || 'ok'); };
const has = (j, s) => JSON.stringify(j).includes(s);
// ---- 296830 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296830, async (dir, F) => { await cust('BT-S19-7 Branch'); await cust('BT-S19-7 Payer'); await cust('BT-S19-7 Solo');
  const A = await job('BT-S19-7a', 'BT-S19-7 Branch', 'BT-S19-7 Payer', 'invoiced'); const Bj = await job('BT-S19-7b', 'BT-S19-7 Solo', null, 'estimate'); F.seed = { A, B: Bj, ids: { branch: S['BT-S19-7 Branch'].id, payer: S['BT-S19-7 Payer'].id, solo: S['BT-S19-7 Solo'].id } };
  const c1 = await api('GET', `/work-orders/${A.id}`); const c2 = await api('GET', `/invoices/${A.invoice_id}`); const c3 = await api('GET', `/work-orders/${Bj.id}`); F.calls.push(c1, c2, c3);
  await pic(dir, 1, 'wo-a', `Step 1 - work order ${A.number} (BT-S19-7a)`, c1, ['bill_to_company_id', S['BT-S19-7 Branch'].id, 'BT-S19-7 Branch'], `Payer id ${S['BT-S19-7 Payer'].id} · Branch id ${S['BT-S19-7 Branch'].id}`);
  await pic(dir, 2, 'inv-a', `Step 2 - invoice of work order ${A.number}`, c2, ['bill_to_company_id', 'BT-S19-7 Payer', 'BT-S19-7 Branch'], `Payer id ${S['BT-S19-7 Payer'].id} · Branch id ${S['BT-S19-7 Branch'].id}`);
  await pic(dir, 3, 'wo-b', `Step 3 - work order ${Bj.number} (BT-S19-7b, bills itself)`, c3, ['bill_to_company_id', S['BT-S19-7 Solo'].id, 'BT-S19-7 Solo'], `Solo id ${S['BT-S19-7 Solo'].id}`); });
// ---- 296831 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296831, async (dir, F) => { await cust('BT-S19-8 Branch'); await cust('BT-S19-8 Payer'); const P = S['BT-S19-8 Payer'].id;
  const A = await job('BT-S19-8a', 'BT-S19-8 Branch', 'BT-S19-8 Payer', 'invoiced'); const Bj = await job('BT-S19-8b', 'BT-S19-8 Branch', null, 'invoiced'); const C = await job('BT-S19-8c', 'BT-S19-8 Payer', null, 'invoiced'); F.seed = { A, B: Bj, C, payer: P };
  const c1 = await api('GET', `/work-orders?bill_to_company_id=${P}&limit=100`); const c2 = await api('GET', `/invoices?bill_to_company_id=${P}&limit=100`); const c3 = await api('GET', '/work-orders?bill_to_company_id=abc'); const c4 = await api('GET', '/invoices?bill_to_company_id=abc'); F.calls.push(c1, c2, c3, c4);
  F.check = { s1: { a: has(c1.j, A.id), b: has(c1.j, Bj.id), c: has(c1.j, C.id) }, s2: { a: has(c2.j, A.invoice_id), b: has(c2.j, Bj.invoice_id), c: has(c2.j, C.invoice_id) } };
  await pic(dir, 1, 'wo-list', 'Step 1 - work order list, Bill To filter = BT-S19-8 Payer', c1, [A.id, C.id, A.number, C.number], `In the list? BT-S19-8a ${A.number}: ${F.check.s1.a} · BT-S19-8b ${Bj.number}: ${F.check.s1.b} · BT-S19-8c ${C.number}: ${F.check.s1.c}`);
  await pic(dir, 2, 'inv-list', 'Step 2 - invoice list, Bill To filter = BT-S19-8 Payer', c2, [A.invoice_id, C.invoice_id, A.number, C.number], `In the list? ${A.number}'s invoice: ${F.check.s2.a} · ${Bj.number}'s: ${F.check.s2.b} · ${C.number}'s: ${F.check.s2.c}`);
  await pic(dir, 3, 'wo-abc', 'Step 3 - work order list, Bill To filter = "abc"', c3, ['bill_to_company_id', 'error', 'message']); await pic(dir, 4, 'inv-abc', 'Step 4 - invoice list, Bill To filter = "abc"', c4, ['bill_to_company_id', 'error', 'message']); });
// ---- 296832 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296832, async (dir, F) => { await cust('BT-S19-9 Branch'); await cust('BT-S19-9 Payer'); const Br = S['BT-S19-9 Branch'].id, P = S['BT-S19-9 Payer'].id;
  const A = await job('BT-S19-9a', 'BT-S19-9 Branch', 'BT-S19-9 Payer', 'invoiced'); const Bj = await job('BT-S19-9b', 'BT-S19-9 Branch', null, 'invoiced'); const C = await job('BT-S19-9c', 'BT-S19-9 Payer', null, 'invoiced'); F.seed = { A, B: Bj, C };
  const c1 = await api('GET', `/customers/${Br}/invoices?limit=100`); const c2 = await api('GET', `/customers/${P}/invoices?limit=100`); F.calls.push(c1, c2);
  F.check = { s1: { a: has(c1.j, A.invoice_id), b: has(c1.j, Bj.invoice_id) }, s2: { c: has(c2.j, C.invoice_id), a: has(c2.j, A.invoice_id) } };
  await pic(dir, 1, 'branch', 'Step 1 - invoices of customer BT-S19-9 Branch', c1, [A.invoice_id, Bj.invoice_id, A.number, Bj.number], `Listed? ${A.number} (billed to the payer): ${F.check.s1.a} · ${Bj.number}: ${F.check.s1.b}`);
  await pic(dir, 2, 'payer', 'Step 2 - invoices of customer BT-S19-9 Payer', c2, [C.invoice_id, C.number, A.number], `Listed? ${C.number}: ${F.check.s2.c} · ${A.number}: ${F.check.s2.a}`); });
// ---- 296835 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296835, async (dir, F) => { await cust('BT-S19-11 Payer'); await cust('BT-S19-11 Other'); await cust('BT-S19-11 Branch', S['BT-S19-11 Payer'].id);
  const W = await job('BT-S19-11', 'BT-S19-11 Branch', 'BT-S19-11 Payer', 'estimate'); F.seed = { W, payer: S['BT-S19-11 Payer'].id, other: S['BT-S19-11 Other'].id, branch: S['BT-S19-11 Branch'].id };
  const c1 = await api('PATCH', `/work-orders/${W.id}`, { bill_to_company_id: S['BT-S19-11 Other'].id }); const c2 = await api('GET', `/work-orders/${W.id}`); const c3 = await api('GET', `/customers/${S['BT-S19-11 Branch'].id}`); F.calls.push(c1, c2, c3);
  F.check = { s3HasPayer: has(c3.j, S['BT-S19-11 Payer'].id) || has(c3.j, 'BT-S19-11 Payer') };
  await pic(dir, 1, 'patch', 'Step 1 - update work order BT-S19-11 with bill_to_company_id = BT-S19-11 Other', c1, ['bill_to_company_id', 'error', 'message', S['BT-S19-11 Payer'].id, S['BT-S19-11 Other'].id], `Other id ${S['BT-S19-11 Other'].id} · Payer id ${S['BT-S19-11 Payer'].id}`);
  await pic(dir, 2, 'get', 'Step 2 - work order BT-S19-11 after the update', c2, ['bill_to_company_id', 'BT-S19-11 Branch', S['BT-S19-11 Branch'].id], `Payer id ${S['BT-S19-11 Payer'].id} · Branch id ${S['BT-S19-11 Branch'].id}`);
  await pic(dir, 3, 'customer', 'Step 3 - customer BT-S19-11 Branch', c3, ['BT-S19-11 Branch', '"id"'], `Holds the payer's id or name anywhere? ${F.check.s3HasPayer}`); });
// ---- 296836 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296836, async (dir, F) => { await cust('BT-S19-12 Payer'); await cust('BT-S19-12 Branch', S['BT-S19-12 Payer'].id);
  if (!S['BT-S19-12 Unit']) { const as = await asset(a, S['BT-S19-12 Branch'].id, 'BT-S19-12 Unit'); S['BT-S19-12 Unit'] = as; save(); }
  const loc = (await api('GET', '/locations')).j; const fw = (loc?.data || []).find((x) => /Fort Worth/.test(x.name)); F.location = fw && { id: fw.id, name: fw.name };
  const c1 = await api('POST', '/work-orders', { location_id: fw?.id, company_id: S['BT-S19-12 Branch'].id, vehicle_id: S['BT-S19-12 Unit'].vehicle_id }); const nid = c1.j?.data?.id || c1.j?.id; S.s19_12_new = nid; save();
  const c2 = await api('GET', `/work-orders/${nid}`); F.calls.push(c1, c2); F.newNumber = c2.j?.data?.number || c2.j?.data?.display_number;
  await pic(dir, 1, 'create', 'Step 1 - create a work order for BT-S19-12 Branch on BT-S19-12 Unit', c1, ['"id"', 'number', 'bill_to_company_id']);
  await pic(dir, 2, 'get', 'Step 2 - the new work order', c2, ['bill_to_company_id', 'BT-S19-12 Branch', S['BT-S19-12 Branch'].id], `Payer id ${S['BT-S19-12 Payer'].id} · Branch id ${S['BT-S19-12 Branch'].id}`);
  const u = await ui(); u.test(296836, true); await u.openJob(`/workorders/${nid}`); await u.snap('wo', [{ loc: u.p.getByText('BT-S19-12 Branch').first(), text: 'The new work order is for BT-S19-12 Branch' }], `Step 3 - the new work order ${F.newNumber || ''} in ShopView`);
  const cardHdr = u.p.locator('.q-card').filter({ hasText: 'BT-S19-12 Branch' }).first(); await cardHdr.click().catch(() => {}); await u.p.waitForTimeout(1500);
  const bt = u.p.getByText('Bill To', { exact: true }).first(); F.cardText = (await u.body()).slice(0, 1500);
  await u.snap('card', [{ loc: bt, text: 'Bill To field' }, { loc: u.p.getByText('BT-S19-12 Payer').first(), text: 'reads BT-S19-12 Payer' }], 'Step 4 - the Customer card expanded'); await u.close?.(); });
// ---- 296837 ----------------------------------------------------------------------------------------------------------------------------------------
await run(296837, async (dir, F) => { for (const n of ['BT-S19-13 Branch', 'BT-S19-13 Payer', 'BT-S19-13 Other']) { await cust(n); if (!S[n].contact) { const c = await namedContact(a, S[n].id, n.replace('BT-S19-13 ', 'BT-S19-13 '), 'Contact'); S[n].contact = c.id; save(); } }
  const W = await job('BT-S19-13', 'BT-S19-13 Branch', 'BT-S19-13 Payer', 'estimate'); F.seed = { W, contacts: { branch: S['BT-S19-13 Branch'].contact, payer: S['BT-S19-13 Payer'].contact, other: S['BT-S19-13 Other'].contact } };
  const c1 = await api('PATCH', `/work-orders/${W.id}`, { authorizer_contact_id: S['BT-S19-13 Payer'].contact }); const c2 = await api('GET', `/work-orders/${W.id}`);
  const c3 = await api('PATCH', `/work-orders/${W.id}`, { authorizer_contact_id: S['BT-S19-13 Other'].contact }); const c4 = await api('GET', `/work-orders/${W.id}`); F.calls.push(c1, c2, c3, c4);
  const P = S['BT-S19-13 Payer'].contact; await pic(dir, 1, 'payer', 'Step 1 - set the authorizer to BT-S19-13 Payer Contact', c1, ['authorizer', P, 'error'], `Payer Contact id ${P}`);
  await pic(dir, 2, 'get1', 'Step 2 - work order BT-S19-13', c2, ['authorizer', P], `Payer Contact id ${P}`);
  await pic(dir, 3, 'other', 'Step 3 - set the authorizer to BT-S19-13 Other Contact', c3, ['authorizer', 'error', 'message', 'detail'], `Other Contact id ${S['BT-S19-13 Other'].contact}`);
  await pic(dir, 4, 'get2', 'Step 4 - work order BT-S19-13 again', c4, ['authorizer', P], `Payer Contact id ${P}`); });
// ---- 296833: the changelog, in the browser ---------------------------------------------------------------------------------------------------------
await run(296833, async (dir, F) => { const u = await ui(); u.test(296833, true); await u.s.go('/api-docs'); await u.p.waitForTimeout(5000); F.docs = (await u.body()).slice(0, 3000);
  await u.snap('docs', [], 'The Public API documentation page'); const ch = u.p.getByText(/changelog/i).first(); F.hasChangelogLink = await ch.count();
  if (F.hasChangelogLink) { await ch.click().catch(() => {}); await u.p.waitForTimeout(4000); F.changelog = (await u.body()).slice(0, 4000); await u.snap('changelog', [{ loc: u.p.getByText(/bill.to/i).first(), text: 'Bill To entry' }], 'Step 1 - the Public API changelog'); }
  await u.close?.(); });
await br.close(); console.log(JSON.stringify(T)); process.exit(0);
