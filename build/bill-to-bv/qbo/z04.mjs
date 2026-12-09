// READ-ONLY: top search -> invoice result -> invoice page (customer field); invoices list Date filter options. Nothing saved.
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z04');
const step = async (n, fn) => { try { await fn(); } catch (e) { console.log('FAIL', n, e.message.split('\n')[0]); await shot('FAIL-' + n).catch(()=>{}); } };
const go = async (u) => { await page.goto('https://sandbox.qbo.intuit.com' + u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000); await page.getByRole('button',{name:'I Understand'}).click({timeout:2000}).catch(()=>{}); };
await step('open', async () => { await go('/app/homepage'); await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.keyboard.type('1037'); await page.waitForTimeout(5000);
  await page.getByText('Sonnenschein Family Store', { exact: true }).first().click(); await page.waitForTimeout(12000); console.log('INVURL', page.url()); const t = await shot('invoice');
  console.log('LABELS', JSON.stringify((await page.locator('label:visible').allInnerTexts()).map(s=>s.trim()).filter(Boolean).slice(0,30)));
  console.log('INPUTS', JSON.stringify(await page.locator('input:visible').evaluateAll(es=>es.slice(0,20).map(e=>[e.getAttribute('aria-label')||e.placeholder||'',e.value])))); console.log('TXT', t.slice(0,800)); });
await step('datefilter', async () => { await go('/app/invoices'); await page.locator('text=Last 3 months').first().click(); await page.waitForTimeout(1500); await shot('date-options'); console.log('DATEOPTS', JSON.stringify((await page.locator('[role=option]:visible, li:visible').allInnerTexts()).map(s=>s.trim()).filter(Boolean).slice(0,30))); });
await browser.close();
