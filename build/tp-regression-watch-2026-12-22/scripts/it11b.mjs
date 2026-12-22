import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const D=PROD?'/tmp/qa11p':'/tmp/qa11s'; fs.mkdirSync(D,{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:u,pw,vp:{width:1600,height:1000},dpr:1}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:1});
const p=s.page; const got=[];
p.on('response',async r=>{ if(/\/api\//.test(r.url())&&r.request().method()==='GET'){ try{ const t=await r.text(); if(/fePermission|fe_permission|permission/i.test(t)&&t.length>3000) got.push({u:r.url().replace(/^https:\/\/[^/]+/,''),t}); }catch(e){} } });
await p.goto(s.host.app+'/administration/roles-permissions/new',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
const sk=p.locator('.q-dialog button').filter({hasText:/skip/i}).first(); if(await sk.count()){ await sk.click(); await p.waitForTimeout(4000); }
console.log(E,'big permission responses',got.map(g=>g.u+' '+g.t.length).join(' | '));
const labels=new Set(); for(const g of got){ for(const m of g.t.matchAll(/"(?:label|name|title)":"([^"]{2,80})"/g)) labels.add(m[1]); }
const arr=[...labels].sort(); fs.writeFileSync(EV+`/${E}-item11-permission-catalogue.json`,JSON.stringify(arr,null,1)); console.log('labels',arr.length);
console.log(arr.filter(l=>/pric|tier|matri/i.test(l)).join(' | ')||'(none mention pricing/tier/matrix)');
await s.browser.close();
