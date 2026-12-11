// s05_ah_dump.mjs — 11 Dec 2026: AccountingHub on Staging BEFORE Bill To arrives — every invoice and customer of the "Test-SV-12289" before-release
// records (invoice number, customer, subtotal, tax, total, paid, balance, status) read from the same calls the AccountingHub screens make
// (/api/accounting/invoices, /api/accounting/customers, paged). Read-only. Facts → s05/out.json.
import { session } from './stgapi.mjs'; import fs from 'fs';
const a = await session('admin'); const o = { at: new Date().toISOString(), invoices: [], customers: [], pages: {} };
const want = (x) => /Test-SV-12289/i.test(x.customer_name || x.name || x.display_name || '') || /^S-435(7[5-9]|8\d|9\d)$|^S-436(0[0-4])$|^P-2591$/.test(x.invoice_number || '');
for (const [k, path, key] of [['invoices', '/api/accounting/invoices?per_page=100&source%5B%5D=shopview&with_options=1', 'invoices'], ['customers', '/api/accounting/customers?per_page=100&with_options=1', 'customers']]) {
  for (let pg = 1; pg <= 80; pg++) { const r = await a.call(path + '&page=' + pg); const rows = r.j?.[key] || r.j?.data?.[key] || []; if (!rows.length) { o.pages[k] = pg - 1; break; }
    for (const x of rows.filter(want)) o[k].push(k === 'invoices' ? { number: x.invoice_number, customer: x.customer_name, date: x.invoice_date?.slice(0, 10), subtotal: x.subtotal, tax: x.tax_total, total: x.total, paid: x.amount_paid, balance: x.balance_due, status: x.status, shopview_id: x.shopview_id } : { name: x.name || x.display_name, balance: x.balance ?? x.open_balance ?? x.balance_due, keys: Object.keys(x).filter((y) => /bal|credit|total/i.test(y)) }); } }
fs.mkdirSync('s05', { recursive: true }); fs.writeFileSync('s05/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify({ pages: o.pages, inv: o.invoices.length, cust: o.customers.length })); for (const x of o.invoices) console.log(JSON.stringify(x).slice(0, 220)); for (const x of o.customers) console.log(JSON.stringify(x).slice(0, 220)); process.exit(0);
