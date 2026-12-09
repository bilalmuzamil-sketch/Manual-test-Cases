// Read only: sign in to staging AT "QB Location" (id 25a0d576-…, CA, shop MQ123) and list its invoiced work orders (number, customer, total).
import { boot2 } from '/home/user/Manual-test-Cases/build/testing-tools/staging-boot2.mjs';
import fs from 'fs';
const r = await boot2('admin', { route: '/workorders', workplaceId: '25a0d576-b371-4b82-bef4-41ba977f31c2', timezone: 'America/Vancouver' }); const page = r.page;
const T = s => (s || '').replace(/\s+/g, ' ').trim(); fs.mkdirSync('p30', { recursive: true });
await page.goto('https://app.staging.shopview.com/workorders?tab=work_orders', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
console.log('HEADER', T(await page.locator('header').innerText()).slice(-50));
const rows = (await page.locator('main tbody tr').allInnerTexts()).map(T).filter(x => /Invoiced|Paid|Closed/.test(x)).slice(0, 15); console.log('INVOICED ROWS', JSON.stringify(rows));
await page.screenshot({ path: 'p30/01-wo-list.png' }); fs.writeFileSync('p30/01-wo-list.txt', T(await page.locator('main').innerText()).slice(0, 6000));
const all = T(await page.locator('main').innerText()); console.log('NUMBERS', JSON.stringify([...new Set(all.match(/\bS?MQ123-\d+\b|\bS[A-Z0-9]+-\d+\b/g) || [])].slice(0, 30)));
await r.browser?.close?.(); process.exit(0);
