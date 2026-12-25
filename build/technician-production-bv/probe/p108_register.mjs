// QA site: make our own second organization on the internal Register page (Admin, a ShopView login). ALIAS from env; never printed.
import { open, T } from './common.mjs';
const k = await open('p108', '/workorders'), { page } = k; const al = process.env.ALIAS.replace('%s', process.env.ORG || 'orgb'); const hide = s => T(s).split(al).join('<alias>');
await page.goto(`https://${process.env.BR}.qa.shopview.com/register`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000); k.log(page.url(), hide(await page.locator('body').innerText()).slice(0, 500)); await k.shot('register');
if (process.env.GO) { const set = (id, v) => page.locator(`[data-test-id=${id}] input, input[data-test-id=${id}]`).first().fill(v);
  await set('input_administrator_email', al); await set('input_administrator_first_name', 'Test-SV-13755'); await set('input_administrator_last_name', process.env.LAST || 'Olga'); await set('input_company_name', process.env.CO || 'Test-SV-13755 Org B'); await set('input_work_order_start_number', process.env.NUM || '9999'); await k.shot('filled');
  page.on('response', async r => { if (r.request().method() === 'POST' && /\/api\//.test(r.url()) && !/sentry|log/i.test(r.url())) k.log('ANSWER', r.status(), r.url().replace(/https:..[^/]*/, ''), hide(await r.text().catch(() => '')).slice(0, 400)); });
  await page.locator('[data-test-id=button_register]').click(); await page.waitForTimeout(9000); k.log(page.url(), hide(await page.locator('body').innerText()).slice(0, 500)); await k.shot('after'); }
process.exit(0);
