// Which screens "Complete" opens on a line whose only technician was deleted. Uses the tryout work order only.
import fs from 'fs'; import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const w=JSON.parse(fs.readFileSync('RECORDS-S4-41.json')).wo.tryout, APP='https://app.staging.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-27-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1600,height:1000},ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'}); const p=await ctx.newPage(); p.setDefaultTimeout(8000);
p.on('response',async r=>{ if(!['GET','OPTIONS'].includes(r.request().method())&&/api\.staging/.test(r.url())&&!/touch/.test(r.url())) console.log('  sent',r.request().method(),r.url().split('.com')[1],r.status(),(r.request().postData()||'').slice(0,250)); });
await p.goto(`${APP}/workorders/${w.id}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(8000);
await p.click(`[data-test-id=button_action_complete_line_${w.line_id}]`); await p.waitForTimeout(4000);
const dlg=()=>p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ').slice(0,700)));
console.log(w.number,'dialogs',await dlg()); for(let i=0;i<5;i++){ const d=p.locator('.q-dialog').last(); if(!await d.count()) break;
 const ed=d.locator('textarea, [contenteditable=true]').first(); if(await ed.count()&&await ed.isVisible()){ await ed.click(); await ed.pressSequentially('ZZAUTOTEST story'); await p.waitForTimeout(600); }
 const bt=d.locator('button').filter({hasText:/^\s*(Next|Complete|Save|Finish|Confirm|Submit|Mark Complete|Done|Yes)/}); const n=await bt.count(); if(!n) break; const x=bt.last(); console.log(i,'button',(await x.innerText()).trim(),'disabled',await x.isDisabled()); if(await x.isDisabled()) break; await x.click(); await p.waitForTimeout(3500); console.log(' then',await dlg()); }
console.log('page',await p.evaluate(()=>document.querySelector('main').innerText.replace(/\s+/g,' ').slice(0,350)));
await p.screenshot({path:'/tmp/claude-0/s/009377708766/scratchpad/s440/complete.png'}); await b.browser.close();
