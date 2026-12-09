// READ-ONLY: customer page tabs, invoices list + invoice page, Sales & Get Paid submenu, the top search with an invoice number.
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z03');
const step = async (n, fn) => { try { await fn(); } catch (e) { console.log('FAIL', n, e.message.split('\n')[0]); await shot('FAIL-' + n).catch(()=>{}); } };
const go = async (u) => { await page.goto('https://sandbox.qbo.intuit.com' + u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000); await page.getByRole('button',{name:'I Understand'}).click({timeout:2000}).catch(()=>{}); };
const vis = async (sel) => JSON.stringify((await page.locator(sel).allInnerTexts()).map(s=>s.trim()).filter(Boolean).slice(0,50));
await step('salesmenu', async () => { await go('/app/homepage'); await page.getByText('Sales & Get Paid', { exact: true }).first().click(); await page.waitForTimeout(1500); console.log('SALESMENU', await vis('nav a:visible, [role=navigation] a:visible')); });
await step('customer', async () => { await go('/app/customers'); await page.locator('input[placeholder="Search"]').fill('Cool Cars'); await page.waitForTimeout(3000); await page.getByText('Cool Cars', { exact: true }).first().click(); await page.waitForTimeout(9000); console.log('CUSTURL', page.url()); await shot('customer-page'); console.log('CTABS', await vis('[role=tab]:visible, button:visible')); });
let invNo = null;
await step('invoices', async () => { await go('/app/invoices'); await shot('invoices'); console.log('HEAD', await vis('th:visible, [role=columnheader]:visible'));
  const row = page.locator('tbody tr, [role=row]').nth(1); console.log('ROW1', (await row.innerText()).replace(/\s+/g,' ').slice(0,200)); });
await step('invoice', async () => { await page.locator('tbody tr, [role=row]').nth(1).locator('td, [role=cell]').nth(2).click({ timeout: 10000 }); await page.waitForTimeout(10000); console.log('INVURL', page.url()); const t = await shot('invoice'); console.log('INVTXT', t.slice(0,900)); });
await step('search', async () => { await go('/app/homepage'); await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.waitForTimeout(1500); await page.keyboard.type('1037'); await page.waitForTimeout(5000); const t = await shot('top-search'); console.log('SRCH', t.slice(0,600)); });
await browser.close();
