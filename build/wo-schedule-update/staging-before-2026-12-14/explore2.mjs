import { boot, setLocation } from './boot.mjs';
const SP='/tmp/claude-0/s/009377708766/scratchpad/';
const { browser, page, reqs } = await boot({ route: '/' });
console.log('loc set', await setLocation(page,'f8a8b802-7780-4b16-bf10-343caeb616b2','America/Edmonton'));
await page.goto('https://app.staging.shopview.com/settings/staff'); await page.waitForTimeout(10000);
await page.screenshot({ path: SP+'staff1.png' });
const btns = await page.evaluate(() => [...document.querySelectorAll('button,[data-test-id]')].map(b => (b.getAttribute('data-test-id')||'')+'|'+b.innerText.trim().replace(/\s+/g,' ').slice(0,40)).filter(x=>x.length>1));
console.log(btns.slice(0,60).join('\n'));
await browser.close();
