// Opens one shift on the Schedule (Week view) and picks a colour from its colour list, printing the list and the
// request the app sends. Usage: node color_ui.mjs <shiftId> <weeksAheadFromToday> <ColourName> [locationName]
import { boot, uiLocation } from './boot.mjs';
const [SH, weeks, COLOR, LOC = 'Staging Lethbridge - 4310'] = process.argv.slice(2);
const { browser, page, reqs } = await boot({ route: '/' });
await uiLocation(page, LOC);
await page.goto('https://app.staging.shopview.com/schedule'); await page.waitForTimeout(7000);
await page.locator('button', { hasText: /^Week$/ }).first().click({ force: true }); await page.waitForTimeout(2000);
for (let i = 0; i < +weeks; i++) { await page.click('[data-test-id="button_schedule_next"]', { force: true }); await page.waitForTimeout(2500); }
const el = page.locator(`[data-shift-id="${SH}"]`).first();
await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(800); await el.click({ force: true }); await page.waitForTimeout(2500);
await page.click('[data-test-id="button_shift_detail_color"]', { force: true }); await page.waitForTimeout(1500);
console.log('LIST', await page.evaluate(() => [...document.querySelectorAll('.q-menu')].pop()?.innerText.replace(/\n+/g, ' | ')));
await page.locator('.q-menu .q-item').filter({ hasText: new RegExp('^\\s*(check)?\\s*' + COLOR + '\\s*(edit)?\\s*$') }).first().click({ force: true });
await page.waitForTimeout(3000);
console.log('NOW', await page.locator('[data-test-id="button_shift_detail_color"]').innerText());
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location|recent-entities/.test(r.u))));
await browser.close();
