// Rule 123/124 (QA lead 9 Dec 2026): sign in to QuickBooks from THIS machine through the QA company-selection link.
// Chooses the remembered account tile, presses "Text a code", waits up to 20 min for the code in /tmp/qbo/otp.txt (written from the
// QA lead's chat message, never committed), enters it, then lists the companies on the selection screen and saves the signed-in browser
// state to /tmp/qbo/state.json (chmod 600). Nothing in QuickBooks is changed.
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const U = 'https://accounts.intuit.com/app/sign-in?app_group=QBO&asset_alias=Intuit.devx.devx&app_environment=prod&iux_redirect_reason=SELECT_QBO_REALM&start_screen_hint=CompanySelection';
const OUT = 'z10'; fs.mkdirSync(OUT, { recursive: true });
const log = (...a) => { const s = a.join(' '); console.log(s); fs.appendFileSync(OUT + '/log.txt', new Date().toISOString() + ' ' + s + '\n'); };
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
try { await ctx.addCookies(JSON.parse(fs.readFileSync('/tmp/qbo/cookies.json', 'utf8')).filter(c => /did|kdid|ivid|iux_passkey|account_chooser|_abck|bm_|ak_bmsc/.test(c.name))); } catch (e) {}
const page = await ctx.newPage(); let n = 0;
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = (await page.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' '); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
await page.goto(U, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(8000);
await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 2000 }).catch(() => {});
let t = await shot('start'); log('START', t.slice(0, 120));
const acct = page.locator('button:visible, [role=button]:visible').filter({ hasText: /Last accessed/ }).first();
if (await acct.count()) { await acct.click(); await page.waitForTimeout(6000); }
t = await shot('account'); log('ACCOUNT', t.slice(0, 160));
const txt = page.getByText(/Text a code/i).first();
if (!(await txt.count())) { log('NO TEXT-A-CODE OPTION'); await browser.close(); process.exit(2); }
await txt.click(); await page.waitForTimeout(6000); t = await shot('code-sent'); log('CODE SENT PAGE', t.slice(0, 300));
try { fs.unlinkSync('/tmp/qbo/otp.txt'); } catch (e) {}
const deadline = Date.now() + 20 * 60 * 1000; let code = null;
while (Date.now() < deadline) { if (fs.existsSync('/tmp/qbo/otp.txt')) { code = fs.readFileSync('/tmp/qbo/otp.txt', 'utf8').replace(/\D/g, ''); if (code.length >= 4) break; } await new Promise(r => setTimeout(r, 2000)); }
if (!code) { log('NO CODE IN 20 MIN'); await browser.close(); process.exit(3); }
const inp = page.locator('input:visible').first(); await inp.click(); await page.keyboard.type(code, { delay: 80 }); await page.waitForTimeout(800);
const cont = page.getByRole('button', { name: /Continue|Verify|Submit|Sign in/i }).first();
if (await cont.count()) await cont.click(); else await page.keyboard.press('Enter');
await page.waitForTimeout(12000); t = await shot('after-code'); log('AFTER CODE', page.url().slice(0, 160), t.slice(0, 600));
for (let i = 0; i < 3; i++) {
  if (/sandbox|company/i.test(t) && !/password|code/i.test(t.slice(0, 200))) break;
  const skip = page.getByRole('button', { name: /Skip|Not now|Maybe later|Remind me later|Continue/i }).first();
  if (!(await skip.count())) break;
  await skip.click().catch(() => {}); await page.waitForTimeout(8000); t = await shot('after-skip-' + i); log('AFTER SKIP', page.url().slice(0, 160), t.slice(0, 400));
}
await ctx.storageState({ path: '/tmp/qbo/state.json' }); fs.chmodSync('/tmp/qbo/state.json', 0o600); log('STATE SAVED');
t = await shot('companies'); log('COMPANIES PAGE', page.url().slice(0, 160), t.slice(0, 1500));
await browser.close(); process.exit(0);
