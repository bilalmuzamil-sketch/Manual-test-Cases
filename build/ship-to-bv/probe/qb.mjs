// QuickBooks walks, READ ONLY. Starts from the newest saved session, blocks only sign-OUT requests, picks the company, saves the moved-on session at the end. One session at a time.
import fs from 'fs'; import { createRequire } from 'module'; const { chromium } = createRequire('/home/user/Manual-test-Cases/')('playwright');
export const T = s => (s || '').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
const NEW = '/tmp/shipto/intuit-state.json', FR = '/tmp/shipto/intuit-cookies.json', ss = { lax: 'Lax', strict: 'Strict' };
export async function qb(NAME, COMPANY) {
  const O = `${process.env.OUT}/${NAME}`; fs.mkdirSync(O, { recursive: true }); const useNew = fs.existsSync(NEW) && fs.statSync(NEW).mtimeMs > fs.statSync(FR).mtimeMs;
  const ck = useNew ? JSON.parse(fs.readFileSync(NEW)).cookies : JSON.parse(fs.readFileSync(FR)).map(c => { const o = { name: c.name, value: c.value, domain: c.domain, path: c.path || '/', secure: !!c.secure, httpOnly: !!c.httpOnly, sameSite: ss[String(c.sameSite).toLowerCase()] || (String(c.sameSite) === 'no_restriction' ? 'None' : 'Lax') }; if (c.expirationDate) o.expires = Math.floor(c.expirationDate); if (o.sameSite === 'None') o.secure = true; return o; });
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', headless: true, proxy: { server: 'http://127.0.0.1:' + fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim() }, args: ['--no-sandbox', '--ignore-certificate-errors'] });
  const ctx = await b.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, locale: 'en-US', timezoneId: 'Asia/Karachi' }); for (const c of ck) await ctx.addCookies([c]).catch(() => {});
  await ctx.route(/sign-?out|\/logout/i, r => r.abort()); const page = await ctx.newPage(); page.setDefaultTimeout(15000);
  const save = async () => { await ctx.storageState({ path: NEW }); fs.chmodSync(NEW, 0o600); }; const see = async n => { const t = T(await page.locator('body').innerText().catch(() => '')); fs.writeFileSync(`${O}/${n}.txt`, page.url() + '\n' + t); await page.screenshot({ path: `${O}/${n}.png` }); return t; };
  await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => console.log('GOTO', e.message.slice(0, 90)));
  for (let i = 0; i < 25; i++) { await page.waitForTimeout(1000); if (await page.getByText('Choose your company').count()) { await page.getByText(COMPANY, { exact: true }).first().click(); await page.waitForTimeout(9000); break; } if (/\/app\/homepage/.test(page.url()) && i > 7) break; }
  if (/accounts\.intuit\.com/.test(page.url())) { await see('signedout'); console.log('SIGNED OUT: QuickBooks shows its sign-in page; nothing saved'); await b.close(); process.exit(3); }
  if (!(await page.locator('body').innerText()).slice(0, 200).includes(COMPANY)) { await page.locator('[data-id="settings"], [aria-label*="Settings" i], [data-automation-id*="settings" i], button[title*="Settings" i]').first().click(); await page.waitForTimeout(2500); console.log('GEAR', (await see('gear')).slice(-900)); await page.getByText(/Switch company/i).first().click(); await page.waitForTimeout(7000); const c = page.getByText(COMPANY, { exact: true }).first(); await c.click(); await page.waitForTimeout(9000); }
  console.log('AT', page.url().split('?')[0], '|', (await see('start')).slice(0, 260)); await save();
  return { page, ctx, see, save, O, done: async () => { await save(); await b.close(); process.exit(0); } };
}
