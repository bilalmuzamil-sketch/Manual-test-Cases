import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const D=PROD?'/tmp/qa11p':'/tmp/qa11s'; fs.mkdirSync(D,{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:u,pw,vp:{width:1600,height:1000},dpr:2}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:2});
const p=s.page; const RID=PROD?'31e70dbe-8d9f-485b-9e32-457acd069743':'af8d02b5-ecd1-4205-a82f-32a4d5bb1015';
await p.goto(s.host.app+`/administration/roles-permissions/${RID}/edit`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
const box=p.locator('input[placeholder*="earch permission"]').first(); console.log('search box',await box.count());
const res={};
for(const term of ['pric','tier','matri','parts']){ await box.fill(''); await box.type(term); await p.waitForTimeout(2000);
  const t=await p.evaluate(()=>{const h=[...document.querySelectorAll('*')].find(e=>/^\s*Permissions\s*$/.test(e.childNodes[0]?.textContent||'')&&e.children.length<3); let el=h; for(let i=0;i<4&&el;i++) el=el.parentElement; return (el||document.body).innerText;});
  res[term]=t.split('\n').map(x=>x.trim()).filter(x=>x&&x.length<90&&!/^(search|Permissions|Set permissions that determine)/.test(x)); console.log(`"${term}":`,JSON.stringify(res[term]).slice(0,700));
  await p.screenshot({path:EV+`/${E}-item11-search-${term}.png`}); }
fs.writeFileSync(EV+`/${E}-item11-search.json`,JSON.stringify(res,null,1)); await s.browser.close();
