import { boot, uiLocation, pickScrolling } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const WO='0cc5d8de-ffdf-465b-b483-d1502d7f7643', L='37031755-109b-4007-bd10-87cceee4f5af';
const { browser, page, reqs } = await boot({ route: '/' });
await uiLocation(page, 'Staging Lethbridge - 4310');
await page.goto(`https://app.staging.shopview.com/workorders/${WO}/lines`); await page.waitForTimeout(9000);
const menu = async () => page.evaluate(() => [...document.querySelectorAll('.q-menu')].pop()?.innerText.replace(/\n+/g,' | ').slice(0,600));
// lead technician
await page.click('[data-test-id="select_lead_technician"]', { force: true }); await page.waitForTimeout(2000);
await page.keyboard.type('WSR-S10-1', { delay: 80 }); await page.waitForTimeout(2500);
console.log('focused', await page.evaluate(() => document.activeElement?.outerHTML.slice(0,200)));
console.log('lead menu:', await menu());
console.log('picked', await pickScrolling(page, 'WSR-S10-1 Tech A')); await page.waitForTimeout(4000);
await page.keyboard.press('Escape');
// labor kebab
const lab = page.locator(`[data-test-id="line_labor_name_${L}"]`);
const lb = await lab.boundingBox(); console.log('labor box', lb);
await page.screenshot({ path: SP+'wo1b.png' });
// line kebab
await page.click(`[data-test-id="line_number_${L}"]`, { force: true }); await page.waitForTimeout(2000);
console.log('line menu:', await menu());
await page.screenshot({ path: SP+'wo1c.png' });
console.log(JSON.stringify(reqs.filter(r => !/quick-login|change-location/.test(r.u)), null, 1));
await browser.close();
