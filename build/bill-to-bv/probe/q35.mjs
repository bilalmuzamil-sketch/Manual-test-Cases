// 10 Dec 2026 — sv12289, staff side of the portal (avatar menu -> "Customer Portal New"): does the portal hold OUR invoice
// INV-S12289-20282 yet (positive control for the payer contact's empty Invoices list)? Only rows naming our records are printed or
// kept — the staff portal lists every customer's invoices, which stay out of the repo.
import { start } from './lib.mjs'; import fs from 'fs';
const OUT = 'q35'; const K0 = await start(OUT, '/dashboard'); const { page } = K0; const T = s => (s || '').replace(/\s+/g, ' ').trim();
await page.locator('header').getByText(/ - \d+|Center|Location/).last().click({ force: true }).catch(() => {}); await page.waitForTimeout(1500);
const it = page.locator('.q-menu:visible .q-item').filter({ hasText: /Customer Portal/ }).first();
const [P] = await Promise.all([page.context().waitForEvent('page', { timeout: 20000 }), it.click()]); await P.waitForLoadState('load').catch(() => {}); await P.waitForTimeout(8000);
console.log('STAFF PORTAL', P.url().split('/').slice(3).join('/'), 'MENU', JSON.stringify((await P.locator('a').allInnerTexts()).map(T).filter(x => x && x.length < 30).slice(0, 30)));
for (const q of ['S12289-20282', 'Test-SV-12289 PV']) { const s = P.locator('input[type=search], input[placeholder*=Search i]').first(); if (await s.count()) { await s.fill(q); await P.waitForTimeout(4000); }
  const rows = (await P.locator('tr, [role=row]').allInnerTexts()).map(T).filter(x => /Test-SV-12289|S12289-20282/.test(x)); console.log('SEARCH', q, 'OUR ROWS', JSON.stringify(rows.slice(0, 5))); }
await K0.r.browser.close(); process.exit(0);
