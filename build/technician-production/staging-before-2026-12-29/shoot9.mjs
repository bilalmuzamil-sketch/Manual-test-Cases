// Does "Last quarter" on My Timesheets hold more rows than the first load? Look only.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const b=await bootOrigin({app:'https://app.staging.shopview.com',apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-29-sso.txt',route:'/timesheets'}); const {page}=b; await page.setViewportSize({width:1700,height:1000}); await page.waitForTimeout(6000); page.setDefaultTimeout(8000);
await page.getByText(/Date Range:/).first().click(); await page.waitForTimeout(1000); await page.getByText('Last quarter',{exact:true}).last().click(); await page.waitForTimeout(3500); await page.keyboard.press('Escape');
const rd=()=>page.evaluate(()=>{const r=[...document.querySelectorAll('tbody tr')].map(x=>x.innerText.replace(/\s+/g,' ').trim()).filter(Boolean); return [r.length,r[0],r[r.length-2],r[r.length-1],location.search]});
console.log(await rd()); for(let i=0;i<4;i++){ await page.mouse.move(850,600); await page.mouse.wheel(0,3000); await page.waitForTimeout(1500);} console.log(await rd()); await b.browser.close();
