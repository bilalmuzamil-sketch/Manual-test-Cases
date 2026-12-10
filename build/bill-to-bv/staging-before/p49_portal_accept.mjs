// 10 Dec 2026 — staging portal: accept OUR OWN contact's invitation (link in /tmp/portal/invite-bt161.txt, password in /tmp/portal/pw-bt161.txt —
// neither is ever printed or committed), then sign in at /login and read what the contact sees. Stops at any CAPTCHA.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; const LINK = fs.readFileSync('/tmp/portal/invite-bt161.txt', 'utf8').trim(); const PW = fs.readFileSync('/tmp/portal/pw-bt161.txt', 'utf8').trim();
const OUT = 'p49'; fs.mkdirSync(OUT, { recursive: true });
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>').split(PW).join('<pw>').replace(new RegExp(process.env.SHOP_NAME || '(?!)', 'g'), '<shop>'); /* shop name passed in SHOP_NAME, kept out of the repo */
const b = await chromium.launch(); const ctx = await b.newContext(); const page = await ctx.newPage(); page.setDefaultTimeout(15000);
const shot = async n => { fs.writeFileSync(`${OUT}/${n}.txt`, page.url().replace(/invite\/\S+/, 'invite/<token>') + '\n' + T(await page.locator('body').innerText())); };
const cap = async () => { if (/captcha|i'm not a robot/i.test(await page.content())) { console.log('CAPTCHA PRESENT — stopping'); await b.close(); process.exit(0); } };
await page.goto(LINK); await page.waitForTimeout(4000); await shot('01-invite'); await cap();
console.log('INVITE PAGE', T(await page.locator('body').innerText()).slice(0, 600));
const labels = await page.locator('label, input').evaluateAll(es => es.map(e => e.tagName === 'INPUT' ? `input[${e.type}|${e.name}]` : e.innerText.trim()));
console.log('FIELDS', JSON.stringify(labels));
for (const i of await page.locator('input[type=password]').all()) await i.fill(PW);
const btn = page.locator('button:visible').filter({ hasText: /accept|create|set|save|continue|register|join/i }).first(); console.log('BUTTON', T(await btn.innerText()));
await btn.click(); await page.waitForTimeout(6000); await shot('02-after-accept'); await cap();
const U = () => page.url().replace(/invite\/\S+/, 'invite/<token>');
const em = page.locator('input[type=email], input[name=email]').first(); if (await em.count()) { console.log('EMAIL PREFILLED', T(await em.inputValue()) === '<alias>'); if (!(await em.inputValue())) await em.fill(EMAIL); }
for (const i of await page.locator('input[type=password]').all()) await i.fill(PW);
const reg = page.locator('button:visible').filter({ hasText: /register/i }).first(); if (await reg.count()) { await reg.click(); await page.waitForTimeout(7000); await shot('02b-after-register'); await cap(); }
console.log('AFTER ACCEPT', U(), T(await page.locator('body').innerText()).slice(0, 700));
if (/login/.test(page.url())) { await page.locator('input[type=email], input[name=email]').first().fill(EMAIL); await page.locator('input[type=password]').first().fill(PW);
  await page.locator('button:visible').filter({ hasText: /log in/i }).first().click(); await page.waitForTimeout(6000); await shot('03-after-login'); console.log('AFTER LOGIN', U(), T(await page.locator('body').innerText()).slice(0, 700)); }
await b.close();
