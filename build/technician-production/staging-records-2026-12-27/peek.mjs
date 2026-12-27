// Opens Complete on each work order, reads the window, clicks Cancel. Changes nothing.
import fs from 'fs'; import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
const W=['RECORDS.json','RECORDS-S4-41.json'].flatMap(f=>Object.entries(JSON.parse(fs.readFileSync(f)).wo).filter(([k])=>k!=='tryout').map(([,w])=>w)), APP='https://app.staging.shopview.com';
const b=await bootOrigin({app:APP,apiHost:'api.staging.shopview.com',ssoFile:'/tmp/qa-cookies/staging-2026-12-27-sso.txt',label:'staging',route:'/dashboard',key:'admin'});
const ctx=await b.browser.newContext({viewport:{width:1600,height:1000},ignoreHTTPSErrors:true,storageState:await b.ctx.storageState(),timezoneId:'America/Edmonton'});
await Promise.all(W.map(async w=>{ const p=await ctx.newPage(); p.setDefaultTimeout(20000); const s=[]; p.on('request',r=>{ if(!['GET','OPTIONS'].includes(r.method())&&/api\.staging/.test(r.url())&&!/touch/.test(r.url())) s.push(r.url().split('.com')[1]); });
 await p.goto(`${APP}/workorders/${w.id}/lines`,{waitUntil:'domcontentloaded'}); await p.click(`[data-test-id=button_action_complete_line_${w.line_id||''}]`); await p.waitForTimeout(3500);
 const d=p.locator('.q-dialog').last(); const t=(await d.innerText()).replace(/\s+/g,' '); await p.screenshot({path:`/tmp/claude-0/s/009377708766/scratchpad/s440/peek-${w.number}.png`}); await d.locator('button',{hasText:'Cancel'}).click(); await p.waitForTimeout(1200); console.log(w.number,'|',t,'| sent',s.join()||'nothing'); }));
await b.browser.close();
