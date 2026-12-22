// Ship To preparation, VIEW ONLY: the company-selection route; chooses the remembered account, then STOPS (no code sent, no password).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = process.env.OUT + '/intuit'; fs.mkdirSync(OUT, { recursive: true }); const HOST = process.env.QB_HOST || 'sandbox.qbo.intuit.com';
const ss = { lax: 'Lax', strict: 'Strict', no_restriction: 'None', none: 'None' };
const ck = JSON.parse(fs.readFileSync('/tmp/shipto/intuit-cookies.json', 'utf8')).map(c => { const o = { name: c.name, value: c.value, domain: c.domain, path: c.path || '/', secure: !!c.secure, httpOnly: !!c.httpOnly, sameSite: ss[String(c.sameSite).toLowerCase()] || 'Lax' }; if (c.expirationDate) o.expires = Math.floor(c.expirationDate); if (o.sameSite === 'None') o.secure = true; return o; });
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
let bad = 0; for (const c of ck) await ctx.addCookies([c]).catch(() => bad++);
const page = await ctx.newPage(); await page.goto(`https://accounts.intuit.com/app/sign-in?app_group=QBO&asset_alias=Intuit.devx.devx&app_environment=prod&iux_redirect_reason=SELECT_QBO_REALM&start_screen_hint=CompanySelection`, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => console.log('GOTO', e.message.slice(0, 120)));
await page.waitForTimeout(6000); await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 2000 }).catch(() => {}); const tile = page.locator('button:visible, [role=button]:visible').filter({ hasText: /Last accessed/ }).first(); console.log('start', page.url().split('?')[0], 'tile', await tile.count()); if (await tile.count()) { await tile.click(); await page.waitForTimeout(12000); } const t = await page.locator('body').innerText().catch(() => '');
await page.screenshot({ path: `${OUT}/home-${HOST}.png` }); fs.writeFileSync(`${OUT}/home-${HOST}.txt`, page.url() + '\n' + t);
console.log(HOST, 'cookies refused', bad, '| landed', page.url().split('?')[0], '|', t.replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').slice(0, 350));
await browser.close(); process.exit(0);
