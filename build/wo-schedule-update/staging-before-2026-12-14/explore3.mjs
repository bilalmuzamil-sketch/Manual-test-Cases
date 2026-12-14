import { boot } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const { browser, page, reqs } = await boot({ route: '/' });
await page.click('[data-test-id="profile_menu_button"]'); await page.waitForTimeout(2000);
console.log(await page.evaluate(() => [...document.querySelectorAll('.q-menu')].map(m=>m.innerText.replace(/\s+/g,' ')).join('\n')));
console.log(await page.evaluate(() => [...document.querySelectorAll('.q-menu [data-test-id]')].map(b=>b.getAttribute('data-test-id')+'|'+b.innerText.trim().replace(/\s+/g,' ').slice(0,50)).join('\n')));
await page.screenshot({ path: SP+'menu.png' });
await browser.close();
