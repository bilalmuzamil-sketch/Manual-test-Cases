// s06_astoday.mjs — 15 Dec 2026, Rule 160 (QA lead: every test that needs before/after data has it from STAGING before the feature is deployed there).
// Staging has no Bill To yet (billto_on_staging.sh). Captures TODAY's behaviour for the run-62 tests whose expected result says "as today":
//  B1 (296672 296675 296678 296679 296686 296717 296726 296727 296760 396670 296789 — PRD S6-N1/S11-R1): an INVOICED work order offers no Change Customer;
//     Reverse removes the invoice and the work order goes back to Complete, where Change Customer is offered.
//  B2 (296703 296711 — S7-N4): a customer on Credit Hold: no Credit Hold banner on its INVOICED work order; the banner on its Complete one (control).
//  B3 (296729 296907 296914 — S8: "Remit Payment To prints only when the location has a Remit To set, as today"): each location's Remit To setting and
//     the printed address row of an invoice from a location WITH and one WITHOUT a Remit To.
// Records "Test-SV-12289 BT-AT-<n> …" at Staging Lethbridge - 4310 (f8a8b802), made with the app's own calls (btapi helpers). Output s06/ (out.json + pictures).
import { session, APP, API } from './stgapi.mjs'; import { customer, asset, workOrder, makeComplete, invoiceWO, reverseInvoice, setCustomer, view } from '../run62/btapi.mjs';
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process';
const FW = 'f8a8b802-7780-4b16-bf10-343caeb616b2'; const O = new URL('./s06/', import.meta.url).pathname; fs.mkdirSync(O, { recursive: true });
const RF = O + 'records.json'; const R = fs.existsSync(RF) ? JSON.parse(fs.readFileSync(RF, 'utf8')) : {}; const saveR = () => fs.writeFileSync(RF, JSON.stringify(R, null, 1));
const a = await session('admin', FW); const o = { at: new Date().toISOString() }; const html = await (await fetch(APP + '/')).text(); o.version = (html.match(/name="app-version" content="([^"]+)"/) || [])[1];
const C = async (k, name, extra) => { if (!R[k]) { const r = await customer(a, name, null, extra); R[k] = { name, id: r.id, st: r.status }; saveR(); } return R[k]; };
const J = async (k, cust, unit, invoice) => { if (R[k]?.id) return R[k]; const as = await asset(a, cust.id, unit); const w = await workOrder(a, cust.id, as.vehicle_id, as.contact_id, FW); const x = { id: w.id }; x.cp = await makeComplete(a, w.id); if (invoice) x.inv = await invoiceWO(a, w.id); const v = await view(a, w.id); Object.assign(x, { number: v.display_number, status: v.status, invoice_id: x.inv?.invoice_id }); R[k] = x; saveR(); return x; };
// B1 / B2 records
const b1old = await C('b1old', 'Test-SV-12289 BT-AT-1 Old'); await C('b1new', 'Test-SV-12289 BT-AT-1 New'); const b1 = await J('b1wo', b1old, 'BT-AT-1 Unit', true);
const b2c = await C('b2c', 'Test-SV-12289 BT-AT-2 Hold'); const b2i = await J('b2inv', b2c, 'BT-AT-2 Unit A', true); const b2c2 = await J('b2comp', b2c, 'BT-AT-2 Unit B', false);
if (!R.b2hold) { R.b2hold = await setCustomer(a, b2c.id, b2c.name, { credit_term: 'Credit Hold', credit_limit: 0 }); saveR(); }
o.records = R;
// B3: locations' Remit To
const wp = await a.call('/api/workplaces'); o.locations = (wp.j?.data?.collection || []).map((w) => ({ id: w.id, name: w.name, remit_to: w.remit_to, remit_to_type: w.remit_to_type, remitToAddress: !!w.remitToAddress }));
o.design = (await a.call('/api/organizations/invoice-settings/view')).j?.data?.documentDesign;
const pdf = async (inv_id, loc, tag) => { const x = await fetch(`https://${API}/api/invoices/preview?invoice_id=${inv_id}&type=pdf&isEstimate=0&includeDeclined=0`, { headers: { Cookie: a.cookie, Accept: 'application/pdf', 'x-location-id': loc, Origin: APP } }); const b = Buffer.from(await x.arrayBuffer()); const f = O + tag; fs.writeFileSync(f + '.pdf', b);
  try { execFileSync('pdftotext', ['-layout', f + '.pdf', f + '.txt']); execFileSync('pdftoppm', ['-r', '144', '-png', '-f', '1', '-l', '1', '-singlefile', f + '.pdf', f]); return (fs.readFileSync(f + '.txt', 'utf8').replace(/\s+/g, ' ').match(/ADDRESSES.{0,300}/i) || ['(no ADDRESSES row)'])[0]; } catch (e) { return 'ERR ' + b.slice(0, 60).toString(); } };
o.b3 = { fw: { loc: o.locations.find((l) => l.id === FW), addr: await pdf(b1.invoice_id, FW, 'B3-fw-invoice') } };
// B1 pictures before Reverse: invoiced work order (Change Customer offered?) and the Finance tab menu
process.env.QAFILE = '/tmp/qa-cookies/staging-host.json'; process.env.CK = 'sv_sso_session'; process.env.DPR = '2'; process.env.TZID = 'America/Edmonton'; const s = await qaStart(O + 'raw/'); const p = s.page;
await p.evaluate(async ([api, fw]) => { await fetch(api + '/api/quick-login', { method: 'POST', credentials: 'include', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ key: 'admin' }) }); await fetch(api + '/api/iam/change-location', { method: 'POST', credentials: 'include', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ workplace_id: fw, workplace_timezone: 'America/Edmonton' }) }); }, [`https://${API}`, FW]).catch(() => {});
const shot = async (tag) => { await p.screenshot({ path: O + tag + '.png' }); };
const openWO = async (id) => { await p.goto(`${APP}/workorders/${id}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000); for (let i = 0; i < 2; i++) { const nl = p.locator('.q-dialog:visible'); if (await nl.count()) { await nl.locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await p.waitForTimeout(800); } } };
const ccCount = () => p.locator('[data-test-id="customer_card_change_action"]').count();
const mainTxt = async () => (await p.locator('main').innerText().catch(() => '')).replace(/\s+/g, ' ');
await openWO(b1.id); o.b1 = { invoiced: { changeCustomer: await ccCount(), status: ((await mainTxt()).match(/\b(Invoiced|Paid|Complete)\b/) || [])[1] } }; await shot('B1-1-invoiced-card');
await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); await p.locator('main button').filter({ hasText: /^more_vert$/ }).last().click().catch(() => {}); await p.waitForTimeout(1500);
o.b1.financeMenu = (await p.locator('.q-menu:visible .q-item').allInnerTexts().catch(() => [])).map((t) => t.replace(/\s+/g, ' ').trim()); await shot('B1-2-finance-menu'); await p.keyboard.press('Escape');
if (!R.b1rev) { R.b1rev = await reverseInvoice(a, b1.invoice_id); saveR(); } await p.waitForTimeout(3000);
await openWO(b1.id); o.b1.afterReverse = { changeCustomer: await ccCount(), status: ((await mainTxt()).match(/\b(Invoiced|Paid|Complete)\b/) || [])[1], view: (await view(a, b1.id)).status }; await shot('B1-3-after-reverse-card');
// B2 pictures: invoiced vs Complete work order of a Credit Hold customer
for (const [k, w] of [['invoiced', b2i], ['complete', b2c2]]) { await openWO(w.id); const t = await mainTxt(); (o.b2 ||= {})[k] = { number: w.number, banner: (t.match(/This customer is on Credit Hold!|Credit Hold[^.]{0,80}/) || [])[0] || null }; await shot('B2-' + k); }
const cv = await a.call('/api/customers/view/' + b2c.id); o.b2.term = JSON.stringify(cv.j).match(/"credit_term":"[^"]*"/)?.[0];
fs.writeFileSync(O + 'out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ version: o.version, b1: o.b1, b2: o.b2, b3: o.b3, design: o.design, locs: o.locations.map((l) => [l.name, l.remit_to_type, l.remit_to]) }, null, 1).slice(0, 4000)); await s.close?.(); process.exit(0);
