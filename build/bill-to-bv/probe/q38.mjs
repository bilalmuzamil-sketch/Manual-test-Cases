// 10 Dec 2026 — sv12289 AccountingHub survey, READ-ONLY: every left-menu page's heading, first text and buttons, and any onboarding /
// "Go Live" entry. Text to q38/ (emails masked). Nothing is pressed except menu links and the Invoices search box.
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q38', '/accounting'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
await page.goto(A + '/accounting'); await page.waitForTimeout(6000);
const links = await page.evaluate(() => [...document.querySelectorAll('a[href]')].filter(a => a.offsetParent && /\/accounting/.test(a.getAttribute('href'))).map(a => [(a.innerText || '').replace(/\s+/g, ' ').trim(), a.getAttribute('href')]));
console.log('MENU', JSON.stringify(links)); fs.writeFileSync('q38/00-menu.json', JSON.stringify(links, null, 1));
const all = T(await page.locator('body').innerText()); console.log('GO LIVE / ONBOARDING WORDS ON DASHBOARD', JSON.stringify((all.match(/.{0,60}(go live|onboard|get started|set ?up|finish setup).{0,60}/gi) || []).slice(0, 5)));
let n = 1; for (const [txt, href] of links) { if (!href || /^#/.test(href)) continue; await page.goto(A + href.replace(A, '')); await page.waitForTimeout(4500);
  const m = T(await page.locator('main').innerText().catch(() => '')); const bt = (await page.locator('main button:visible').allInnerTexts()).map(T).filter(Boolean).slice(0, 15);
  fs.writeFileSync(`q38/${String(n++).padStart(2, '0')}-${href.split('/').filter(Boolean).slice(1).join('-') || 'root'}.txt`, href + '\n' + m);
  console.log('PAGE', txt.replace(/^\S+ /, ''), href, '|', m.slice(0, 220), '| BUTTONS', JSON.stringify(bt)); }
// settings / avatar areas that may hold the setup
for (const p of ['/accounting/settings', '/accounting/onboarding', '/accounting/setup']) { await page.goto(A + p); await page.waitForTimeout(4000); console.log('TRY', p, '->', page.url().replace(A, ''), T(await page.locator('main').innerText().catch(() => '')).slice(0, 250)); }
await K.r.browser.close(); process.exit(0);
