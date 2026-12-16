import { test } from '../fixtures/test.js';
import * as fs from 'node:fs';
const N = (t: string) => t.replace(/\s+/g, ' ').trim();
test('inv qb + key + sbc', async ({ page }) => {
  test.setTimeout(10 * 60_000);
  page.on('request', (r) => { if (/customers|open-api|bookkeeping/.test(r.url()) && /api\./.test(r.url())) console.log('REQ', r.method(), r.url().slice(0, 230)); });
  // item 3: QuickBooks page at the current location (Lethbridge)
  await page.goto('/administration/QuickBooks', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(8000);
  console.log('QB', page.url(), '|', N(await page.locator('header').innerText()).slice(-40), '|', N(await page.locator('main').innerText()).slice(0, 400)); await page.screenshot({ path: '/tmp/claude-0/out/inv-qb-lethbridge.png' });
  // item 5: Sales By Customer Customer chip
  await page.goto('/reports/sales-by-customer', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(7000);
  await page.locator('main button', { hasText: /Customer:/ }).first().click(); await page.waitForTimeout(2000); const m = page.locator('.q-menu').last();
  console.log('MENU0', N(await m.innerText()).slice(0, 400), 'inputs', await m.locator('input').count());
  for (const n of ['BT-REG-1 Branch 13621', 'BT-REG-9 Branch']) { const inp = m.locator('input').first(); await inp.fill(''); await inp.pressSequentially(n, { delay: 30 }); await page.waitForTimeout(6000);
    console.log('TYPED', n, '|', N(await m.innerText()).slice(0, 500)); console.log('OPTS', JSON.stringify(await m.locator('.filter-panel__option, label, .q-item, [role=checkbox], [role=option]').evaluateAll((es) => es.slice(0, 8).map((e) => [e.tagName, e.className.slice(0, 40), e.getAttribute('role'), (e.textContent || '').trim().slice(0, 60)])))); await page.screenshot({ path: `/tmp/claude-0/out/inv-sbc-${n.slice(0, 8)}.png` }); }
  await page.keyboard.press('Escape'); await page.waitForTimeout(1000);
  // item 4: Open API key
  await page.goto('/administration/open-api', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(6000); console.log('OAPI', N(await page.locator('main').innerText()).slice(0, 500));
  await page.getByRole('button', { name: /Create API Key/ }).click(); await page.waitForTimeout(2500); const d = page.locator('.q-dialog:visible').last(); console.log('DLG', N(await d.innerText()).slice(0, 900));
  await d.locator('input').first().fill('ZZAUTOTEST Bill To e2e 16 Dec'); for (const cb of await d.locator('[role=checkbox]').all()) { if ((await cb.getAttribute('aria-checked')) !== 'true') await cb.click(); }
  await page.waitForTimeout(500); console.log('SCOPES', JSON.stringify(await d.locator('[role=checkbox]').evaluateAll((es) => es.map((e) => [(e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 40), e.getAttribute('aria-checked')]))));
  await page.screenshot({ path: '/tmp/claude-0/out/inv-key-form.png' });
  await d.locator('button').filter({ hasText: /Create|Generate|Save/ }).last().click(); await page.waitForTimeout(3500); const d2 = page.locator('.q-dialog:visible').last(); const txt = await d2.innerText().catch(() => '');
  const vals = await d2.locator('input, textarea, code, pre').evaluateAll((es) => es.map((e: any) => e.value || e.textContent || '')).catch(() => []);
  const key = [...vals, ...txt.split(/\s+/)].map((x: string) => x.trim()).filter((x: string) => /^svk_/.test(x) || (x.length >= 24 && /^[A-Za-z0-9_\-.]+$/.test(x))).sort((a: string, b: string) => b.length - a.length)[0];
  fs.mkdirSync('/tmp/svapi', { recursive: true, mode: 0o700 }); if (key) { fs.writeFileSync('/tmp/svapi/staging-key', key, { mode: 0o600 }); fs.chmodSync('/tmp/svapi/staging-key', 0o600); }
  console.log('KEY saved', !!key, key ? key.length : 0, key ? key.slice(0, 4) : '', '| dlg2', N(txt).replace(/svk_\S+/g, 'svk_…').slice(0, 300));
});
