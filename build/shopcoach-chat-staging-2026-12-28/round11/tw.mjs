// two people: advisor sends, Tech (old screen) sends / edits while it builds
import {start} from '../q/ql.mjs'; import fs from 'fs'; const K=process.argv[2];
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs'; import {execSync} from 'child_process';
const L=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(0)+'s',...a), T0=Date.now(); const ck={sv_sso_session:JSON.parse(fs.readFileSync('/tmp/cln/cookies-2026-12-29.json')).sv_sso_session};
fs.mkdirSync('/tmp/qaTW',{recursive:true}); execSync('bash /home/user/Manual-test-Cases/build/testing-tools/ensure_bridge.sh /tmp/qaTW');
const [s,t]=await Promise.all([start('st',{tag:'tw'}),open({env:'staging',dir:'/tmp/qaTW',quick:'tech',cookies:ck,vp:{width:1440,height:950}})]);
const id=s.W[K].id; const o=await s.tab(id); const q=t.page; q.setDefaultTimeout(9000);
await t.api('/api/iam/change-location',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:s.S.w,workplace_timezone:s.S.tz})}); await q.evaluate(([w,z])=>{localStorage.setItem('location',w);localStorage.setItem('timezone',z);},[s.S.w,s.S.tz]);
await q.goto(`https://app.staging.shopview.com/workorders/${id}/lines?chat=${id}`,{waitUntil:'domcontentloaded'}); await q.waitForTimeout(5000);
q.on('response',r=>{ if(/api\/shopcoach\/(plans|threads)/.test(r.url())&&r.request().method()!=='GET') L('   tech',r.request().method(),r.url().split('shopcoach')[1].slice(0,70),r.status()); });
const box=()=>q.locator('[data-test-id="shopcoach_chat_page"] textarea').filter({visible:true}).last(); const txt=async p=>(await p.locator('[data-test-id="shopcoach_chat_page"]').innerText()).replace(/\s+/g,' ');
L('tech screen',(await txt(q)).slice(0,160));
await box().click(); await box().fill('Also replace the cabin air filter, the driver says it smells.');
L('advisor send',await o.send('Replace the front brake chambers.')); await q.keyboard.press('Enter'); await q.waitForTimeout(2500);
L('tech after send: box="'+await box().inputValue().catch(()=>'?')+'"',(await txt(q)).slice(-420)); await q.screenshot({path:`tw-${K}-1.png`});
await q.waitForTimeout(9000); L('tech 11 s later: box="'+await box().inputValue().catch(()=>'?')+'"',(await txt(q)).slice(-350)); await q.screenshot({path:`tw-${K}-2.png`});
L('advisor idle',await o.idle(110000)); await q.waitForTimeout(3000); L('tech at the end: box="'+await box().inputValue().catch(()=>'?')+'"',(await txt(q)).slice(-420)); await q.screenshot({path:`tw-${K}-3.png`});
L('advisor sees',(await txt(o.p)).slice(-300)); process.exit(0);
