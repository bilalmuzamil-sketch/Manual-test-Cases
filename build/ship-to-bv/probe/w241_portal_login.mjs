// Customer portal on the Ship To site: sign in as MY OWN contact with the saved address and password (only in /tmp/portal). Stops at any CAPTCHA. Reads the menu, Invoices, Approvals.
import { createRequire } from 'module'; const { chromium } = createRequire('/home/user/Manual-test-Cases/')('playwright'); import fs from 'fs';
const rd = f => fs.readFileSync('/tmp/portal/' + f, 'utf8').trim(), EMAIL = rd('email-sv13430.txt'), PW = rd('pw-sv13430.txt'), base = new URL(rd('invite-sv13430.txt')).origin, O = process.env.OUT + '/w241'; fs.mkdirSync(O, { recursive: true });
const T = s => (s || '').split(PW).join('<pw>').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1500, height: 950 } }); const page = await ctx.newPage(); page.setDefaultTimeout(12000);
await page.goto(base + '/login'); await page.waitForTimeout(3000); if (/captcha|not a robot/i.test(await page.content())) { console.log('CAPTCHA, stopping'); await b.close(); process.exit(0); }
await page.locator('input[type=email]').first().fill(EMAIL); await page.locator('input[type=password]').first().fill(PW); await page.getByRole('button', { name: 'Log in', exact: true }).click(); await page.waitForTimeout(7000);
const see = async n => { console.log(n, new URL(page.url()).pathname, '|', T(await page.locator('body').innerText()).slice(0, 900)); await page.screenshot({ path: `${O}/${n}.png` }); }; await see('after-login');
if (!/login/.test(page.url())) { await ctx.storageState({ path: '/tmp/portal/state-sv13430.json' }); for (const m of ['Invoices', 'Approvals']) { await page.getByText(m, { exact: true }).first().click(); await page.waitForTimeout(4500); await see(m); } } await b.close();
