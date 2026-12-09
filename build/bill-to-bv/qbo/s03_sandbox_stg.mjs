// QA lead 9 Dec 2026 (corrected): Staging Heavy Duty - 9919 -> sandbox.qbo.intuit.com, company "STAGING Canada". Read only:
// open the sandbox with this machine's signed-in Intuit session, switch company to STAGING Canada, search a few already-sent 9919 numbers
// (S2-…) to verify the link, then S2-43583. Dumps go to s03/ (git-ignored if they show the email).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = 's03'; fs.mkdirSync(OUT, { recursive: true });
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ storageState: '/tmp/qbo/state-staging.json', viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
const page = await ctx.newPage(); let n = 0;
const T = s => (s || '').replace(/\s+/g, ' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').trim();
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('GOTO', e.message)); await page.waitForTimeout(12000);
let t = await shot('sandbox-home'); console.log('URL', page.url().slice(0, 140)); console.log('TOP', t.slice(0, 160));
if (/accounts\.intuit|sign-in/.test(page.url())) { console.log('NOT SIGNED IN TO SANDBOX'); await browser.close(); process.exit(2); }
await ctx.storageState({ path: '/tmp/qbo/state-sandbox.json' }); fs.chmodSync('/tmp/qbo/state-sandbox.json', 0o600);
await browser.close();
