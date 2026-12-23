// QuickBooks US: the Sales Tax page: does it list the states where tax is collected? VIEW ONLY.
import { qb, T } from './qb.mjs'; const { page, see, done } = await qb('qb4', 'QA 1 US');
await page.getByText('Sales Tax', { exact: true }).first().click(); await page.waitForTimeout(11000); console.log('TAX', page.url().split('?')[0], (await see('tax')).slice(150, 1500));
const st = page.getByText(/Sales tax settings|Manage tax settings/i).first(); if (await st.count()) { await st.click(); await page.waitForTimeout(7000); console.log('SETTINGS', page.url().split('?')[0], (await see('settings')).slice(150, 1300)); }
await done();
