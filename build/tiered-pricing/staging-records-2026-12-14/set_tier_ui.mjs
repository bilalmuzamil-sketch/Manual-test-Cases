// Tiered Pricing S10-37: put Zeta Hauling ZZ96929 on "B08 Release Fleet" for work orders, through Edit Customer (staging, ZZ data).
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/home/user/Manual-test-Cases/build/tiered-pricing/staging-records-2026-12-14';
const LOC='b3c8c820-f815-4cf1-8938-10956c5ee71a', CUST='5e28493c-81ad-491f-b1bc-1db01694fc2b';
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/customers' });
const { page } = b; const reqs=[];
page.on('request', r => { if (r.url().includes('api.staging') && r.method()==='POST' && /customer/.test(r.url())) reqs.push({url:r.url(), body:r.postData()}); });
await page.evaluate(async (LOC) => { await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:LOC,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location', JSON.stringify(LOC)); }, LOC);
await page.goto(`https://app.staging.shopview.com/customers/${CUST}`, { waitUntil:'domcontentloaded' }); await page.waitForTimeout(8000);
await page.screenshot({ path:`${OUT}/01-customer-page.png`, fullPage:true });
const t = await page.locator('body').innerText(); fs.writeFileSync(`${OUT}/01-customer-page.txt`, t);
console.log('has Pricing', /Pricing/.test(t), 'loc ok', t.includes('Heavy Duty - 9919'));
const MODE=process.env.MODE||'look';
await page.getByText('edit_note', { exact:true }).first().click({ timeout:15000 });
await page.waitForTimeout(3000);
await page.screenshot({ path:`${OUT}/02-edit-customer.png`, fullPage:true });
const dt = await page.locator('.q-dialog, [role=dialog]').last().innerText().catch(()=>'');
fs.writeFileSync(`${OUT}/02-edit-customer.txt`, dt); console.log(dt.split('\n').filter(l=>/tier|pric|work order|part sale/i.test(l)).join(' | '));
if (MODE==='set') {
  const fld = page.locator('.q-dialog').last().locator('label.q-field, .q-field').filter({ hasText: new RegExp(process.env.FIELD||'Work Order', 'i') }).last();
  await fld.click(); await page.waitForTimeout(1200);
  await page.locator('.q-menu .q-item').filter({ hasText: new RegExp(process.env.OPT||"B08 Release Fleet\\s*$") }).first().click(); await page.waitForTimeout(800);
  await page.screenshot({ path:`${OUT}/03-tier-picked.png`, fullPage:true });
  await page.locator('.q-dialog').last().getByRole('button', { name: /^Save$/ }).click(); await page.waitForTimeout(5000);
  await page.screenshot({ path:`${OUT}/04-after-save.png`, fullPage:true });
  fs.writeFileSync(`${OUT}/04-after-save.txt`, await page.locator('body').innerText());
}
fs.writeFileSync(`${OUT}/requests-${MODE}.json`, JSON.stringify(reqs.map(r=>({url:r.url.replace(/https:\/\/api\.staging\.shopview\.com/,''), keys: (()=>{try{return Object.keys(JSON.parse(r.body||'{}'))}catch{return []}})(), tier:(()=>{try{const j=JSON.parse(r.body||'{}');return Object.fromEntries(Object.entries(j).filter(([k])=>/tier|pric/i.test(k)))}catch{return {}}})()})),null,1));
await b.close?.(); process.exit(0);
