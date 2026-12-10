// 10 Dec 2026 — sv12289's customer portal (feature-branch portal, opened from sv12289's avatar menu "Customer Portal New"). OUR OWN
// contact "Test-SV-12289 PV Payer Contact" (address in PORTAL_EMAIL; invite link and password in /tmp/portal/*-bt162.txt, never
// printed or committed): accept the invitation, register, sign in, and READ what the payer's contact sees for our own invoice
// INV-S12289-20282 (customer Test-SV-12289 PV Fleet, billed to Test-SV-12289 PV Payer). Labels only — nothing is paid.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import fs from 'fs';
const EMAIL = process.env.PORTAL_EMAIL; const LINK = fs.readFileSync('/tmp/portal/invite-bt162.txt', 'utf8').trim(); const PW = fs.readFileSync('/tmp/portal/pw-bt162.txt', 'utf8').trim();
const BASE = LINK.split('/invite/')[0]; const OUT = 'q34'; fs.mkdirSync(OUT, { recursive: true });
const T = s => (s || '').replace(/\s+/g, ' ').trim().split(EMAIL).join('<alias>').split(PW).join('<pw>').replace(/[\w.+-]+@[\w.-]+\.\w+/g, '<email>');
const U = p => p.url().replace(/invite\/\S+/, 'invite/<token>').replace(BASE, '<portal>');
const b = await chromium.launch(); const page = await (await b.newContext()).newPage(); page.setDefaultTimeout(15000);
const shot = async n => { fs.writeFileSync(`${OUT}/${n}.txt`, U(page) + '\n' + T(await page.locator('body').innerText())); await page.screenshot({ path: `${OUT}/${n}.png`, fullPage: true }); };
const cap = async () => { await page.waitForLoadState('load').catch(() => {}); if (/captcha|i'm not a robot/i.test(await page.content().catch(() => ''))) { console.log('CAPTCHA PRESENT — stopping'); await b.close(); process.exit(0); } };
// sign in (register first if the account does not exist yet)
await page.goto(BASE + '/login'); await page.waitForSelector('input[type=email], input[name=email]', { timeout: 20000 }).catch(() => {}); await page.waitForTimeout(1500);
console.log('LOGIN PAGE', U(page), T(await page.locator('body').innerText()).slice(0, 300)); await shot('00-login');
const em0 = page.locator('input[type=email], input[name=email]').first(); const hadForm = (await em0.count()) > 0;
if (await em0.count()) { await em0.fill(EMAIL); await page.locator('input[type=password]').first().fill(PW); await page.locator('button:visible').filter({ hasText: /^\s*log in\s*$/i }).first().click(); await page.waitForURL(u => !/\/login/.test(String(u)), { timeout: 20000 }).catch(() => {}); await page.waitForTimeout(3000); console.log('AFTER LOG IN', U(page), T(await page.locator('body').innerText()).slice(0, 200)); }
if (!hadForm || /\/login/.test(page.url())) { console.log('NOT REGISTERED YET -> invitation'); await page.goto(LINK); await page.waitForLoadState('load').catch(() => {}); await page.waitForTimeout(4000); await cap(); await shot('01-invite');
  await page.locator('button:visible').filter({ hasText: /accept invitation/i }).first().click(); await page.waitForTimeout(5000);
  for (const i of await page.locator('input[type=password]').all()) await i.fill(PW); await shot('02-register-form');
  await page.locator('button:visible').filter({ hasText: /register/i }).first().click(); await page.waitForTimeout(7000); await cap(); }
await shot('03-signed-in'); console.log('SIGNED IN', U(page), T(await page.locator('body').innerText()).slice(0, 500));
// Invoices list -> our invoice
const nav = (await page.locator('nav a, aside a').allInnerTexts()).map(T).filter(Boolean); console.log('PORTAL MENU', JSON.stringify(nav));
await page.locator('nav a, aside a').filter({ hasText: /^\s*Invoices\s*$/ }).first().click().catch(() => {}); await page.waitForTimeout(4000); await shot('04-invoices');
console.log('INVOICES', T(await page.locator('main').innerText()).slice(0, 700));
const clr = page.locator('main button:visible').filter({ hasText: /^\s*Clear\s*$/ }).first(); if (await clr.count()) { await clr.click(); await page.waitForTimeout(4000); console.log('AFTER CLEAR', T(await page.locator('main').innerText()).slice(0, 300)); }
for (const [num, open] of [['S12289-20283', true], ['S12289-20282', false]]) { /* 20283 = our self-billed control (q36); 20282 = billed to PV Payer for PV Fleet (q33) */
  if (!open) { await page.locator('nav a, aside a').filter({ hasText: /^\s*Invoices\s*$/ }).first().click().catch(() => {}); await page.waitForTimeout(4000); }
  const row = page.locator('main tr, main [role=row]').filter({ hasText: num }).first(); console.log('ROW FOUND', num, await row.count());
  if (open && await row.count()) { await row.click(); await page.waitForTimeout(5000); await shot('05-invoice-' + num); console.log('INVOICE PAGE', num, U(page));
    console.log('BUTTONS', num, JSON.stringify((await page.locator('main button:visible').allInnerTexts()).map(T).filter(Boolean).slice(0, 25))); } }
for (const m of ['Approvals', 'Assets', 'Payments']) { await page.locator('nav a, aside a').filter({ hasText: new RegExp('^\\s*' + m + '\\s*$') }).first().click().catch(() => console.log('NO MENU', m)); await page.waitForTimeout(3500); console.log(m.toUpperCase(), T(await page.locator('main').innerText()).slice(0, 300)); }
await b.close();
