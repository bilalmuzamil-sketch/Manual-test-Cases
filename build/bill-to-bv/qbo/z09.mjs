// What does Intuit ask for after choosing the remembered account on the QA company-selection link? Nothing is typed or submitted.
import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z09');
const U = 'https://accounts.intuit.com/app/sign-in?app_group=QBO&asset_alias=Intuit.devx.devx&app_environment=prod&iux_redirect_reason=SELECT_QBO_REALM&start_screen_hint=CompanySelection';
await page.goto(U, { waitUntil: 'domcontentloaded', timeout: 60000 }); await page.waitForTimeout(8000);
console.log('BUTTONS', JSON.stringify((await page.locator('button:visible, [role=button]:visible').allInnerTexts()).map(s => s.replace(/\s+/g, ' ').trim()).filter(Boolean)));
const acct = page.locator('button:visible, [role=button]:visible').filter({ hasText: /Last accessed/ }).first(); if (await acct.count()) { await acct.click(); await page.waitForTimeout(8000); }
const t = await shot('after-account'); console.log('URL', page.url().slice(0, 200)); console.log('TEXT', t.slice(0, 700));
console.log('INPUTS', JSON.stringify(await page.locator('input:visible').evaluateAll(es => es.map(e => [e.type, e.name, e.getAttribute('aria-label') || e.placeholder || '']))));
await browser.close();
