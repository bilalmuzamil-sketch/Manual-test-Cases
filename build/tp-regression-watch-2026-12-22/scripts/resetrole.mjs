import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const RID=process.argv[2]; const EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev';
const PROD=process.env.ENV==='prod'; fs.mkdirSync('/tmp/qa4s',{recursive:true}); fs.mkdirSync('/tmp/qa4p',{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD? await open({env:'prod',dir:'/tmp/qa4p',user:u,pw,vp:{width:1600,height:1000},dpr:1}) : await open({env:'staging',dir:'/tmp/qa4s',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:1}); const p=s.page;
const perms=async()=>{const r=await s.api('/api/roles/'+RID); const d=r.json.data||r.json; return {name:d.name,codes:(d.fe_permissions||[]).map(x=>x.code||x.name).sort()};};
const before=await perms(); console.log('before',before.name,before.codes.join(','));
await p.goto(s.host.app+'/administration/roles-permissions',{waitUntil:'domcontentloaded'}); await p.waitForSelector(`[data-test-id="action_edit_${RID}"]`,{timeout:90000}); await p.click(`[data-test-id="action_edit_${RID}"]`); await p.waitForTimeout(3000);
await p.click('[data-test-id="reset_template_edit"]'); await p.waitForTimeout(1500);
await p.locator('.q-dialog button').filter({hasText:/^\s*Reset\s*$/}).last().click(); await p.waitForTimeout(1500);
const sv=p.locator('[data-test-id="submit_edit_role"]'); console.log('save disabled?',await sv.isDisabled());
if(!(await sv.isDisabled())){ await sv.click(); await p.waitForTimeout(2000); const c=p.locator('.q-dialog button').filter({hasText:/Confirm/}).last(); if(await c.count()){ await c.click(); await p.waitForTimeout(3000);} }
const after=await perms(); console.log('after',after.codes.join(','));
console.log('removed',before.codes.filter(x=>!after.codes.includes(x)).join(','),'added',after.codes.filter(x=>!before.codes.includes(x)).join(','));
await s.browser.close();
