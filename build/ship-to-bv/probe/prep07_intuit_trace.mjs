// Ship To preparation, VIEW ONLY, only sign-OUT requests blocked, prints the redirect chain: opens QuickBooks with the saved session, blocks its sign-out requests, saves the session again if signed in.
import fs from 'fs'; import { createRequire } from 'module';
const require = createRequire('/home/user/Manual-test-Cases/'); const { chromium } = require('playwright');
const OUT = process.env.OUT + '/intuit'; fs.mkdirSync(OUT, { recursive: true }); const HOST = process.env.QB_HOST || 'sandbox.qbo.intuit.com';
const ss = { lax: 'Lax', strict: 'Strict', no_restriction: 'None', none: 'None' };
// ALWAYS start from the newest saved session: QuickBooks moves the session on at each use, an older copy is then signed out.
const NEWEST = '/tmp/shipto/intuit-state.json', FRESH = '/tmp/shipto/intuit-cookies.json';
const useState = fs.existsSync(NEWEST) && fs.statSync(NEWEST).mtimeMs > fs.statSync(FRESH).mtimeMs; console.log('session from', useState ? 'last saved state' : 'fresh hand-over');
const ck = useState ? JSON.parse(fs.readFileSync(NEWEST, 'utf8')).cookies : JSON.parse(fs.readFileSync(FRESH, 'utf8')).map(c => { const o = { name: c.name, value: c.value, domain: c.domain, path: c.path || '/', secure: !!c.secure, httpOnly: !!c.httpOnly, sameSite: ss[String(c.sameSite).toLowerCase()] || 'Lax' }; if (c.expirationDate) o.expires = Math.floor(c.expirationDate); if (o.sameSite === 'None') o.secure = true; return o; });
const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/google-chrome', headless: true, proxy: { server: `http://127.0.0.1:${PORT}` }, args: ['--no-sandbox', '--ignore-certificate-errors', '--disable-blink-features=AutomationControlled'] });
const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, ignoreHTTPSErrors: true, locale: 'en-CA', timezoneId: 'Asia/Karachi', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
let bad = 0; for (const c of ck) await ctx.addCookies([c]).catch(() => bad++);
await ctx.route(/sign-?out|\/logout/i, r => { console.log('BLOCKED', r.request().url().split('?')[0].slice(0, 90)); return r.abort(); });
const page = await ctx.newPage(); page.on('response', r => { const u = r.url(); if (r.request().resourceType() === 'document' || (r.status() >= 300 && r.status() < 400)) console.log('HOP', r.status(), u.split('?')[0].slice(0, 110), (r.headers()['location'] || '').split('?')[0].slice(0, 110)); }); page.on('response', r => { if (r.status() === 401 || r.status() === 403) console.log(r.status(), r.url().split('?')[0].slice(0, 100)); }); await page.goto(`https://${HOST}/app/homepage`, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => console.log('GOTO', e.message.slice(0, 120)));
await page.waitForTimeout(15000); const t = await page.locator('body').innerText().catch(() => '');
await page.screenshot({ path: `${OUT}/home-${HOST}.png` }); fs.writeFileSync(`${OUT}/home-${HOST}.txt`, page.url() + '\n' + t);
console.log(HOST, 'cookies refused', bad, '| landed', page.url().split('?')[0], '|', t.replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').slice(0, 350));
if (new URL(page.url()).host === HOST && /Create|Home/.test(t)) { await ctx.storageState({ path: '/tmp/shipto/intuit-state.json' }); fs.chmodSync('/tmp/shipto/intuit-state.json', 0o600); console.log('state saved'); } await browser.close(); process.exit(0);
