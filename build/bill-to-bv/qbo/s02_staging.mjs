// Read only, CAN Staging: search the contact "Test-SV-12289 BT-REL-11 Customer" and any "Test-SV-12289"; list the newest invoices (all dates, by last modified).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = 's02'; fs.mkdirSync(OUT, { recursive: true }); const R = {};
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ storageState: '/tmp/qbo/state-staging.json', viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
const page = await ctx.newPage(); let n = 0;
const T = s => (s || '').replace(/\s+/g, ' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').trim();
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
const go = async u => { await page.goto('https://qbo.intuit.com' + u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(10000); await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 1500 }).catch(() => {}); };
await go('/app/homepage'); let t = await shot('home'); console.log('COMPANY', t.slice(20, 60), page.url().slice(0, 60));
for (const q of ['Test-SV-12289 BT-REL-11', 'Test-SV-12289', 'S2-435']) { await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.keyboard.press('Control+A'); await page.keyboard.type(q); await page.waitForTimeout(6000); const b = T(await page.locator('body').innerText()); const i = b.search(/Transactions|Customers|Contacts/); console.log('Q', q, '=>', i >= 0 ? b.slice(i, i + 500) : 'nothing'); await shot('q-' + q.replace(/\W+/g, '_')); await page.keyboard.press('Escape'); await page.waitForTimeout(800); }
await go('/app/invoices'); await page.locator('text=Last 3 months').first().click().catch(() => {}); await page.waitForTimeout(1500); await page.getByText(/^All dates$|^All$/).first().click().catch(() => {}); await page.waitForTimeout(6000);
t = await shot('invoices'); const i = t.indexOf('DATE'); console.log('INVOICES', t.slice(i, i + 1500));
await browser.close();
