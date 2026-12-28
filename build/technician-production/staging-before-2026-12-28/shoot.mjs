// Sales by Technician: "before" pictures of the OTHER reports on staging, before this feature is deployed there (Rules 141, 149, 151). Look only.
// The sign-in is read from /tmp at run time (STAGING_SSO). Staging Heavy Duty - 9919, November 1 to 30, 2026, America/Edmonton, light mode.
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const OUT = process.env.OUT || new URL('.', import.meta.url).pathname; const A='https://app.staging.shopview.com';
const WP='b3c8c820-f815-4cf1-8938-10956c5ee71a', LOC='Staging Heavy Duty - 9919';
const ALL=[['Sales','sales','range'],['Advisor-Analysis','service-advisor-analysis','range'],['Shop-Efficiency','shop-billing-efficiency','range'],['Internal-Work-Orders','internal-work-orders','range'],['Sales-By-Tier','sales-by-tier','range'],['Sales-By-Category','sales-by-category','range'],['Sales-Tax-Collected','sales-tax/invoices','range'],['Parts-Velocity','parts-velocity','range'],['Work-In-Progress','work-in-progress','asof'],['Inventory-Value','inventory-value','asof'],['AR-Aging-Summary','ar-aging-summary','asof'],['AR-Aging-Detail','ar-aging-detail','asof'],['AR-Aging-Collection','ar-aging-collection','asof'],['AP-Aging-Summary','ap-aging-summary','asof'],['AP-Aging-Detail','ap-aging-detail','asof'],['AP-Unpaid-Invoices','ap-unpaid-invoices','asof']];
const only=(process.env.ONLY||'').split(',').filter(Boolean); const R=ALL.filter(r=>!only.length||only.includes(r[0]));
const b=await bootOrigin({app:A,apiHost:'api.staging.shopview.com',ssoFile:process.env.STAGING_SSO,route:'/reports'}); const {page}=b;
await page.setViewportSize({width:1700,height:1000}); const ver=((await (await fetch(A+'/')).text()).match(/app-version" content="([^"]+)/)||[])[1];
const setLoc=()=>page.evaluate(async w=>{ await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({workplace_id:w,workplace_timezone:'America/Edmonton'})}); localStorage.setItem('location',JSON.stringify(w)); },WP);
const chipTxt=async()=>((await page.evaluate(()=>[...document.querySelectorAll('button,[role=button],.q-chip')].map(e=>e.innerText.replace(/\s+/g,' ').trim()).find(s=>/^(calendar_today )?(Date|Date Range|As of):/.test(s))))||'').replace('calendar_today','').replace('keyboard_arrow_down','').trim();
for (const [n,slug,kind] of R){ const log={report:n,url:null,app_version:ver,when_utc:new Date().toISOString(),kind,parts:[]};
 for (let a=1;a<=4;a++){ await setLoc(); await page.goto(`${A}/reports/${slug}`,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(6000);
  try { const chip=page.locator('button,[role=button],.q-btn,.q-chip').filter({hasText:/(Date( Range)?|As of):/}).first(); await chip.click({timeout:8000}); await page.waitForTimeout(1200);
   if(kind==='range'){ await page.getByText(/^\s*Last month\s*$/i).first().click({timeout:6000}); }
   else { await page.screenshot({path:`${process.env.DBG||'/tmp/claude-0/s/009377708766/scratchpad'}/panel-${n}.png`});
     const lm=page.getByText(/^\s*(End of last month|Last month( end)?)\s*$/i).first();
     if(await lm.count()) await lm.click({timeout:4000}); else { const prev=page.locator('.q-date button').filter({hasText:'chevron_left'}).first(); await prev.click({timeout:4000}); await page.waitForTimeout(700); await page.locator('.q-date button, .q-date__calendar-item button').filter({hasText:/^30$/}).last().click({timeout:4000}); }
     await page.waitForTimeout(600); const ap=page.getByText(/^\s*Apply\s*$/).first(); if(await ap.isVisible().catch(()=>false)) await ap.click().catch(()=>{}); }
   await page.waitForTimeout(800); await page.keyboard.press('Escape'); } catch(e){ log.err=String(e).slice(0,160); await page.keyboard.press('Escape').catch(()=>{}); }
  await page.waitForTimeout(8000); const t=await page.locator('body').innerText(); log.chip=await chipTxt(); log.loc=t.includes(LOC); log.attempt=a; log.url=page.url().replace(A,'');
  if(log.loc&&(kind==='range'?/Last month/i.test(log.chip):/(11\/30\/2026|Last month)/i.test(log.chip))){ delete log.err; break; } }
 const h=await page.evaluateHandle(()=>{let best=null,bh=0;for(const el of document.querySelectorAll('*')){const c=getComputedStyle(el);if((c.overflowY==='auto'||c.overflowY==='scroll')&&el.scrollHeight>el.clientHeight+20&&el.clientHeight>200&&el.scrollHeight>bh){best=el;bh=el.scrollHeight;}}return best;});
 await page.mouse.move(850,5);
 if(await h.evaluate(e=>!!e)){ const [sh,ch]=await h.evaluate(e=>[e.scrollHeight,e.clientHeight]); log.scroll=[sh,ch]; const max=+(process.env.MAX||12); const step=Math.max(200,ch-140); let y=0,k=0; for(;k<max;k++){ await h.evaluate((e,y)=>{e.scrollTop=y},y); await page.waitForTimeout(700); const f=`BEFORE-${n}-part${String(k+1).padStart(2,'0')}.png`; await page.screenshot({path:`${OUT}/${f}`}); log.parts.push(f); if(y+ch>=sh-2) break; y+=step; if(k===max-2) y=sh; } log.complete=(sh-ch)/step+1<=max; await h.evaluate(e=>{e.scrollTop=0}); }
 else { const f=`BEFORE-${n}-part01.png`; await page.screenshot({path:`${OUT}/${f}`}); log.parts.push(f); log.complete=true; }
 log.text=(await page.locator('body').innerText()).slice(-1800); fs.writeFileSync(`${OUT}/BEFORE-${n}.json`,JSON.stringify(log,null,1)); console.log(n,log.chip,'loc',log.loc,'parts',log.parts.length,'scroll',log.scroll,'complete',log.complete,log.err||''); }
await b.browser.close();
