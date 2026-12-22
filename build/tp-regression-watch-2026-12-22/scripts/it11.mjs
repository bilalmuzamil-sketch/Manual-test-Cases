import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev'; const D=PROD?'/tmp/qa11p':'/tmp/qa11s'; fs.mkdirSync(D,{recursive:true});
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=PROD?await open({env:'prod',dir:D,user:u,pw,vp:{width:1600,height:1000},dpr:1}):await open({env:'staging',dir:D,cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:1});
const p=s.page; const RID=PROD?'31e70dbe-8d9f-485b-9e32-457acd069743':'af8d02b5-ecd1-4205-a82f-32a4d5bb1015';
await p.goto(s.host.app+`/administration/roles-permissions/${RID}/edit`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(9000);
// expand every collapsed group
for(let i=0;i<3;i++){ await p.evaluate(()=>{document.querySelectorAll('.q-expansion-item:not(.q-expansion-item--expanded) .q-item').forEach(h=>h.click());}); await p.waitForTimeout(1200); }
const cat=[]; p.on('response',()=>{}); const txt=await p.evaluate(()=>{const h=[...document.querySelectorAll('*')].find(e=>/^\s*Permissions\s*$/.test(e.childNodes[0]?.textContent||'')&&e.children.length<3); const box=h?h.closest('section,.q-card,div.q-pa-md,div'):document.body; let el=h; for(let i=0;i<4&&el;i++) el=el.parentElement; return (el||document.body).innerText;}); const labels=txt.split('\n').map(x=>x.trim()).filter(x=>x&&x.length<80);
fs.writeFileSync(EV+`/${E}-item11-role-editor-labels.json`,JSON.stringify(labels,null,1));
console.log(E,'toggles',labels.length); console.log(labels.filter(l=>/pric|tier|matri/i.test(l)).join('\n')||'(no pricing/tier/matrix label)');
await p.screenshot({path:EV+`/${E}-item11-role-editor.png`,fullPage:true}).catch(()=>{});
await s.browser.close();
