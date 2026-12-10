// stg_qbfirst.mjs — 10 Dec 2026 (QA lead: a fault not caused by Bill To is filed as a regular Bug with steps and pictures from Staging/production only):
// reproduce on STAGING (app.staging.shopview.com, Staging Heavy Duty - 9919 → QuickBooks sandbox "STAGING Canada") the first QuickBooks send of an invoice
// for a BRAND-NEW customer failing with "An application error has occurred while processing your request : System Failure Error: {0}." and the row's
// Export sending it. Set-up (customer, unit, work order, one $50 line, Complete) through the API; Create Invoice, the report and Export ON SCREEN.
// Session: /tmp/qa-cookies/staging-full.json (testing-tools/stg_session.mjs). Pictures + marks → ev/stgqb<N>/ (annotate.py). Usage: N=1 node stg_qbfirst.mjs
import { stgStart } from '../../credit-terms/run66/stglib.mjs'; import { customer, asset, workOrder, fixedLine, completeLines } from './btapi.mjs'; import fs from 'fs';
process.env.DPR = '2'; const item = 'stgqb' + (process.env.N || '1'); const dir = new URL(`./ev/${item}/`, import.meta.url).pathname; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
const S = await stgStart(dir + 'raw'); const p = S.page; const s = { call: (pa, b, m) => S.call(pa, b, m || (b === undefined ? 'GET' : 'POST')) };
const facts = { where: S.where, signedIn: S.signedIn }; const F = (k, v) => { facts[k] = v; fs.writeFileSync(dir + 'facts.json', JSON.stringify(facts, null, 1)); console.log(item, k, JSON.stringify(v).slice(0, 300)); };
let n = 0; const marks = []; const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 4000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
const snap = async (tag, m, title) => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(600); const mk = []; for (const x of m) { const b = await box(x.loc); mk.push(b ? { b, kind: x.kind || 'good', text: x.text } : { b: null, kind: x.kind || 'good', text: x.text, missing: true }); }
  await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); };
const name = process.env.CUST_NAME || ('ZZ QB First Send ' + new Date().toISOString().slice(5, 16).replace(/\D/g, ''));
const c = process.env.CUST_ID ? { id: process.env.CUST_ID, status: 'existing (control: already in QuickBooks)' } : await customer(s, name); const a = await asset(s, c.id, 'ZZQB ' + (Date.now() % 1e5)); const w = await workOrder(s, c.id, a.vehicle_id, a.contact_id, S.where.id);
F('setup', { name, cid: c.id, customer: c.status, asset: a.st, wo: [w.status, w.err, w.number], line: await fixedLine(s, w.id, '50'), complete: await completeLines(s, w.id) });
const qbCust = await s.call('/api/bookkeeping/integration'); F('qbConnected', { status: qbCust.status, customers: (qbCust.j?.data?.options?.customers || []).length });
await p.goto(`https://${S.HOST}/workorders/${w.id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
const ci = p.locator('button:visible', { hasText: 'Create Invoice' }).first(); await snap('finance', [{ loc: ci, text: '"Create Invoice"' }], `Staging: work order for the new customer "${name}", Finance tab`);
await ci.click(); await p.waitForTimeout(8000); for (let j = 0; j < 3 && await p.locator('.q-dialog:visible').count(); j++) { await p.keyboard.press('Escape'); await p.waitForTimeout(1000); }
const v = (await s.call('/api/work-orders/view/' + w.id)).j?.data; const num = v?.work_order?.display_number || v?.display_number; F('invoice', { num, status: v?.work_order?.status || v?.status, at: new Date().toISOString() });
await p.reload(); await p.waitForTimeout(6000); await p.locator('.q-tab', { hasText: 'Finance' }).first().click().catch(() => {}); await p.waitForTimeout(4000);
await snap('invoiced', [{ loc: p.locator('main').getByText(/^Invoiced$/).first(), text: `Invoiced: ${num}` }], `Staging: invoice ${num} created`);
const ux = async () => ((await s.call('/api/bookkeeping/unexported-items?page=1&per_page=100')).j?.data?.collection || []).filter((y) => y.number === num || (y.errorMessage || '').includes(num) || y.customer === name).map((y) => ({ id: y.id, type: y.type, number: y.number, customer: y.customer, reason: y.errorMessage }));
let rows = []; for (let t = 0; t < 12; t++) { rows = await ux(); if (rows.length) break; await p.waitForTimeout(10000); } F('ux1', rows);
await p.goto(`https://${S.HOST}/reports/unexported-items`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(8000);
const tr = p.locator('main tr').filter({ hasText: new RegExp(`Invoice Create\\s*${num}`) }).first(); await tr.scrollIntoViewIfNeeded().catch(() => {});
await snap('unexported-1', [{ loc: tr, kind: rows.length ? 'bad' : 'good', text: rows.length ? `${num}: "${(rows[0].reason || '').slice(0, 70)}"` : `${num} not listed` }], `Staging: Reports → QB Unexported after Create Invoice`);
if (rows.length) { const b = tr.locator('button').filter({ hasText: /^\s*Export\s*$/ }).first(); await snap('export', [{ loc: b, text: '"Export" pressed' }], `Staging: the row's "Export" button`); await b.click(); await p.waitForTimeout(12000);
  let after = []; for (let t = 0; t < 9; t++) { after = await ux(); if (!after.length) break; await p.waitForTimeout(10000); } F('ux2', after);
  await p.reload(); await p.waitForTimeout(8000); const tr2 = p.locator('main tr').filter({ hasText: new RegExp(`Invoice Create\\s*${num}`) });
  await snap('unexported-2', [{ loc: (await tr2.count()) ? tr2.first() : p.locator('main table').first(), kind: (await tr2.count()) ? 'bad' : 'good', text: (await tr2.count()) ? `${num} still listed` : `${num} no longer listed: sent` }], 'Staging: QB Unexported after pressing "Export" once more'); }
F('done', true); await S.close(); process.exit(0);
