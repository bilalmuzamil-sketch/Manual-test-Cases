import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z06');
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e=>console.log('GOTO',e.message)); await page.waitForTimeout(12000);
const t = await shot('home'); console.log('URL', page.url()); console.log(t.slice(0, 400));
await browser.close();
