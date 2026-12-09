// Read only: in the sandbox, open Settings -> Switch company and list the companies offered; if "STAGING Canada" is there, switch to it,
// then verify the link by searching already-sent Staging Heavy Duty - 9919 invoice numbers (S2-…), then S2-43583.
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = 's04'; fs.mkdirSync(OUT, { recursive: true }); const R = {};
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ storageState: '/tmp/qbo/state-sandbox.json', viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
const page = await ctx.newPage(); let n = 0;
const T = s => (s || '').replace(/\s+/g, ' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').trim();
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(10000);
await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 1500 }).catch(() => {});
await page.locator('[aria-label*="Settings" i], button:has(svg[aria-label*="Settings" i])').first().click({ timeout: 10000 }).catch(e => console.log('GEAR', e.message.slice(0, 80))); await page.waitForTimeout(2500);
let t = await shot('gear'); const i = t.indexOf('Switch'); console.log('GEAR MENU', i >= 0 ? t.slice(i - 100, i + 200) : t.slice(0, 300));
const sw = page.getByText(/Switch company/i).first(); if (await sw.count()) { await sw.click(); await page.waitForTimeout(8000); t = await shot('switch-company'); R.switchPage = t.slice(0, 1500); console.log('SWITCH PAGE', page.url().slice(0, 120), t.slice(0, 1200)); }
fs.writeFileSync(OUT + '/result.json', JSON.stringify(R, null, 1)); await ctx.storageState({ path: '/tmp/qbo/state-sandbox.json' }); await browser.close();
