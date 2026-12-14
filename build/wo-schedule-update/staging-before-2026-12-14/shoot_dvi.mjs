// S10-04 at "DVI Test" (its own location, so the rename cannot touch the S10-03 location): renames Teal to
// "WSR-S10-4 Ready" with the pencil in the shift's colour list, then reopens the list and takes the "before" picture.
// Browser time zone Pacific/Fiji (the location's own time zone). No secrets in this file.
import { boot, uiLocation } from './boot.mjs';
import fs from 'fs';
const OUT = new URL('.', import.meta.url).pathname;
const LOC = 'DVI Test', LOC_ID = '39522bc6-abca-4f67-bd12-2840043c2d68', SH = 'be710e2d-7a28-4092-bf77-1de99f152807';
const log = [];
const { browser, page, reqs, who } = await boot({ route: '/', timezoneId: 'Pacific/Fiji' });
console.log('location', await uiLocation(page, LOC));
async function shot(file, label) {
  const st = await page.evaluate(() => ({ loc: localStorage.getItem('location'), tz: localStorage.getItem('timezone'), mode: localStorage.getItem('mode'),
    dark: document.body.classList.contains('body--dark'), header: document.querySelector('[data-test-id="profile_menu_button"]')?.innerText.replace(/\s+/g, ' ').trim(),
    browserTz: Intl.DateTimeFormat().resolvedOptions().timeZone }));
  if (st.loc !== JSON.stringify(LOC_ID) || st.dark || !(st.header || '').includes(LOC)) throw new Error('wrong state ' + JSON.stringify(st));
  await page.screenshot({ path: OUT + file });
  const rec = { file, label, utc: new Date().toISOString(), url: page.url(), ...st }; log.push(rec); console.log('SHOT', JSON.stringify(rec));
}
async function openList() {
  await page.click('[data-test-id="button_desktop_nav_link"]:has-text("Schedule")', { force: true }); await page.waitForTimeout(7000);
  await page.locator('button', { hasText: /^Week$/ }).first().click({ force: true }); await page.waitForTimeout(2500);
  await page.locator('button', { hasText: /^\s*Today\s*$/ }).first().click({ force: true }); await page.waitForTimeout(2500);
  for (let i = 0; i < 4; i++) { await page.click('[data-test-id="button_schedule_next"]', { force: true }); await page.waitForTimeout(2500); }
  const el = page.locator(`[data-shift-id="${SH}"]`).first();
  await el.waitFor({ state: "attached", timeout: 30000 }).catch(async () => { await page.reload(); await page.waitForTimeout(8000); }); await el.evaluate(e => e.scrollIntoView({ block: 'center' })); await page.waitForTimeout(1200);
  await el.click({ force: true }); await page.waitForTimeout(2500);
  await page.click('[data-test-id="button_shift_detail_color"]', { force: true }); await page.waitForTimeout(1500);
  return page.evaluate(() => [...document.querySelectorAll('[data-test-id^="button_color_swatch_"]')].map(b => b.innerText.trim()));
}
console.log('list before rename', await openList());
await page.click('[data-test-id="button_color_label_rename_teal"]', { force: true }); await page.waitForTimeout(1500);
if (process.env.INSPECT) { console.log(await page.evaluate(() => [...document.querySelectorAll('.q-menu [data-test-id], .q-menu input, .q-dialog [data-test-id]')].map(e => e.tagName + '|' + e.getAttribute('data-test-id') + '|' + (e.value ?? '') + '|' + e.innerText?.trim().slice(0, 30)).join('\n'))); await browser.close(); process.exit(0); }
const inp = page.locator('[data-test-id="input_color_label_name"]');
console.log('rename input value', await inp.inputValue());
await inp.fill('WSR-S10-4 Ready'); await page.waitForTimeout(500);
await page.click('[data-test-id="button_color_label_save"]', { force: true }); await page.waitForTimeout(3000);
console.log('rename requests', JSON.stringify(reqs.filter(r => /color-labels/.test(r.u))));
await page.keyboard.press('Escape'); await page.waitForTimeout(800); await page.keyboard.press('Escape'); await page.waitForTimeout(800);
await page.reload(); await page.waitForTimeout(6000);
console.log('list after rename', await openList());
await shot('S10-04-before-shift-color-list.png', 'S10-04 shift card (Tue Jan 12 2027 12:00 PM Fiji) with its colour list open, after renaming Teal to "WSR-S10-4 Ready"');
fs.writeFileSync(OUT + 'shots-dvi.json', JSON.stringify({ user: who, log, renameRequests: reqs.filter(r => /color-labels/.test(r.u)) }, null, 1));
await browser.close();
