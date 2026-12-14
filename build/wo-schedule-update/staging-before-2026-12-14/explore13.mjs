import { boot, uiLocation } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const SH='aeb03317-86b8-47f2-a5e4-baaafaf22247';
const { browser, page, reqs } = await boot({ route: '/' });
await uiLocation(page, 'Staging Lethbridge - 4310');
await page.goto('https://app.staging.shopview.com/schedule'); await page.waitForTimeout(7000);
await page.locator('button', { hasText: /^Week$/ }).first().click({ force: true }); await page.waitForTimeout(2000);
for (let i=0;i<4;i++){ await page.click('[data-test-id="button_schedule_next"]', { force: true }); await page.waitForTimeout(2500); }
console.log(await page.locator('text=/Jan \\d+ – \\d+, 2027|Jan 11/').first().innerText().catch(()=>'?'));
const ids = await page.evaluate(() => [...document.querySelectorAll('[data-test-id]')].map(b=>b.getAttribute('data-test-id')).filter(x=>/shift/i.test(x)));
console.log(ids.slice(0,30).join(','));
const el = page.locator('[data-test-id="schedule_shift_block"]').first();
console.log(await el.evaluate(e=>e.outerHTML.slice(0,800)));
console.log('count', await el.count());
if (await el.count()) { await el.scrollIntoViewIfNeeded(); await page.waitForTimeout(1000); await page.screenshot({ path: SP+'sched2.png' }); await el.click({ force: true }); await page.waitForTimeout(3000); await page.screenshot({ path: SP+'sched3.png' });
 console.log(await page.evaluate(() => [...document.querySelectorAll('.q-menu [data-test-id], .q-dialog [data-test-id], [role=dialog] [data-test-id]')].map(b=>b.getAttribute('data-test-id')+'|'+b.innerText.trim().replace(/\s+/g,' ').slice(0,50)).join('\n'))); }
await browser.close();
