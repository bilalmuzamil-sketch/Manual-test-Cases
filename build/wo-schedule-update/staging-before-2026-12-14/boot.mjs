// boot.mjs — staging browser sign-in with FIXED screenshot conditions (no secrets: reads the
// sv_sso_session value at runtime from /tmp/qa-cookies/lead-sso.txt). Same recipe as
// build/testing-tools/qa-branch-boot.mjs bootOrigin(), but the context carries the comparison
// conditions: 1600x1000, deviceScaleFactor 2, explicit timezoneId, light colour scheme.
import pw from '/opt/node22/lib/node_modules/playwright/index.js';
import fs from 'fs';
const { chromium } = pw;
export const APP = 'https://app.staging.shopview.com';
export const APIH = 'api.staging.shopview.com';
export const BROWSER_TZ = 'America/Edmonton';

export async function boot({ route = "/", timezoneId = BROWSER_TZ, key = "admin" } = {}) {
  const PORT = fs.readFileSync('/tmp/atlassian/bridge-port.txt', 'utf8').trim();
  const m = /sv_sso_session=([^;\s]+)/.exec(fs.readFileSync('/tmp/qa-cookies/lead-sso.txt', 'utf8'));
  const sso = { name: 'sv_sso_session', value: m[1], path: '/', secure: true, sameSite: 'None' };
  const browser = await chromium.launch({
    executablePath: process.env.CHROME_BIN || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',
    headless: true, proxy: { server: `http://127.0.0.1:${PORT}` },
    args: ['--no-sandbox', '--ignore-certificate-errors'],
  });
  const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2,
    timezoneId, colorScheme: 'light', locale: 'en-US', ignoreHTTPSErrors: true });
  await ctx.addCookies([{ ...sso, domain: APIH }, { ...sso, domain: new URL(APP).host }]);
  const page = await ctx.newPage();
  page.setDefaultTimeout(60000);
  const reqs = [];
  page.on('request', r => { if (r.url().includes(APIH) && r.method() !== 'GET' && r.method() !== 'OPTIONS') reqs.push({ m: r.method(), u: r.url().split(APIH)[1], b: r.postData() }); });
  await page.goto(`${APP}/login`, { waitUntil: 'domcontentloaded' });
  const btn = page.locator(`button:has-text("${key === "tech" ? "Tech" : "Admin"}")`).first();
  for (let w = 0; w < 20 && !(await btn.count()); w++) await page.waitForTimeout(1500);
  let ok = false;
  for (let a = 1; a <= 3 && !ok; a++) {
    await btn.click().catch(() => {});
    await page.waitForTimeout(9000);
    ok = (await page.evaluate(() => !!localStorage.getItem('user'))) && !/\/login/.test(page.url());
  }
  if (!ok) throw new Error('not signed in: ' + page.url());
  // light mode, the app's own setting (profile menu stores localStorage.mode)
  const mode = await page.evaluate(() => localStorage.getItem('mode'));
  const who = await page.evaluate(() => { const u = JSON.parse(localStorage.getItem('user') || 'null'); return u?.data?.details?.name || u?.data?.name || null; });
  if (route !== '/') { await page.goto(APP + route, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); }
  return { browser, ctx, page, reqs, mode, who };
}

// switch the browser session's location with the app's own endpoint, then reload
export async function setLocation(page, workplaceId, tz) {
  const r = await page.evaluate(async ([id, tz]) => {
    const res = await fetch('https://api.staging.shopview.com/api/iam/change-location', { method: 'POST', credentials: 'include',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify({ workplace_id: id, workplace_timezone: tz }) });
    return res.status;
  }, [workplaceId, tz]);
  return r;
}
export const nowUtc = () => new Date().toISOString();

// Change location the way a tester does: profile menu → "Change Location" select → pick the name.
export async function uiLocation(page, name) {
  await page.click('[data-test-id="profile_menu_button"]'); await page.waitForTimeout(1500);
  const cur = await page.locator('[data-test-id="profile_menu_button"]').innerText().catch(() => '');
  if (cur.includes(name)) { await page.keyboard.press('Escape'); return 'already: ' + cur.trim(); }
  await page.click('[data-test-id="select_location"]'); await page.waitForTimeout(1500);
  await page.locator('.q-menu .q-item', { hasText: name }).last().click({ force: true });
  await page.waitForTimeout(8000);
  await page.keyboard.press('Escape').catch(() => {});
  return await page.locator('[data-test-id="profile_menu_button"]').innerText();
}

// Pick an option from an open Quasar virtual-scroll menu by scrolling until it renders.
export async function pickScrolling(page, text) {
  for (let i = 0; i < 80; i++) {
    const it = page.locator('.q-menu .q-item').filter({ hasText: text }).first();
    if (await it.count()) { await it.scrollIntoViewIfNeeded().catch(() => {}); await it.click({ force: true }); return true; }
    await page.evaluate(() => { const m = [...document.querySelectorAll('.q-menu')].pop(); const sc = m?.querySelector('.q-virtual-scroll, .scroll') || m; if (sc) sc.scrollTop += 250; });
    await page.waitForTimeout(250);
  }
  return false;
}
