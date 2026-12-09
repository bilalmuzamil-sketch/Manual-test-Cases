import { qbo } from './qlib.mjs';
const { browser, page, shot, ctx } = await qbo('z07');
page.on('response', r => { const s = r.status(); if (s >= 300 && s < 400 || /sign-in|homepage|login/.test(r.url())) console.log('RESP', s, r.url().slice(0, 140), (r.headers()['location'] || '').slice(0, 140)); });
for (const u of ['https://sandbox.qbo.intuit.com/app/homepage', 'https://sandbox.qbo.intuit.com/app/homepage?companyId=9341457694439760']) {
  await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('GOTO', e.message)); await page.waitForTimeout(8000); console.log('LANDED', page.url().slice(0, 140)); }
await browser.close();
