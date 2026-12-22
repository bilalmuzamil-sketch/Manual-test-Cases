import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const D=PROD?'/tmp/qa11p':'/tmp/qa11s'; fs.mkdirSync(D,{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:u,pw,vp:{width:1600,height:1000},dpr:2}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:2});
const p=s.page; const ORG=PROD?'72b2cc90-6964-4429-a207-76e55f946936':'d55bc308-e61a-438d-b5f1-c7a73c89d49f'; const rl=(await s.api(`/api/organizations/${ORG}/roles`)).json; const RID=(rl.data?.collection||rl.data||rl).find(r=>r.name==='Admin').id; console.log('admin role',RID);
await p.goto(s.host.app+`/administration/roles-permissions/${RID}/edit`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
const box=p.locator('input[placeholder*="earch permission"]').first(); console.log('search box',await box.count());
const res={};
for(const term of ['ALL']){ await p.waitForTimeout(1000);
  const t=await p.evaluate(()=>{const h=[...document.querySelectorAll('*')].find(e=>/^\s*Permissions\s*$/.test(e.childNodes[0]?.textContent||'')&&e.children.length<3); let el=h; for(let i=0;i<4&&el;i++) el=el.parentElement; return (el||document.body).innerText;});
  res[term]=t.split('\n').map(x=>x.trim()).filter(x=>x&&x.length<90&&!/^(search|Permissions|Set permissions that determine)/.test(x)); console.log(`"${term}":`,res[term].length);
  await p.screenshot({path:EV+`/${E}-item11-admin-${term}.png`,fullPage:true}); }
fs.writeFileSync(EV+`/${E}-item11-admin-permissions.json`,JSON.stringify(res,null,1)); await s.browser.close();
