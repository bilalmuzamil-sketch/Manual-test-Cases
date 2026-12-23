import { start } from './lib.mjs'; const { page, go, log, pop, done, dump } = await start('w50', '/customers');
await go('/administration/settings', 2500); await page.locator('.q-tab').filter({ hasText: /^Work Orders/ }).first().click(); await page.waitForTimeout(1500);
log(await page.locator('.q-toggle:visible').evaluateAll(e => e.map(x => [x.getAttribute('data-test-id'), x.getAttribute('aria-label'), x.getAttribute('aria-checked')].join('|')))); log(await page.locator('button:visible').evaluateAll(e => e.map(x => x.innerText.trim() + '|' + x.disabled).slice(-3)));
await done();
