// dbg.mjs — 4 Dec 2026: why the signed-in browser lands on the sleep page: record every response while opening the QA site with the QA lead's cookies.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const c = JSON.parse(fs.readFileSync('/tmp/qa-cookies/sv11638-full.json', 'utf8'));
const b = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY }, args: ['--no-sandbox', '--ignore-certificate-errors'] }); const ctx = await b.newContext({ ignoreHTTPSErrors: true });
for (const d of [c.host, 'sv-11638-credit-te-fedc26api.qa.shopview.com']) await ctx.addCookies(['sv_sso_session', 'PHPSESSID'].map((name) => ({ name, value: c[name], domain: d, path: '/', secure: true, sameSite: 'None' })));
const p = await ctx.newPage(); const log = []; p.on('response', (r) => { if (/shopview|amazonaws/.test(r.url()) && !/\.(png|svg|css|woff2?|js)(\?|$)/.test(r.url())) log.push(r.status() + ' ' + r.request().method() + ' ' + r.url().replace(/^https:\/\//, '').slice(0, 140)); });
await p.goto(`https://${c.host}/workorders`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(9000); log.push('END ' + p.url().slice(0, 120) + ' | ' + (await p.locator('body').innerText()).replace(/\s+/g, ' ').slice(0, 150));
console.log(log.join('\n')); await b.close();
