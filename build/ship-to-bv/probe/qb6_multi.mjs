// QuickBooks: search several numbers (NUMS, comma separated) and list what each returns. VIEW ONLY.
import { qb, T } from './qb.mjs'; const { page, see, done } = await qb('qb6', process.env.COMPANY || 'QA 1 CA');
for (const n of process.env.NUMS.split(',')) { const s = page.locator('input[placeholder*="Navigate" i]:visible, input[aria-label*="Search" i]:visible, input[placeholder*="Search" i]:visible').first(); await s.click(); await s.fill(''); await s.fill(n); await page.waitForTimeout(5000); const t = await see('r-' + n); const i = t.indexOf('Ask Intuit'); console.log(n, '=>', t.slice(i, i + 450)); }
await done();
