// STAGING, look only: build number, location, and the Reports menu: is Technician Production there?
import { start } from '../../bill-to-bv/staging-before/lib.mjs';
const T = s => (s || '').replace(/[\w.+-]+@[\w.-]+/g, '<email>').replace(/\s+/g, ' ').trim();
const r = await start('st01', '/workorders'), page = r.page || r.r.page; page.setDefaultTimeout(12000);
try { await page.setViewportSize({ width: 1700, height: 1000 }); await page.waitForTimeout(3000);
console.log('BUILD', await page.evaluate(() => document.querySelector('meta[name=app-version]')?.content), page.url());
console.log('HDR', T(await page.locator('header, .q-header').first().innerText()).slice(0, 220));
await page.locator('header, .q-header').getByText('Reports', { exact: true }).first().click(); await page.waitForTimeout(2000);
const t = T(await page.locator('body').innerText()); console.log('MENU', (t.match(/PERFORMANCE.*?(PARTS|FINANCE)/i) || [t.slice(0, 700)])[0]);
await page.screenshot({ path: process.env.OUT + '/st01/reports.png' }); } catch (e) { console.log('FAIL', e.message.split('\n')[0]); }
process.exit(0);
