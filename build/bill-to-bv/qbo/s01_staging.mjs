// QA lead 9 Dec 2026: staging's QuickBooks = qbo.intuit.com, company "STAGING Canada" (Staging Heavy Duty - 9919). Read only:
// company name, then the already-exported invoice S2-43583 (ShopView: Dec 9, 2026, $115.50, "Test-SV-12289 BT-REL-11 Customer") to confirm
// the link independently, then its customer, amount, date and audit history (last changed).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = 's01'; fs.mkdirSync(OUT, { recursive: true }); const R = {};
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
await ctx.addCookies(JSON.parse(fs.readFileSync('/tmp/qbo/cookies-staging.json', 'utf8')));
const page = await ctx.newPage(); let n = 0;
const T = s => (s || '').replace(/\s+/g, ' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').trim();
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); console.log(name, page.url().slice(0, 120)); return t; };
await page.goto('https://qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('GOTO', e.message)); await page.waitForTimeout(12000);
await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 2000 }).catch(() => {});
let t = await shot('home'); R.homeUrl = page.url(); R.company = t.slice(0, 160); console.log('HOME', t.slice(0, 200));
if (/sign-in|accounts\.intuit/.test(page.url())) { fs.writeFileSync(OUT + '/result.json', JSON.stringify(R, null, 1)); await browser.close(); process.exit(2); }
await ctx.storageState({ path: '/tmp/qbo/state-staging.json' }); fs.chmodSync('/tmp/qbo/state-staging.json', 0o600);
const search = async q => { await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.keyboard.press('Control+A'); await page.keyboard.type(q); await page.waitForTimeout(6000); const b = T(await page.locator('body').innerText()); const i = b.indexOf('Transactions'); return i >= 0 ? b.slice(i, i + 400) : 'NO TRANSACTIONS BLOCK'; };
R.search_S2_43583 = await search('S2-43583'); console.log('SEARCH S2-43583', R.search_S2_43583); await shot('search');
const row = page.getByText(/^Invoice$/).first(); const hit = page.locator('text=S2-43583').first();
if (await hit.count()) { await hit.click(); await page.waitForTimeout(12000); t = await shot('invoice'); R.invoiceUrl = page.url();
  R.fields = await page.locator('input:visible').evaluateAll(es => es.slice(0, 25).map(e => [e.getAttribute('aria-label') || e.placeholder || e.name || '', e.value]));
  console.log('FIELDS', JSON.stringify(R.fields).slice(0, 900)); R.invoiceText = t.slice(0, 1500);
  const more = page.getByRole('button', { name: /^More$/ }).first(); if (await more.count()) { await more.click(); await page.waitForTimeout(1500); const au = page.getByText(/Audit history/i).first(); if (await au.count()) { await au.click(); await page.waitForTimeout(8000); t = await shot('audit'); R.audit = t.slice(0, 2000); console.log('AUDIT', t.slice(0, 800)); } } }
fs.writeFileSync(OUT + '/result.json', JSON.stringify(R, null, 1)); await browser.close();
