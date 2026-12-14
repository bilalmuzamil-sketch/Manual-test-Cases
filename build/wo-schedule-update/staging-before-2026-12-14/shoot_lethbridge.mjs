// "Before" screenshots for S10-01, S10-02, S10-03, S10-06 and S10-08 at Staging Lethbridge - 4310 (WO/Schedule Update).
// Conditions: DEV MODE "Admin" quick-login user, 1600x1000, deviceScaleFactor 2, light mode, browser time zone
// America/Edmonton (the location's own time zone). Every page is checked for the header location name and for
// localStorage.location before its picture is taken. No secrets in this file.
import { boot, uiLocation } from './boot.mjs';
import fs from 'fs';
const OUT = new URL('.', import.meta.url).pathname;
const LOC = 'Staging Lethbridge - 4310', LOC_ID = 'f8a8b802-7780-4b16-bf10-343caeb616b2';
const log = [];
const { browser, page, who } = await boot({ route: '/', timezoneId: 'America/Edmonton' });
await uiLocation(page, LOC);
async function check(label) {
  const st = await page.evaluate(() => ({ loc: localStorage.getItem('location'), tz: localStorage.getItem('timezone'), mode: localStorage.getItem('mode'),
    light: document.body.classList.contains('body--light'), dark: document.body.classList.contains('body--dark'),
    header: document.querySelector('[data-test-id="profile_menu_button"]')?.innerText.replace(/\s+/g, ' ').trim() ?? null,
    browserTz: Intl.DateTimeFormat().resolvedOptions().timeZone }));
  const inAcc = new URL(page.url()).pathname.startsWith('/accounting');
  const ok = st.loc === JSON.stringify(LOC_ID) && !st.dark && st.mode === '"light"' && (inAcc || (st.header || '').includes(LOC));
  if (!ok) throw new Error(`${label}: wrong state ${JSON.stringify(st)}`);
  return st;
}
async function shot(file, label) {
  const st = await check(label);
  await page.screenshot({ path: OUT + file });
  const rec = { file, label, utc: new Date().toISOString(), url: page.url(), ...st };
  log.push(rec); console.log('SHOT', JSON.stringify(rec));
}
const nav = async (t) => { await page.click(`[data-test-id="button_desktop_nav_link"]:has-text("${t}")`, { force: true }); await page.waitForTimeout(7000); };
const center = async (sel) => { const el = page.locator(sel).first(); await el.evaluate(e => e.scrollIntoView({ block: 'center' })); await page.waitForTimeout(1500); return el; };
const weekTitle = async () => (await page.evaluate(() => [...document.querySelectorAll('div,span')].map(e => e.innerText).find(t => /^[A-Z][a-z]{2} \d+ – \d+, \d{4}$/.test(t?.trim() || ''))))?.trim();

// ---- S10-01 and S10-02: Schedule, Week view
await nav('Schedule');
await page.locator('button', { hasText: /^Week$/ }).first().click({ force: true }); await page.waitForTimeout(2500);
for (let i = 0; i < 4; i++) { await page.click('[data-test-id="button_schedule_next"]', { force: true }); await page.waitForTimeout(2500); }
console.log('week', await weekTitle());
await center('[data-shift-id="43831f85-7db9-4ce2-9ec2-04aee3f31e0d"]');
console.log('S10-01 blocks', await page.evaluate(() => [...document.querySelectorAll('[data-test-id="schedule_shift_block"]')].filter(e => /WSR-S10-1 /.test(e.getAttribute('aria-label'))).map(e => e.className.match(/schedule-block--(\w+)/g).join(' '))));
await shot('S10-01-before-schedule-week-view.png', 'S10-01 Schedule Week view Jan 11-17 2027, row WSR-S10-1 Tech A scrolled into view');
await page.click('[data-test-id="button_schedule_next"]', { force: true }); await page.waitForTimeout(3500);
console.log('week', await weekTitle());
await center('[data-shift-id="db5ced0a-3f9c-4385-90c3-f3e7ce28af43"]');
console.log('S10-02 blocks', await page.evaluate(() => [...document.querySelectorAll('[data-test-id="schedule_shift_block"]')].filter(e => /WSR-S10-2 /.test(e.getAttribute('aria-label'))).map(e => e.className.match(/schedule-block--(\w+)/g).join(' '))));
await shot('S10-02-before-schedule-week-view.png', 'S10-02 Schedule Week view Jan 18-24 2027, row WSR-S10-2 Tech A scrolled into view');

// ---- S10-03: open the shift, open its colour list
await page.click('[data-test-id="button_schedule_prev"]', { force: true }); await page.waitForTimeout(3500);
console.log('week', await weekTitle());
const s3 = await center('[data-shift-id="c6a92e31-904c-4e97-aced-f55b3df2ed1f"]');
await s3.click({ force: true }); await page.waitForTimeout(2500);
await page.click('[data-test-id="button_shift_detail_color"]', { force: true }); await page.waitForTimeout(1500);
console.log('S10-03 list', await page.evaluate(() => [...document.querySelectorAll('[data-test-id^="button_color_swatch_"]')].map(b => b.innerText.trim())));
await shot('S10-03-before-shift-color-list.png', 'S10-03 shift card (Tue Jan 12 2027 12:00 PM) with its colour list open');
await page.keyboard.press('Escape'); await page.waitForTimeout(800); await page.keyboard.press('Escape'); await page.waitForTimeout(800);

// ---- S10-06: Work Orders, All, List, Search
await nav('Work Orders');
await page.click('[data-test-id="tab_all"]', { force: true }); await page.waitForTimeout(3000);
await page.click('[data-test-id="display_option_list"]', { force: true }); await page.waitForTimeout(3000);
await page.click('[data-test-id="page_search_toggle"]', { force: true }); await page.waitForTimeout(1000);
await page.keyboard.type('WSR-S10-6 Customer', { delay: 50 }); await page.waitForTimeout(6000);
console.log('S10-06 rows', await page.evaluate(() => [...document.querySelectorAll('[data-test-id^="work_order_list_row_"]')].map(r => r.innerText.replace(/\s+/g, ' ').slice(0, 160))));
await shot('S10-06-before-work-orders-list-row.png', 'S10-06 Work Orders, All tab, List display, searched "WSR-S10-6 Customer"');

// ---- S10-08: module menu, then AccountingHub
await page.click('[data-test-id="module_selector_trigger"]', { force: true }); await page.waitForTimeout(2000);
await shot('S10-08-before-module-menu-shophub.png', 'S10-08 module menu opened from ShopHub (Work Orders screen behind)');
await page.click('[data-test-id="module_selector_row_accounting"]', { force: true }); await page.waitForTimeout(8000);
await page.click('[data-test-id="module_selector_trigger"]', { force: true }); await page.waitForTimeout(2000);
await shot('S10-08-before-module-menu-accountinghub.png', 'S10-08 module menu opened from AccountingHub (Dashboard behind); AccountingHub header shows no location name');
await page.keyboard.press('Escape'); await page.waitForTimeout(1000);
await shot('S10-08-before-accountinghub-dashboard-selected-item.png', 'S10-08 AccountingHub Dashboard, side menu item Dashboard selected');
await page.goto('https://app.staging.shopview.com/explore-accounting'); await page.waitForTimeout(7000);
log.push({ label: 'S10-08 Explore AccountingHub', utc: new Date().toISOString(), result: 'redirected to ' + page.url() });
console.log('explore ->', page.url());
await page.click('[data-test-id="accounting_nav_bills"]', { force: true }); await page.waitForTimeout(6000);
const nb = page.locator('button, a', { hasText: /^\s*(add\s*)?New bill\s*$/i }).first();
console.log('new bill buttons', await nb.count());
await nb.click({ force: true }); await page.waitForTimeout(6000);
console.log('chip', await page.locator('[data-test-id="sync_chip"]').count(), page.url());
await shot('S10-08-before-new-bill-sync-chip.png', 'S10-08 AccountingHub Bills > New bill page (not saved) showing the "Won\'t sync to ShopView" chip');
fs.writeFileSync(OUT + 'shots-lethbridge.json', JSON.stringify({ user: who, log }, null, 1));
await browser.close();
