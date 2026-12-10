// portallib.mjs — 10 Dec 2026, Bill To portal tests on sv12289's Customer Portal (shopview-portal-feature-branch-xn74b9.laravel.cloud): sign in AS A CUSTOMER
// CONTACT in a fresh browser (no shop cookies). Contacts were made by seedportal.mjs with plus-addresses of the QA lead's mailbox (tag bt1327…) and registered by
// p89_accept.mjs with the password in /tmp/claude-0/portal-pass (never committed). Usage: const P = await portal('BT-S16-6 Solo Contact'); P.page …
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; const { chromium } = pkg;
export const BASE = 'https://shopview-portal-feature-branch-xn74b9.laravel.cloud';
const TAG = { 'BT-S16-1 Payer Contact': 'bt1327s161payer', 'BT-S16-6 Solo Contact': 'bt1327s166solo', 'BT-S16-7 Payer Contact': 'bt1327s167payer', 'BT-S16-2 Fleet Contact': 'bt1327s162fleet', 'BT-S16-3 Fleet Contact': 'bt1327s163fleet', 'BT-S16-3 Payer Contact': 'bt1327s163payer' };
export async function portal(who, { width = 1440, dpr = 2 } = {}) { const [LOC, DOM] = fs.readFileSync('/tmp/claude-0/mailbase', 'utf8').trim().split('@'); const email = `${LOC}+${TAG[who]}@${DOM}`; const PW = fs.readFileSync('/tmp/claude-0/portal-pass', 'utf8').trim();
  const browser = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox'] });
  const ctx = await browser.newContext({ viewport: { width, height: 900 }, deviceScaleFactor: dpr, ignoreHTTPSErrors: true, timezoneId: 'Asia/Karachi' }); const page = await ctx.newPage();
  await page.goto(BASE + '/login', { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(4000);
  await page.locator('input[type=email], input[name=email]').first().fill(email); await page.locator('input[type=password]').first().fill(PW);
  await page.getByRole('button', { name: /Log in|Sign in|Login/i }).first().click(); await page.waitForTimeout(7000);
  return { browser, ctx, page, close: () => browser.close() }; }
