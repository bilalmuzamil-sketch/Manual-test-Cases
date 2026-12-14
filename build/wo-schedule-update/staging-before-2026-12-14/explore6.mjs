import { boot, uiLocation } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const { browser, page, reqs } = await boot({ route: '/' });
console.log(await uiLocation(page, 'Staging Lethbridge - 4310'));
await page.goto('https://app.staging.shopview.com/workorders/0cc5d8de-ffdf-465b-b483-d1502d7f7643/lines'); await page.waitForTimeout(9000);
await page.screenshot({ path: SP+'wo1.png' });
console.log(await page.evaluate(() => [...document.querySelectorAll('[data-test-id]')].map(b=>b.getAttribute('data-test-id')+'|'+b.innerText.trim().replace(/\s+/g,' ').slice(0,50)).filter(x=>/line|tech|Tech|kebab|menu|edit/i.test(x)).slice(0,80).join('\n')));
await browser.close();
