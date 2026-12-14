// Turns on the "Technician" toggle for WSR-S10-<n> Tech A in Settings → Staff (the app's own edit dialog)
// and prints the request it sends. Usage: node tech_toggle_ui.mjs 1
import { boot, uiLocation } from './boot.mjs';
const n = process.argv[2] || '1';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const { browser, page, reqs } = await boot({ route: '/administration/staff' });
await page.waitForTimeout(4000);
await page.click('[data-test-id="page_search_toggle"]', { force: true }); await page.waitForTimeout(1200);
console.log(await page.evaluate(() => document.activeElement?.outerHTML.slice(0,160)));
await page.keyboard.type(`WSR-S10-${n}`, { delay: 60 }); await page.waitForTimeout(4000);
const row = page.locator('tr', { hasText: `zz.wsr.s10-${n}.techa` }).first();
console.log(await row.evaluate(r => [...r.querySelectorAll('[data-test-id]')].map(x => x.getAttribute('data-test-id')).join(',')));
await row.locator('td').last().locator('button, i, .q-icon').first().click({ force: true }); await page.waitForTimeout(4000);
await page.screenshot({ path: SP+`edit-${n}.png` });
const t = page.locator('[data-test-id="toggle_technician"]');
console.log('tech toggle aria', await t.getAttribute('aria-checked'), 'clock', await page.locator('[data-test-id="toggle_time_clock"]').getAttribute('aria-checked'));
await t.click({ force: true }); await page.waitForTimeout(1000);
console.log('after', await t.getAttribute('aria-checked'));
await page.click('[data-test-id="button_save_staff"]', { force: true }); await page.waitForTimeout(5000);
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location|recent-entities/.test(r.u)), null, 1));
await browser.close();
