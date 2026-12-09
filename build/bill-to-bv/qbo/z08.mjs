// QA lead 9 Dec 2026: the QA QuickBooks entry is the Intuit company-selection link. Open it with the saved cookies; list the companies offered. Read only.
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z08');
const U = 'https://accounts.intuit.com/app/sign-in?app_group=QBO&asset_alias=Intuit.devx.devx&app_environment=prod&iux_redirect_reason=SELECT_QBO_REALM&start_screen_hint=CompanySelection';
await page.goto(U, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('GOTO', e.message)); await page.waitForTimeout(12000);
const t = await shot('company-selection'); console.log('URL', page.url().slice(0, 200)); console.log('TEXT', t.slice(0, 900));
await browser.close();
