// 10 Dec 2026 16:40 — sv12289, after Dipesh (Slack): Go Live done, onboarding sync running, our invoices now in AccountingHub.
// WALKED ("ShopHub" switch -> "AccountingHub" -> clicked menu links), labels for the four Bill To AccountingHub tests: Invoices list ->
// our invoice -> its page (tabs / history), Customers -> our payer -> its page, Reports -> "AR aging", Customer deposits, and where
// "Settings -> Onboarding sync" lives. Reads labels; records what is listed but makes NO pass/fail call (Rule 115 lane limit).
import { start, A } from './lib.mjs'; import fs from 'fs';
const K = await start('q46', '/dashboard'); const { page } = K;
const T = s => (s || '').replace(/\s+/g, ' ').trim().replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
const save = (n, t) => fs.writeFileSync(`q46/${n}.txt`, page.url().replace(A, '') + '\n' + t);
const clickBox = async l => { const bb = await l.boundingBox(); await page.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); };
await clickBox(page.locator('header *:visible').filter({ hasText: /^\s*ShopHub\s*expand_more\s*$/ }).last()); await page.waitForTimeout(2500);
await clickBox(page.locator('.module-selector-menu').getByText('AccountingHub', { exact: true }).first()); await page.waitForTimeout(8000);
const links = async () => page.evaluate(() => [...document.querySelectorAll('a[href]')].filter(a => a.offsetParent).map(a => [(a.innerText || '').replace(/\s+/g, ' ').trim(), a.getAttribute('href')]));
const L0 = await links(); console.log('SETTINGS-LIKE LINKS', JSON.stringify(L0.filter(([t, h]) => /setting|onboard|sync/i.test(t + h))));
const nav = async label => { const hit = (await links()).find(([t]) => t.replace(/^\S+ /, '') === label); if (!hit) return null; await page.locator(`a[href="${hit[1]}"]:visible`).first().click(); await page.waitForTimeout(6000); return T(await page.locator('main').innerText()); };
const NUMS = ['S-20304', 'S-20312', 'S-20282', 'S-20283'];
// Invoices
let t = await nav('Invoices'); fs.writeFileSync('/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/q46-private/01-invoices.txt', t); /* lists other customers: private */ console.log('INVOICES HEAD', t.slice(0, 160));
const srch = page.locator('main input:visible').first(); const ph = await srch.getAttribute('placeholder').catch(() => null); console.log('INVOICES SEARCH BOX', ph);
for (const n of NUMS) { if (await srch.count()) { await srch.fill(n); await srch.press('Enter'); await page.waitForTimeout(4000); } const r = page.locator('main tr:visible, main [role=row]:visible').filter({ hasText: n }); console.log('INVOICE ROW', n, await r.count(), T(await r.first().innerText().catch(() => '')).slice(0, 200)); }
if (await srch.count()) { await srch.fill('S-20304'); await srch.press('Enter'); await page.waitForTimeout(4000); }
const row = page.locator('main tr:visible, main [role=row]:visible').filter({ hasText: 'S-20304' }).first();
if (await row.count()) { await row.click(); await page.waitForTimeout(6000); t = T(await page.locator('main').innerText()); save('02-invoice-20304', t); console.log('INVOICE PAGE', page.url().replace(A, ''), t.slice(0, 700));
  console.log('INVOICE PAGE TABS/BUTTONS', JSON.stringify([...new Set([...(await page.locator('main .q-tab:visible').allInnerTexts()), ...(await page.locator('main button:visible').allInnerTexts())].map(T).filter(Boolean))].slice(0, 30)));
  const hist = page.locator('main .q-tab:visible, main button:visible, main a:visible').filter({ hasText: /history|activity|audit|timeline/i }).first(); if (await hist.count()) { await hist.click(); await page.waitForTimeout(4000); t = T(await page.locator('main').innerText()); save('03-invoice-history', t); console.log('HISTORY', t.slice(0, 500)); } else console.log('NO HISTORY CONTROL ON INVOICE PAGE'); }
// Customers
t = await nav('Customers'); const cs = page.locator('main input:visible').first(); await cs.fill('Test-SV-12289'); await page.waitForTimeout(4000); t = T(await page.locator('main').innerText()); save('04-customers', t);
console.log('CUSTOMER ROWS', JSON.stringify((await page.locator('main tr:visible').allInnerTexts()).map(T).filter(x => /Test-SV-12289/.test(x)).slice(0, 6)));
const pr = page.locator('main tr:visible').filter({ hasText: 'Test-SV-12289 PV Payer' }).first(); if (await pr.count()) { await pr.click(); await page.waitForTimeout(6000); t = T(await page.locator('main').innerText()); save('05-customer-payer', t); console.log('PAYER PAGE', page.url().replace(A, ''), t.slice(0, 600)); console.log('PAYER HISTORY', (t.split('Transaction History')[1] || '').slice(0, 700)); console.log('PAYER TABS', JSON.stringify((await page.locator('main .q-tab:visible').allInnerTexts()).map(T))); }
// Deposits
t = await nav('Customer deposits'); save('06-deposits', t); console.log('DEPOSIT ROWS', JSON.stringify((await page.locator('main tr:visible').allInnerTexts()).map(T).filter(x => /Test-SV-12289|S12289/.test(x)).slice(0, 5)));
// Reports -> AR aging
t = await nav('All reports'); const ar = page.locator('main').getByText(/^\s*AR aging\s*$/).first(); console.log('AR AGING LINK', await ar.count());
if (await ar.count()) { await ar.click(); await page.waitForTimeout(7000); t = T(await page.locator('main').innerText()); fs.writeFileSync('/tmp/claude-0/s/251706331645/scratchpad/recheck-1210/q46-private/07-ar-aging.txt', t); /* lists other customers: private */ console.log('AR AGING', page.url().replace(A, '').split('?')[0], t.slice(0, 230)); console.log('AR AGING OUR ROWS', JSON.stringify((t.match(/Test-SV-12289 PV \w+[^A-Z]{0,80}/g) || []).slice(0, 4))); }
console.log('AFTER WALK SETTINGS-LIKE', JSON.stringify((await links()).filter(([x, h]) => /setting|onboard|sync/i.test(x + h))));
await K.r.browser.close(); process.exit(0);
