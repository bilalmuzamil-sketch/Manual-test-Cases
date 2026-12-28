// Internal Work Orders, December 1 to 26, 2026 (closed days that hold work), both tables. Look only.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs'; import fs from 'fs';
const OUT=new URL('.',import.meta.url).pathname,A='https://app.staging.shopview.com',WP='b3c8c820-f815-4cf1-8938-10956c5ee71a';
const b=await bootOrigin({app:A,apiHost:'api.staging.shopview.com',ssoFile:process.env.STAGING_SSO,route:'/reports'}); const {page}=b; await page.setViewportSize({width:1700,height:1000});
await page.evaluate(async w=>{ await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:w,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location',JSON.stringify(w)); },WP);
await page.goto(A+'/reports/internal-work-orders?range=this_month',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(8000);
const log={when_utc:new Date().toISOString(),out:[]};
const shot=async n=>{ await page.mouse.move(850,5); await page.waitForTimeout(600); await page.screenshot({path:`${OUT}/${n}.png`}); const t=(await page.locator('.q-page').first().innerText()).replace(/\s+/g,' '); log.out.push({n,url:page.url().replace(A,''),text:t.slice(0,1500),end:t.slice(-300)}); console.log(n,page.url().replace(A,''),'|',t.slice(0,300),'…',t.slice(-200)); };
await page.locator('button').filter({hasText:/Date:/}).first().click(); await page.waitForTimeout(1500);
for (const d of ['1','26']){ await page.locator('.q-menu .q-date__calendar-item--in').getByText(d,{exact:true}).first().click(); await page.waitForTimeout(500); }
await page.locator('.q-menu').getByText('Apply',{exact:true}).click(); await page.waitForTimeout(6000);
const S=()=>page.evaluate(()=>{let best=null,bh=0;for(const el of document.querySelectorAll('*')){const c=getComputedStyle(el);if((c.overflowY==='auto'||c.overflowY==='scroll')&&el.scrollHeight>el.clientHeight+20&&el.clientHeight>200&&el.clientWidth>900&&el.scrollHeight>bh){best=el;bh=el.scrollHeight;}} if(!best) return null; const p=best.scrollTop; best.scrollTop=p+best.clientHeight-100; return [p,best.scrollTop,best.scrollHeight,best.clientHeight];});
for (const [tab,n] of [[null,'BEFORE-Internal-Work-Orders-Dec'],['By Technician','BEFORE-Internal-Work-Orders-Dec-by-technician']]){ if(tab){ await page.getByText(tab,{exact:true}).first().click(); await page.waitForTimeout(3000);} for(let i=1;i<7;i++){ await shot(`${n}-part0${i}`); const s=await S(); console.log(JSON.stringify(s)); if(!s||s[0]===s[1]) break; await page.waitForTimeout(900);} }
fs.writeFileSync(`${OUT}/BEFORE-Internal-Work-Orders-Dec.json`,JSON.stringify(log,null,1)); await b.browser.close();
