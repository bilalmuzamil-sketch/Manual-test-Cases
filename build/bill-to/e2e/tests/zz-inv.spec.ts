import { test } from '../fixtures/test.js';
const N = (t: string) => t.replace(/\s+/g, ' ').trim();
test('inv staff sales rep', async ({ page }) => {
  page.on('request', (r) => { if (/\/api\/staff/.test(r.url())) console.log('REQ', r.method(), r.url().slice(0, 220), (r.postData() || '').slice(0, 300)); });
  await page.goto('/administration/staff', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
  console.log('URL', page.url(), N(await page.locator('main').innerText()).slice(0, 300));
  await page.locator('main button, main [role=button]').filter({ hasText: /^\s*search\s*Search\s*$|^\s*Search\s*$/i }).first().click().catch((e) => console.log('nosearchbtn', String(e).slice(0, 100))); await page.waitForTimeout(1000);
  const s = page.locator('main input:visible').first(); console.log('inputs', await page.locator('main input:visible').count()); if (await s.count()) { await s.fill('ZZE2E'); await page.waitForTimeout(4000); }
  const row = page.locator('main tr').filter({ has: page.locator('td', { hasText: /^\s*ZZE2E Chris\s*$/ }) }).filter({ has: page.locator('td', { hasText: /^\s*Lee\s*$/ }) }).first(); console.log('row', await row.count(), N(await row.innerText().catch(() => '')).slice(0, 200));
  console.log('rowbtns', JSON.stringify(await row.locator('button').allInnerTexts()));
  const ed = row.locator('button').filter({ hasText: /edit_note/ }).first(); await ed.click(); await page.waitForTimeout(4000);
  const d = page.locator('.q-dialog:visible').last(); console.log('URL2', page.url(), 'dlg', await d.count());
  const box = (await d.count()) ? d : page.locator('main');
  console.log('TEXT', N(await box.innerText()).slice(0, 1500));
  const tg = box.locator('.q-toggle, [role=switch], [role=checkbox]').filter({ hasText: /Sales Rep/i }); console.log('toggle', await tg.count(), JSON.stringify(await tg.evaluateAll((es) => es.map((e) => [e.textContent?.trim(), e.getAttribute('aria-checked')]))));
  await page.screenshot({ path: '/tmp/claude-0/out/inv-staff-1.png' });
  if (await tg.count() && (await tg.first().getAttribute('aria-checked')) !== 'true') { await tg.first().click(); await page.waitForTimeout(1500); console.log('after click', await tg.first().getAttribute('aria-checked'));
    console.log('btns', JSON.stringify(await box.locator('button:visible').allInnerTexts()));
    const sv = box.locator('button:visible').filter({ hasText: /^\s*(Save|Save & Close)\s*$/i }).last(); console.log('save', await sv.count()); if (await sv.count()) { await sv.click(); await page.waitForTimeout(4000); }
    console.log('notif', JSON.stringify(await page.locator('.q-notification:visible').allInnerTexts())); await page.screenshot({ path: '/tmp/claude-0/out/inv-staff-2.png' }); }
});
