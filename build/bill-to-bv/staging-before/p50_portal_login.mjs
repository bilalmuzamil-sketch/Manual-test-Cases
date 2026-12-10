// 10 Dec 2026 — staging portal: fresh-browser sign-in at /login as OUR OWN contact (password from /tmp/portal, never printed); reads the menu.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; const PW = fs.readFileSync('/tmp/portal/pw-bt161.txt', 'utf8').trim(); const OUT = 'p50'; fs.mkdirSync(OUT, { recursive: true });
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>').split(PW).join('<pw>');
const b = await chromium.launch(); const page = await (await b.newContext()).newPage(); page.setDefaultTimeout(15000);
await page.goto('https://staging.portal.shopview.com/login'); await page.waitForTimeout(3000);
await page.locator('input[type=email], input[name=email]').first().fill(EMAIL); await page.locator('input[type=password]').first().fill(PW);
await page.locator('button:visible').filter({ hasText: /^\s*log in\s*$/i }).first().click(); await page.waitForTimeout(6000);
const txt = T(await page.locator('body').innerText()); fs.writeFileSync(`${OUT}/01-after-login.txt`, page.url() + '\n' + txt); console.log('AFTER LOGIN', page.url(), txt.slice(0, 400));
for (const m of ['Payments', 'Payment Methods']) { await page.locator('nav a, aside a, a').filter({ hasText: new RegExp('^\\s*' + m + '\\s*$') }).first().click().catch(e => console.log('NOCLICK', m)); await page.waitForTimeout(3500);
  const t = T(await page.locator('main').innerText().catch(() => '')); fs.writeFileSync(`${OUT}/02-${m.replace(/ /g, '-')}.txt`, page.url() + '\n' + t); console.log(m.toUpperCase(), page.url(), t.slice(0, 400)); }
await b.close();
