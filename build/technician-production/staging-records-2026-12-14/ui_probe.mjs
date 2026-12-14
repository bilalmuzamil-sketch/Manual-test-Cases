// Look only (one ZZAUTOTEST work order S2-43758): what the work order page and the customer's Payments tab offer after a payment is reversed.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const WO=process.argv[2], OUT=process.argv[3]; fs.mkdirSync(OUT,{recursive:true});
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:'/tmp/qa-cookies/lead-sso.txt', route:'/workorders' });
const { page } = b; const o={};
await page.evaluate(() => localStorage.setItem('location', JSON.stringify('b3c8c820-f815-4cf1-8938-10956c5ee71a')));
await page.goto('https://app.staging.shopview.com/workorders/'+WO,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(8000);
await page.screenshot({path:OUT+'/wo-page.png'}); o.url=page.url();
o.buttons=(await page.locator('button').allInnerTexts()).map(t=>t.replace(/\s+/g,' ').trim()).filter(Boolean).slice(0,60);
// status control
for (const t of ['Invoiced','Paid','Complete']) { const s=page.getByText(t,{exact:true}).first(); if (await s.isVisible().catch(()=>false)) { await s.click().catch(()=>{}); await page.waitForTimeout(1500); o.menuAfter=t; o.menu=(await page.locator('.q-menu .q-item, [role=menuitem], [role=option]').allInnerTexts()).map(x=>x.replace(/\s+/g,' ').trim()); await page.screenshot({path:OUT+'/status-menu.png'}); await page.keyboard.press('Escape'); break; } }
// Finance tab
const fin=page.getByText('Finance',{exact:true}).first(); if(await fin.isVisible().catch(()=>false)){ await fin.click(); await page.waitForTimeout(5000); await page.screenshot({path:OUT+'/finance.png'}); o.financeText=(await page.locator('main').innerText()).replace(/\n+/g,' | ').slice(0,1500);
  const dots=page.locator('button:has-text("more_vert"), button:has-text("more_horiz")'); o.dots=await dots.count();
  for (let i=0;i<Math.min(await dots.count(),4);i++){ await dots.nth(i).click().catch(()=>{}); await page.waitForTimeout(1000); o['menu'+i]=(await page.locator('.q-menu .q-item').allInnerTexts()).map(x=>x.replace(/\s+/g,' ').trim()); await page.screenshot({path:OUT+`/finance-menu-${i}.png`}); await page.keyboard.press('Escape'); await page.waitForTimeout(500);} }
fs.writeFileSync(OUT+'/ui.json',JSON.stringify(o,null,1)); console.log(JSON.stringify(o,null,1).slice(0,4000));
await b.browser.close();
