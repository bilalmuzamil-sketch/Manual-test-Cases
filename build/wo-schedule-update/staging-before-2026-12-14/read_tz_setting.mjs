// Reads the app's time-zone setting as a tester sees it: Settings > Settings and Settings > Locations (read only).
import { boot, uiLocation } from './boot.mjs';
const { browser, page } = await boot({ route: '/' });
for (const LOC of ['Staging Lethbridge - 4310', 'DVI Test']) {
  await uiLocation(page, LOC);
  await page.goto('https://app.staging.shopview.com/administration/settings'); await page.waitForTimeout(7000);
  const t = await page.evaluate(() => document.body.innerText);
  console.log(LOC, 'SETTINGS tz lines:', t.split('\n').filter(l => /time ?zone|timezone|America|Pacific/i.test(l)).slice(0, 8));
  await page.goto('https://app.staging.shopview.com/administration/locations'); await page.waitForTimeout(7000);
  const t2 = await page.evaluate(() => document.body.innerText);
  console.log(LOC, 'LOCATIONS tz lines:', t2.split('\n').filter(l => /time ?zone|America\/|Pacific\/|Lethbridge|DVI/i.test(l)).slice(0, 12));
}
await browser.close();
