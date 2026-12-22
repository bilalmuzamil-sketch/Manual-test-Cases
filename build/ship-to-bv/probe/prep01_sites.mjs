// Ship To preparation, VIEW ONLY: sign in to a QA site, read the build, the current location and the QuickBooks settings page.
// Usage: BR=sv13430|qb1 OUT=<private dir> node prep01_sites.mjs   (sign-in value: /tmp/qa-cookies/<BR>-sso.txt)
import { boot } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const BR = process.env.BR, OUT = `${process.env.OUT}/${BR}`; fs.mkdirSync(OUT, { recursive: true });
const { page, ...r } = await boot(BR, '/customers', 'admin'); page.setDefaultTimeout(12000);
const T = s => (s || '').replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
const snap = async n => { await page.screenshot({ path: `${OUT}/${n}.png` }); const t = await page.locator('body').innerText(); fs.writeFileSync(`${OUT}/${n}.txt`, page.url() + '\n' + t); return T(t); };
await page.waitForTimeout(2500); console.log(BR, 'customers:', (await snap('customers')).slice(0, 260));
await page.goto(`https://${BR}.qa.shopview.com/administration/QuickBooks`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000);
console.log(BR, 'quickbooks:', page.url(), '|', (await snap('quickbooks')).slice(0, 1500));
await page.context().browser().close(); process.exit(0);
