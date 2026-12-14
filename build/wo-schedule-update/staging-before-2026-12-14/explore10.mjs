import { boot, uiLocation, pickScrolling } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const WO='0cc5d8de-ffdf-465b-b483-d1502d7f7643', L='37031755-109b-4007-bd10-87cceee4f5af';
const { browser, page, reqs } = await boot({ route: '/' });
console.log(await uiLocation(page, 'Staging Lethbridge - 4310'));
await page.goto(`https://app.staging.shopview.com/workorders/${WO}/lines`); await page.waitForTimeout(9000);
await page.click('[data-test-id="select_lead_technician"]', { force: true }); await page.waitForTimeout(2000);
console.log('picked', await pickScrolling(page, 'WSR-S10-1 Tech A')); await page.waitForTimeout(5000);
await page.keyboard.press('Escape'); await page.waitForTimeout(1000);
// labor kebab: the more_vert icon right of the labor name
const kb = page.locator(`[data-test-id="line_labor_name_${L}"] ~ *`).first();
const ids = await page.evaluate((L) => { const el = document.querySelector(`[data-test-id="line_labor_name_${L}"]`); return [...el.parentElement.querySelectorAll('[data-test-id]')].map(x=>x.getAttribute('data-test-id')+'|'+x.innerText.trim().slice(0,30)); }, L);
console.log(ids.join('\n'));
await page.screenshot({ path: SP+'wo1d.png' });
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location|recent-entities/.test(r.u)), null, 1));
await browser.close();
