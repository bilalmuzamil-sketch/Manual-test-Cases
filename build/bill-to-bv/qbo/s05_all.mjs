// One short QuickBooks run (QA lead 9 Dec 2026), so the shared Intuit login is in use for as little time as possible:
// password sign-in in a persistent profile (code from /tmp/qbo/otp3.txt if Intuit asks) -> sandbox -> Switch company "STAGING Canada" ->
// verify the link by the already-exported 9919 invoice S2-43583 (ShopView: Dec 9, 2026, $115.50, "Test-SV-12289 BT-REL-11 Customer")
// -> read its QuickBooks customer, total, date and audit history. Read only in QuickBooks. Result: s05/result.json. Dumps git-ignored.
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = 's05'; fs.mkdirSync(OUT, { recursive: true }); const R = { startedAt: new Date().toISOString() };
const T = s => (s || '').replace(/\s+/g, ' ').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').trim();
const log = (...a) => { const s = T(a.join(' ')); console.log(s); fs.appendFileSync(OUT + '/log.txt', new Date().toISOString() + ' ' + s + '\n'); };
const save = () => fs.writeFileSync(OUT + '/result.json', JSON.stringify(R, null, 1));
const PW = fs.readFileSync('/tmp/intuit/pw', 'utf8').trim();
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const ctx = await chromium.launchPersistentContext('/tmp/qbo-profile', { executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true,
  proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'],
  viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
try { await ctx.addCookies(JSON.parse(fs.readFileSync('/tmp/qbo/cookies-staging.json', 'utf8')).filter(c => /did|kdid|ivid|iux_passkey|account_chooser/.test(c.name))); } catch (e) {}
const page = ctx.pages()[0] || await ctx.newPage(); let n = 0;
const shot = async name => { const f = `${OUT}/${String(++n).padStart(2, '0')}-${name}`; await page.screenshot({ path: f + '.png' }); const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(f + '.txt', page.url() + '\n' + t); return t; };
const done = async code => { save(); await ctx.close(); process.exit(code); };
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000);
await page.getByRole('button', { name: 'I Understand' }).click({ timeout: 1500 }).catch(() => {});
let t = await shot('start'); log('START', page.url().slice(0, 100), t.slice(0, 120));
if (/accounts\.intuit/.test(page.url())) {
  const acct = page.locator('button:visible, [role=button]:visible').filter({ hasText: /Last accessed/ }).first(); if (await acct.count()) { await acct.click(); await page.waitForTimeout(5000); }
  const pw = page.locator('input[type=password]:visible').first();
  if (await pw.count()) { await pw.fill(PW); const c = page.getByRole('button', { name: /^Continue$|^Sign in$/i }).first(); if (await c.count()) await c.click(); else await page.keyboard.press('Enter'); await page.waitForTimeout(10000); }
  t = await shot('after-password'); log('AFTER PASSWORD', page.url().slice(0, 120), t.slice(0, 200));
  if (/verification code|Check your text|Text a code|Enter the code/i.test(t)) {
    const tx = page.getByText(/Text a code|Text me/i).first(); if (await tx.count()) { await tx.click(); await page.waitForTimeout(5000); }
    log('WAITING FOR CODE in /tmp/qbo/otp3.txt'); try { fs.unlinkSync('/tmp/qbo/otp3.txt'); } catch (e) {}
    const end = Date.now() + 15 * 60 * 1000; let code = null;
    while (Date.now() < end) { if (fs.existsSync('/tmp/qbo/otp3.txt')) { code = fs.readFileSync('/tmp/qbo/otp3.txt', 'utf8').replace(/\D/g, ''); if (code.length >= 4) break; } await new Promise(r => setTimeout(r, 2000)); }
    if (!code) { R.error = 'no code in 15 min'; await done(3); }
    await page.locator('input:visible').first().fill(code); const c = page.getByRole('button', { name: /Continue|Verify|Submit/i }).first(); if (await c.count()) await c.click(); else await page.keyboard.press('Enter');
    await page.waitForTimeout(12000); t = await shot('after-code'); log('AFTER CODE', page.url().slice(0, 120), t.slice(0, 200));
  }
  if (/Need help signing in/i.test(t)) { R.error = 'Intuit: Need help signing in (account protection)'; await done(4); }
  if (!/sandbox\.qbo\.intuit\.com/.test(page.url())) { await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(9000); }
}
t = await shot('home'); R.companyAtStart = t.slice(20, 60); log('HOME', page.url().slice(0, 80), t.slice(0, 100));
if (/accounts\.intuit/.test(page.url())) { R.error = 'not signed in'; await done(5); }
// Switch company: gear -> "Switch company", pick "STAGING Canada"
if (!/STAGING Canada/i.test(t.slice(0, 120))) {
  await page.locator('[aria-label*="Settings" i]').first().click({ timeout: 10000 }).catch(e => log('GEAR', e.message.slice(0, 60))); await page.waitForTimeout(2500);
  const sw = page.getByText(/Switch company/i).first(); if (await sw.count()) { await sw.click(); await page.waitForTimeout(8000); }
  t = await shot('switch-list'); R.companiesOffered = t.slice(0, 1500); log('SWITCH LIST', t.slice(0, 600));
  const pick = page.getByText(/^STAGING Canada$/i).first(); if (!(await pick.count())) { R.error = 'STAGING Canada not listed for this login (access gap)'; await done(6); }
  await pick.click(); await page.waitForTimeout(15000);
}
t = await shot('company'); R.company = t.slice(20, 70); log('COMPANY', R.company); save();
// Verify the link and read the invoice: S2-43583
await page.getByPlaceholder(/Navigate\. Find transactions/).click(); await page.keyboard.type('S2-43583'); await page.waitForTimeout(7000);
t = await shot('search'); const i = t.indexOf('Transactions'); R.search = i >= 0 ? t.slice(i, i + 400) : 'no Transactions block'; log('SEARCH', R.search);
const hit = page.getByText('S2-43583').first();
if (await hit.count()) { await hit.click(); await page.waitForTimeout(12000); t = await shot('invoice'); R.invoiceUrl = page.url();
  R.fields = await page.locator('input:visible').evaluateAll(es => es.slice(0, 30).map(e => [e.getAttribute('aria-label') || e.placeholder || '', e.value]));
  R.invoiceText = t.slice(0, 1500); log('FIELDS', JSON.stringify(R.fields).slice(0, 700));
  const more = page.getByRole('button', { name: /^More$/ }).first(); if (await more.count()) { await more.click(); await page.waitForTimeout(1500); const au = page.getByText(/Audit history/i).first(); if (await au.count()) { await au.click(); await page.waitForTimeout(8000); t = await shot('audit'); R.audit = t.slice(0, 2000); log('AUDIT', t.slice(0, 600)); } } }
R.finishedAt = new Date().toISOString(); await done(0);
