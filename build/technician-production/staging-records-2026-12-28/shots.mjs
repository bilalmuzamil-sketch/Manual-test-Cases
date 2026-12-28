// node shots.mjs before|after : pictures of the work order, the line's Edit dialog (closed with Cancel, never saved) and Settings > Staff.
import fs from 'fs'; import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const T=process.argv[2], R=JSON.parse(fs.readFileSync(process.env.REC||'RECORDS.json')), APP='https://app.staging.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-28-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1600,height:1000},deviceScaleFactor:2,ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'}); const p=await ctx.newPage(); p.setDefaultTimeout(12000);
const writes=[]; p.on('request',r=>{ if(!['GET','OPTIONS'].includes(r.method())&&/api\.staging/.test(r.url())) writes.push(r.method()+' '+r.url().split('.com')[1]); });
const txt=()=>p.evaluate(()=>(document.querySelector('.q-dialog')||document.querySelector('main')||document.body).innerText.replace(/\s+/g,' ').slice(0,900));
for(const [k,w] of Object.entries(R.wo)){
  await p.goto(`${APP}/workorders/${w.id}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
  await p.screenshot({path:`${T}-${w.number}-work-order.png`}); console.log(k,p.url(),await txt());
  if(k==='run') console.log('ids',(await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].map(e=>e.getAttribute('data-test-id')).filter(x=>/line/i.test(x)))).slice(0,50).join(' '));
}
if(process.argv[3]==='staff'){ await p.goto(`${APP}/administration/staff`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000); const s=p.locator('input[type=search], input[placeholder*="earch" i]').last(); if(await s.count()){ await s.fill("TP-S4-40"); await p.keyboard.press("Enter"); await p.waitForTimeout(5000);} await p.screenshot({path:`${T}-staff-list.png`}); console.log('staff',p.url(),await txt()); }
console.log('writes',[...new Set(writes)].join(' | ')); await b.browser.close();
