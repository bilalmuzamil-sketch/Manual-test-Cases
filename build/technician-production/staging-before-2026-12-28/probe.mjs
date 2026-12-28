// Sales by Technician: which staging reports have which filter chips (look only, before the feature reaches staging)
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT='/tmp/claude-0/s/009377708766/scratchpad/bp'; fs.mkdirSync(OUT,{recursive:true});
const b = await bootOrigin({ app:'https://app.staging.shopview.com', apiHost:'api.staging.shopview.com', ssoFile:process.env.STAGING_SSO, route:'/reports' });
const { page } = b; const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a';
await page.setViewportSize({width:1700,height:1000});
await page.evaluate(async w=>{ await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:w,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location',JSON.stringify(w)); },WP);
await page.goto('https://app.staging.shopview.com/reports',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(5000);
const links=await page.evaluate(()=>[...document.querySelectorAll('a[href*="/reports/"]')].map(a=>[a.innerText.replace(/\s+/g,' ').trim(),a.getAttribute('href')]));
console.log(JSON.stringify(links)); const t=await page.locator('body').innerText(); console.log(t.slice(0,900)); console.log(b.build||'');
const out=[];
for (const [n,h] of links){ await page.goto('https://app.staging.shopview.com'+h,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(5000);
 const x=await page.locator('body').innerText(); const chips=await page.evaluate(()=>[...document.querySelectorAll('button,[role=button],.q-chip,[role=tab]')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(s=>/:|^(Invoiced|Completed|Summary|Detail)/.test(s)&&s.length<70)); const sum={n,h,url:page.url(),loc:x.includes('Staging Heavy Duty - 9919'),chips:[...new Set(chips)]}; out.push(sum); console.log(JSON.stringify(sum)); await page.screenshot({path:`${OUT}/${n.replace(/\W+/g,'-')}.png`}); }
fs.writeFileSync(OUT+'/probe.json',JSON.stringify(out,null,1)); await b.browser.close();
