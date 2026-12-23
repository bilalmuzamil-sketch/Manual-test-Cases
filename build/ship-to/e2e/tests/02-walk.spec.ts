// 02 · Learn the screens once (labels, how fields and lists are built) before writing the section specs. Makes one ZZ customer.
import { test } from '../../../bill-to/e2e/fixtures/test.js';
import { call, customer, STAMP } from '../../../bill-to/e2e/fixtures/api.js';
import { APP } from '../../../bill-to/e2e/fixtures/boot.js';
import fs from 'fs';
const O = '/tmp/claude-0/shipto/walk'; fs.mkdirSync(O, { recursive: true });
test('02 · walk', async ({ s, page }) => {
  let k = 0; const writes: string[] = []; page.on('request', (r) => { if (r.method() === 'POST' && /\/api\//.test(r.url())) writes.push(r.url().replace(/.*\/api/, '') + ' ' + (r.postData() || '').slice(0, 1500)); });
  const shot = async (n: string) => { await page.waitForTimeout(900); await page.screenshot({ path: `${O}/${++k}-${n}.png` }); fs.writeFileSync(`${O}/${k}-${n}.txt`, page.url() + '\n' + await page.locator('.q-dialog:visible, .q-menu:visible').allInnerTexts().then((a) => a.join('\n=====\n'))); };
  const html = async (n: string) => fs.writeFileSync(`${O}/${n}.html`, await page.locator('.q-dialog:visible').last().evaluate((e) => (e as HTMLElement).outerHTML.replace(/<svg.*?<\/svg>/gs, '<svg/>')));
  const id = await customer(s, `ZZ-ST Walk ${STAMP}`, null, { address_1: '100 Test Street', city: 'Kelowna', state_or_province: 'British Columbia', postal_code: 'V1Y 9T1' }); console.log('CUSTOMER', id);
  await page.goto(`${APP}/customers`); await page.waitForTimeout(4000); await shot('list');
  await page.locator('button:visible').filter({ hasText: /new customer/i }).first().click(); await page.waitForTimeout(1500); await shot('new-customer'); await html('new-customer');
  const d = () => page.locator('.q-dialog:visible').last(); const st = d().locator('label').filter({ hasText: /Ship To/ }).last();
  await st.click(); await shot('shipto-list'); fs.writeFileSync(`${O}/shipto-list.html`, await page.locator('.q-menu:visible').last().innerHTML());
  await page.locator('.q-menu:visible').getByText(/Add Address/).click(); await shot('add-address'); await html('add-address');
  await page.keyboard.press('Escape'); await page.waitForTimeout(800); await page.keyboard.press('Escape'); await page.waitForTimeout(800);
  await page.goto(`${APP}/customers/${id}/contacts`); await page.waitForTimeout(4500); await shot('customer-page'); fs.writeFileSync(`${O}/customer-page.txt`, await page.locator('main').innerText());
  const add = await call(s, `/api/customers/${id}/ship-to-addresses`, { name: 'ZZ Yard', address_1: '7600 Highway 97', address_2: null, city: 'Kelowna', state_or_province: 'British Columbia', postal_code: 'V1X 6A1', country_code: 'CA', phone: null, tax_id: null });
  console.log('ADD', add.status, JSON.stringify(add.j).slice(0, 700)); console.log('LIST', JSON.stringify((await call(s, `/api/customers/${id}/ship-to-addresses`)).j).slice(0, 600));
  await page.reload(); await page.waitForTimeout(4500); await shot('customer-page-with'); console.log('WRITES', writes.join('\n'));
});
