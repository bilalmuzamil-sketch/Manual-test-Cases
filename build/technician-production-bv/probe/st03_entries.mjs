// STAGING, look only: the two old clock entries of C10008099 (S2-15119) and C10008100 (S2-33016), on the work order screen, found with the search in the top bar.
import { start } from '../../bill-to-bv/staging-before/lib.mjs';
const T = s => (s || '').replace(/[\w.+-]+@[\w.-]+/g, '<email>').replace(/\s+/g, ' ').trim(), O = process.env.OUT;
const r = await start('st03', '/workorders'), page = r.page; await page.setViewportSize({ width: 1700, height: 1000 });
for (const wo of ['S2-15119', 'S2-33016']) { try { await r.go('/workorders'); await page.waitForTimeout(1500);
  await page.locator('header, .q-header').getByText(/Search customers/).first().click().catch(async () => page.keyboard.press('Control+k')); await page.waitForTimeout(1200);
  await page.keyboard.type(wo, { delay: 40 }); await page.waitForTimeout(5000);
  await page.locator('.q-dialog:visible, .q-menu:visible').last().getByText(wo, { exact: false }).first().click(); await page.waitForTimeout(6000);
  const t = T(await page.locator('main').innerText().catch(() => page.locator('body').innerText())); console.log(wo, page.url().replace(/https:..[^/]*/, ''), '\n ', t.slice(0, 1500)); await page.screenshot({ path: `${O}/st03-${wo}.png` });
 } catch (e) { console.log('FAIL', wo, e.message.split('\n')[0]); await page.screenshot({ path: `${O}/st03-FAIL-${wo}.png` }); } }
process.exit(0);
