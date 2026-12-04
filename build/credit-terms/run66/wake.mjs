// wake.mjs — 4 Dec 2026: press Wake Up on sleep.qa.shopview.com for sv-11638-credit-te-fedc26 and record what the page calls and says.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg;
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY }, args: ['--no-sandbox', '--ignore-certificate-errors'] }); const p = await (await b.newContext({ ignoreHTTPSErrors: true })).newPage();
const log = []; p.on('response', (r) => { if (!/\.(png|svg|css|woff2?|js)(\?|$)/.test(r.url())) log.push(r.status() + ' ' + r.request().method() + ' ' + r.url().slice(0, 150)); });
await p.goto('https://sleep.qa.shopview.com/?app=sv-11638-credit-te-fedc26&api=sv-11638-credit-te-fedc26', { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3000);
await p.getByRole('button', { name: /wake up/i }).click().catch((e) => log.push('click err ' + e)); 
for (let i = 0; i < 20; i++) { await p.waitForTimeout(6000); const t = (await p.locator('body').innerText().catch(() => '')).replace(/\s+/g, ' ').slice(0, 160); log.push(`t+${(i + 1) * 6}s ${p.url().slice(0, 80)} | ${t}`); if (!/sleep\.qa/.test(p.url())) break; }
console.log(log.join('\n')); await b.close();
