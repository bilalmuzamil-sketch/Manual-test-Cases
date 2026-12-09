import { qbo } from './qlib.mjs';
const { browser, page, shot } = await qbo('z01');
await page.goto('https://sandbox.qbo.intuit.com/app/homepage', { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e=>console.log('GOTO',e.message));
await page.waitForTimeout(12000);
const t = await shot('home'); console.log('TITLE', await page.title()); console.log(t.slice(0,600));
await browser.close();
