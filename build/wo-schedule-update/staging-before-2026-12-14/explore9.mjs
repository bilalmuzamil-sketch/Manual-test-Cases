import { boot } from './boot.mjs';
const { browser, page } = await boot({ route: '/administration/staff' });
await page.waitForTimeout(4000);
console.log(await page.evaluate(() => [...document.querySelectorAll('input,[data-test-id*=search]')].map(b=>b.tagName+'|'+(b.getAttribute('data-test-id')||'')+'|'+(b.getAttribute('placeholder')||'')+'|'+(b.getAttribute('aria-label')||'')).join('\n')));
await browser.close();
