import { boot } from './boot.mjs';
const { browser, page, mode, who } = await boot({ route: '/schedule' });
console.log('who', who, 'mode', mode, page.url());
await page.screenshot({ path: '/tmp/claude-0/s/009377708766/scratchpad/x1.png' });
const txt = await page.evaluate(() => document.body.innerText.slice(0, 2500));
console.log(txt);
const ls = await page.evaluate(() => Object.keys(localStorage));
console.log(ls);
await browser.close();
