// Rule 123/124: QuickBooks sign-in from THIS machine with the Intuit password (QA lead), in a persistent browser profile so a text
// code is needed at most once per container (method used by another session, playbook §A). Password: /tmp/intuit/pw (chmod 600, never
// committed). If Intuit asks for a code, presses "Text a code" and waits up to 15 min for /tmp/qbo/otp2.txt. Then opens the QA company
// selection link and lists the companies offered. Nothing in QuickBooks is changed. Page dumps go to z11/ (git-ignored: they show the email).
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
// QA lead 9 Dec 2026: staging -> https://qbo.intuit.com/ (regular sign-in, company STAGING Canada for Staging Heavy Duty - 9919); QA -> sandbox.
const U = process.env.QB_START || 'https://accounts.intuit.com/app/sign-in?app_group=QBO&asset_alias=Intuit.devx.devx&app_environment=prod&iux_redirect_reason=SELECT_QBO_REALM&start_screen_hint=CompanySelection';
const OUT = process.env.QB_OUT || 'z11'; fs.mkdirSync(OUT, { recursive: true });
const log = (...a) => { const s = a.join(' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>'); console.log(s); fs.appendFileSync(OUT + '/log.txt', new Date().toISOString() + ' ' + s + '\n'); };
const PW = fs.readFileSync('/tmp/intuit/pw', 'utf8').trim();
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const ctx = await chromium.launchPersistentContext('/tmp/qbo-profile', { executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true,
  proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'],
  viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
try { await ctx.addCookies(JSON.parse(fs.readFileSync('/tmp/qbo/cookies.json', 'utf8')).filter(c => /did|kdid|ivid|iux_passkey|account_chooser|_abck|bm_|ak_bmsc/.test(c.name))); } catch (e) {}
const page = ctx.pages()[0] || await ctx.newPage(); let n = 0;
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = (await page.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' '); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
await page.goto(U, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(8000);
await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 2000 }).catch(() => {});
let t = await shot('start'); log('START', t.slice(0, 160));
const acct = page.locator('button:visible, [role=button]:visible').filter({ hasText: /Last accessed/ }).first();
if (await acct.count()) { await acct.click(); await page.waitForTimeout(6000); t = await shot('account'); log('ACCOUNT', t.slice(0, 160)); }
const pw = page.locator('input[type=password]:visible').first();
if (await pw.count()) { await pw.fill(PW); await page.waitForTimeout(500); const c = page.getByRole('button', { name: /^Continue$|^Sign in$/i }).first(); if (await c.count()) await c.click(); else await page.keyboard.press('Enter'); await page.waitForTimeout(10000); t = await shot('after-password'); log('AFTER PASSWORD', page.url().slice(0, 160), t.slice(0, 400)); }
if (/verification code|Text a code|Check your text/i.test(t)) {
  const tx = page.getByText(/Text a code|Text me|Send a code/i).first(); if (await tx.count()) { await tx.click(); await page.waitForTimeout(6000); t = await shot('code-sent'); log('CODE SENT', t.slice(0, 300)); }
  try { fs.unlinkSync('/tmp/qbo/otp2.txt'); } catch (e) {}
  const end = Date.now() + 15 * 60 * 1000; let code = null;
  while (Date.now() < end) { if (fs.existsSync('/tmp/qbo/otp2.txt')) { code = fs.readFileSync('/tmp/qbo/otp2.txt', 'utf8').replace(/\D/g, ''); if (code.length >= 4) break; } await new Promise(r => setTimeout(r, 2000)); }
  if (!code) { log('NO CODE IN 15 MIN'); await ctx.close(); process.exit(3); }
  await page.locator('input:visible').first().fill(code); const c = page.getByRole('button', { name: /Continue|Verify|Submit/i }).first(); if (await c.count()) await c.click(); else await page.keyboard.press('Enter');
  await page.waitForTimeout(12000); t = await shot('after-code'); log('AFTER CODE', page.url().slice(0, 160), t.slice(0, 400));
}
for (let i = 0; i < 3 && /Skip|Not now|Maybe later|Remind me later/i.test(t); i++) { await page.getByRole('button', { name: /Skip|Not now|Maybe later|Remind me later/i }).first().click().catch(() => {}); await page.waitForTimeout(8000); t = await shot('skip-' + i); }
t = await shot('companies'); log('COMPANIES', page.url().slice(0, 160), t.slice(0, 1500));
await ctx.close(); process.exit(0);
