// QuickBooks: open a company (COMPANY) and its Invoices list; are my Test-SV-13430 invoices there?
import { qb, T } from './qb.mjs'; const { page, see, done } = await qb('qb1' + (process.env.TAG2 || ''), process.env.COMPANY || 'QA 1 CA');
if (/sandbox\.qbo/.test(page.url())) { await page.goto('https://sandbox.qbo.intuit.com/app/invoices', { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(12000); const t = await see('invoices'); console.log('INVOICES', t.slice(0, 300)); console.log('MINE', (t.match(/.{60}Test-SV-13430.{80}/g) || []).slice(0, 8)); }
await done();
