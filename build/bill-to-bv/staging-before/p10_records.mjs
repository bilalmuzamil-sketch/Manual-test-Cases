// Make the straightforward release-day records on staging (Bill To not there yet), idempotent per key; read each back.
import { start } from './lib.mjs';
import { P, recs, kit, woFlow } from './common.mjs';
import fs from 'fs';
const OUT = 'p10'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, fld, pick, location, r } = K; const { REC, save } = recs(); const { customer, ensureAsset } = kit(K, REC, save); const W = woFlow(K);
console.log('LOCATION', await K.ensureLoc()); fs.mkdirSync('pdf', { recursive: true });
const pdf = async (name) => { const [dl] = await Promise.all([page.waitForEvent('download', { timeout: 30000 }), page.locator('main button:visible, main i').filter({ hasText: /^get_app$/ }).first().click()]); await dl.saveAs(`pdf/${name}.pdf`); console.log('PDF', name, dl.suggestedFilename()); return `pdf/${name}.pdf`; };
const invWO = async (key, custKey, title, amount, opts = {}) => { if (REC[key]?.invoiced === true) return; const cu = REC[custKey].url; await ensureAsset(cu); await K.ensureLoc();
  if (!REC[key]?.url) { const wo = await W.newWO(cu, title, amount); REC[key] = { url: wo }; save(); }
  await page.goto(REC[key].url); await page.waitForTimeout(4000); const t0 = T(await page.locator('main').innerText()); if (!/Closed |Create Invoice/.test(t0)) await W.complete();
  const t = await W.invoice(REC[key].url, opts.invoiceDate); Object.assign(REC[key], W.readInv(t), { invoiced: true }, { total: (t.match(/Total \$?([\d,.]+)/) || [])[1] }); save(); console.log('INV', key, JSON.stringify(REC[key])); await dump(key + '-finance', true);
  if (opts.pdf) { REC[key].pdf = await pdf(opts.pdf); save(); } };
// BT-REL-9 (10000767): an invoice that bills itself, PDF kept.
await step('rel9', async () => { await customer('rel9Customer', P + 'BT-REL-9 Payer', '4035550309'); await invWO('rel9WO', 'rel9Customer', P + 'BT-REL-9 line', '100', { pdf: 'BT-REL-9-invoice-before' }); });
// BT-REL-10 (10000785): two invoices for one customer (payment and credit are made in the next script).
await step('rel10', async () => { await customer('rel10Customer', P + 'BT-REL-10 Customer', '4035550310'); await invWO('rel10WO1', 'rel10Customer', P + 'BT-REL-10-1 line', '200'); });
// BT-REL-11 (10000846): an invoice for the QuickBooks check.
await step('rel11', async () => { await customer('rel11Customer', P + 'BT-REL-11 Customer', '4035550311'); await invWO('rel11WO', 'rel11Customer', P + 'BT-REL-11 line', '110', { pdf: 'BT-REL-11-invoice-before' }); });
// BT-REL-2 (10000878): invoice, PDF, totals; AR Aging is read in the next script.
await step('rel2', async () => { await customer('rel2Customer', P + 'BT-REL-2 Fleet', '4035550302'); await invWO('rel2WO', 'rel2Customer', P + 'BT-REL-2 line', '200', { pdf: 'BT-REL-2-invoice-before' }); });
// BT-REL-8 (10005194): customer with phone 555-0101 and invoice 8a.
await step('rel8', async () => { await customer('rel8Customer', P + 'BT-REL-8 Solo', '5550101'); await invWO('rel8aWO', 'rel8Customer', P + 'BT-REL-8a line', '80', { pdf: 'BT-REL-8a-invoice-before' }); });
// BT-REL-1 (10000877): an open work order left as an Estimate (line not approved).
await step('rel1', async () => { await customer('rel1Customer', P + 'BT-REL-1 Fleet', '4035550301'); await ensureAsset(REC.rel1Customer.url); if (!REC.rel1WO?.url) { REC.rel1WO = { url: await W.newWO(REC.rel1Customer.url, P + 'BT-REL-1 line', '150', false) }; save(); }
  const t = await W.finance(REC.rel1WO.url); REC.rel1WO.number = (t.match(/Work Order (\S+)/) || [])[1]; REC.rel1WO.total = (t.match(/Total \$?([\d,.]+)/) || [])[1]; REC.rel1WO.estimate = (t.match(/Estimate: (\S+)/) || [])[1]; save(); console.log('REL1', JSON.stringify(REC.rel1WO)); await dump('rel1-finance', true); });
// BT-REL-7 (10005193): a work order in Complete, not invoiced.
await step('rel7', async () => { await customer('rel7Customer', P + 'BT-REL-7 Solo', '4035550307'); await ensureAsset(REC.rel7Customer.url); if (!REC.rel7WO?.url) { REC.rel7WO = { url: await W.newWO(REC.rel7Customer.url, P + 'BT-REL-7 line', '70') }; save(); }
  await page.goto(REC.rel7WO.url); await page.waitForTimeout(4000); if (!/Closed |Create Invoice/.test(T(await page.locator('main').innerText()))) await W.complete();
  const t = await W.finance(REC.rel7WO.url); REC.rel7WO.number = (t.match(/Work Order (\S+)/) || [])[1]; REC.rel7WO.createInvoice = /Create Invoice/.test(t); REC.rel7WO.invoiced = /Invoice: /.test(t); save(); console.log('REL7', JSON.stringify(REC.rel7WO)); await dump('rel7-finance', true); });
console.log('LOCATION END', await location()); await r.browser?.close?.(); process.exit(0);
