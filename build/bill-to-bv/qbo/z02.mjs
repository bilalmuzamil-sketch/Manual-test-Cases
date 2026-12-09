// READ-ONLY: QuickBooks screens the Bill To tests name — customers list + search, a customer's page tabs, invoices list + search, an invoice's customer field, New customer form labels. Nothing is saved.
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z02');
const step = async (n, fn) => { try { await fn(); } catch (e) { console.log('FAIL', n, e.message.split('\n')[0]); await shot('FAIL-' + n).catch(()=>{}); } };
const go = async (u) => { await page.goto('https://sandbox.qbo.intuit.com' + u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000); };
const btns = async () => JSON.stringify((await page.locator('button:visible, a[role=tab]:visible, [role=tab]:visible').allInnerTexts()).map(s=>s.trim()).filter(Boolean).slice(0,60));
await step('nav', async () => { await go('/app/homepage'); console.log('LEFTNAV', JSON.stringify((await page.locator('nav a:visible, nav button:visible').allInnerTexts()).map(s=>s.trim()).filter(Boolean).slice(0,40))); });
await step('customers', async () => { await go('/app/customers'); await shot('customers'); console.log('CBTN', await btns());
  console.log('SEARCH PH', JSON.stringify(await page.locator('input:visible').evaluateAll(es=>es.map(e=>e.placeholder||e.getAttribute('aria-label')||'').filter(Boolean)))); });
let custUrl = null;
await step('customer', async () => { const a = page.locator('a[href*="customerdetail"], [data-testid*=customer] a, td a').first(); await a.click({ timeout: 15000 }); await page.waitForTimeout(9000); custUrl = page.url(); await shot('customer-page'); console.log('CUSTURL', custUrl); console.log('CTABS', await btns()); });
await step('invoices', async () => { await go('/app/invoices'); await shot('invoices'); console.log('IBTN', await btns());
  console.log('IN PH', JSON.stringify(await page.locator('input:visible').evaluateAll(es=>es.map(e=>e.placeholder||e.getAttribute('aria-label')||'').filter(Boolean)))); });
await step('invoice', async () => { const a = page.locator('a[href*="invoice?txnId"], td a').first(); const txt = await a.innerText().catch(()=> ''); await a.click({ timeout: 15000 }); await page.waitForTimeout(10000); console.log('INVURL', page.url(), 'clicked', txt); const t = await shot('invoice'); console.log('INVLABELS', JSON.stringify(await page.locator('label:visible').allInnerTexts().then(a=>a.map(s=>s.trim()).filter(Boolean).slice(0,40)))); console.log('INVTXT', t.slice(0,700)); });
await step('newcust', async () => { await go('/app/customers'); await page.getByRole('button', { name: /new customer/i }).first().click({ timeout: 15000 }); await page.waitForTimeout(5000); await shot('new-customer-form'); console.log('NCLABELS', JSON.stringify(await page.locator('label:visible').allInnerTexts().then(a=>a.map(s=>s.trim()).filter(Boolean).slice(0,40)))); });
await browser.close();
