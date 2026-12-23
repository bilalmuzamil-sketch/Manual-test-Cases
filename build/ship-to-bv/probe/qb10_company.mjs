// QuickBooks US company's own address (the tests name its state). VIEW ONLY.
import { qb } from './qb.mjs'; const { page, see, done } = await qb('qb10', 'QA 1 US');
await page.goto('https://sandbox.qbo.intuit.com/app/settings?p=company', { waitUntil: 'domcontentloaded' }).catch(() => {}); await page.waitForTimeout(16000); const t = await see('company'); const i = t.search(/Company address|Address/); console.log('COMPANY', page.url().split('?')[0], i < 0 ? t.slice(600, 1500) : t.slice(Math.max(0, i - 60), i + 260)); await done();
