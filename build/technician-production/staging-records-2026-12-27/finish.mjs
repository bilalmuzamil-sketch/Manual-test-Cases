// Completes the S4-42 and S4-43 lines on screen: Complete > tech story > Complete Line.
import fs from 'fs'; import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const F='RECORDS-S4-42-43.json',R=JSON.parse(fs.readFileSync(F)), APP='https://app.staging.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-27-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1600,height:1000},ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'});
for(const [k,w] of Object.entries(R.wo)){ if(w.completed) continue; const p=await ctx.newPage(); p.setDefaultTimeout(20000);
 p.on('response',r=>{ if(!['GET','OPTIONS'].includes(r.request().method())&&/api.staging.*(bulk-status|lines/).test(r.url())) console.log('  sent',r.url().split('.com')[1],r.status()); });
 await p.goto(`${APP}/workorders/${w.id}/lines`,{waitUntil:'domcontentloaded'}); await p.click(`[data-test-id=button_action_complete_line_${w.line_id}]`); await p.waitForTimeout(3000);
 const d=p.locator('.q-dialog').last(); await d.locator('textarea:visible, [contenteditable=true]:visible').first().fill('ZZAUTOTEST story'); await p.waitForTimeout(800);
 await d.locator('button',{hasText:'Complete Line'}).click(); await p.waitForTimeout(5000); const t=(await p.evaluate(()=>document.querySelector('main').innerText.replace(/\s+/g,' '))); const m=t.match(/Complete Closed (\w+ \d+, \d+)/); console.log(k,w.number,m?.[0]||t.slice(100,400)); if(m){ w.completed=m[1]; fs.writeFileSync(F,JSON.stringify(R,null,1)); } await p.close(); }
await b.browser.close();
