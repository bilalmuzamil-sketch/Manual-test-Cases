// Creates technician "WSR-S10-<n> Tech A" through the app's own New Staff Member dialog and prints the
// request the UI sends (so later techs can reuse the same body shape). Usage: node create_staff_ui.mjs 1
import { boot, uiLocation } from './boot.mjs';
const n = process.argv[2] || '1';
const LOC = process.argv[3] || 'Staging Lethbridge - 4310';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const { browser, page, reqs } = await boot({ route: '/' });
console.log('location', await uiLocation(page, LOC));
await page.goto('https://app.staging.shopview.com/administration/staff'); await page.waitForTimeout(7000);
await page.click('[data-test-id="button_add_new_staff_member"]'); await page.waitForTimeout(2500);
await page.fill('[data-test-id="input_first_name"]', `WSR-S10-${n}`);
await page.fill('[data-test-id="input_last_name"]', 'Tech A');
await page.fill('[data-test-id="input_email"]', `zz.wsr.s10-${n}.techa@staging.shopview.local`);
async function pick(sel, text) {
  await page.click(`[data-test-id="${sel}"]`); await page.waitForTimeout(1500);
  const items = await page.evaluate(() => [...document.querySelectorAll('.q-menu')].pop()?.innerText.split('\n').filter(Boolean).slice(0, 40));
  console.log(sel, 'options:', JSON.stringify(items));
  await page.locator('.q-menu .q-item').filter({ hasText: text }).first().click({ force: true }); await page.waitForTimeout(800);
  await page.keyboard.press('Escape').catch(()=>{}); await page.waitForTimeout(500);
}
await pick('select_role', /^Technician$/);
await pick('select_location', LOC);
await pick('select_multiple_departments', /^Service$/);
await page.click('[data-test-id="toggle_time_clock"]', { force: true }); await page.waitForTimeout(800);
await page.click('[data-test-id="toggle_technician"]', { force: true }); await page.waitForTimeout(800);
await page.screenshot({ path: SP+`staff-filled-${n}.png` });
await page.click('[data-test-id="button_save_staff"]'); await page.waitForTimeout(6000);
await page.screenshot({ path: SP+`staff-saved-${n}.png` });
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location/.test(r.u)), null, 1));
await browser.close();
