// Renames a work order's line to "WSR-S10-<n> Line 1" in the app's Edit Line dialog and prints the request.
// Usage: node rename_line_ui.mjs <n> <woId> <locationName>
import { boot, uiLocation } from './boot.mjs';
const [n, WO, LOC] = process.argv.slice(2);
const { browser, page, reqs } = await boot({ route: '/' });
await uiLocation(page, LOC);
await page.goto(`https://app.staging.shopview.com/workorders/${WO}/lines`); await page.waitForTimeout(9000);
await page.click('[data-test-id="line_title"]', { force: true }); await page.waitForTimeout(3000);
await page.fill('[data-test-id="input_line_name"]', `WSR-S10-${n} Line 1`); await page.waitForTimeout(500);
await page.click('[data-test-id="button_save_close"]', { force: true }); await page.waitForTimeout(5000);
console.log('title now:', await page.locator('[data-test-id="line_title"]').first().innerText());
console.log('lead:', await page.locator('[data-test-id="select_lead_technician"]').innerText().catch(()=>''));
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location|recent-entities/.test(r.u)), null, 1));
await browser.close();
