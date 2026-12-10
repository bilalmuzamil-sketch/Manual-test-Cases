// 10 Dec 2026 — staging portal: "Forgot password?" for OUR OWN contact "Test-SV-12289 Portal Contact" (address in PORTAL_EMAIL, never in the
// repo). No staff session — a plain browser, as a customer would. Stops at any CAPTCHA (never bypassed).
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; if (!EMAIL) process.exit(2); const OUT = 'p48'; fs.mkdirSync(OUT, { recursive: true });
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>');
const b = await chromium.launch(); const page = await (await b.newContext()).newPage(); page.setDefaultTimeout(15000);
const net = []; page.on('response', r => { if (/api|password|forgot|reset/i.test(r.url()) && r.request().method() !== 'GET') net.push(r.request().method() + ' ' + r.url().split('?')[0] + ' ' + r.status()); });
const shot = async n => { fs.writeFileSync(`${OUT}/${n}.txt`, page.url() + '\n' + T(await page.locator('body').innerText())); await page.screenshot({ path: `${OUT}/${n}.png` }); };
await page.goto('https://staging.portal.shopview.com/login'); await page.waitForTimeout(4000); await shot('01-login');
await page.getByText('Forgot password?').first().click(); await page.waitForTimeout(3500); await shot('02-forgot'); console.log('FORGOT PAGE', page.url(), T(await page.locator('body').innerText()).slice(0, 500));
if (/captcha|robot/i.test(await page.content())) { console.log('CAPTCHA PRESENT — stopping'); await b.close(); process.exit(0); }
await page.locator('input[type=email], input[name*=email i], input').first().fill(EMAIL);
await page.locator('button:visible').filter({ hasText: /send|reset|submit|continue/i }).first().click(); await page.waitForTimeout(5000); await shot('03-after');
console.log('AFTER', page.url(), T(await page.locator('body').innerText()).slice(0, 500)); console.log('NET', JSON.stringify(net)); await b.close();
