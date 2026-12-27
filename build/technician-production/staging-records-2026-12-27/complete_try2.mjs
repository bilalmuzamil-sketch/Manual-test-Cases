// Tryout order only: finish the Complete windows (Tech stories, Missing Details with VIN/Serial #).
import fs from 'fs'; import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const w=JSON.parse(fs.readFileSync('RECORDS-S4-41.json')).wo.tryout, APP='https://app.staging.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-27-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1600,height:1000},ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'}); const p=await ctx.newPage(); p.setDefaultTimeout(8000);
p.on('response',async r=>{ if(!['GET','OPTIONS'].includes(r.request().method())&&/api\.staging/.test(r.url())&&!/touch/.test(r.url())) console.log('  sent',r.request().method(),r.url().split('.com')[1],r.status(),(r.request().postData()||'').slice(0,300)); });
await p.goto(`${APP}/workorders/${w.id}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
await p.click(`[data-test-id=button_action_complete_line_${w.line_id}]`); await p.waitForTimeout(3500);
const dlg=()=>p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,400))); const S='/tmp/claude-0/s/009377708766/scratchpad/s440/';
console.log(await dlg()); await p.screenshot({path:S+'c1.png'});
const d=p.locator('.q-dialog').last(); const nx=d.locator('button',{hasText:'Next'}); if(await nx.count()){ await nx.click(); await p.waitForTimeout(2500); }
console.log(await dlg()); const f=d.locator('input:visible').last(); await f.fill('TP-S4-41-VIN'); await p.waitForTimeout(500); await p.screenshot({path:S+'c2.png'});
await d.locator('button',{hasText:'Complete Line'}).click(); await p.waitForTimeout(5000); console.log('after',await dlg()); console.log((await p.evaluate(()=>document.querySelector('main').innerText.replace(/\s+/g,' '))).slice(120,420)); await p.screenshot({path:S+'c3.png'}); await b.browser.close();
