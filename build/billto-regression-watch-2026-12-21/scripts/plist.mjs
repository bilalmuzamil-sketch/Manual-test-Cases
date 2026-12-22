import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [,,tag]=process.argv; const P=tag==='P'; const host=P?'portal.shopview.com':'staging.portal.shopview.com';
const cr=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=await open({env:P?'prod':'staging',dir:'/tmp/qabtp'+tag,...(P?{user:cr[0],pw:cr[1]}:{cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'))}),vp:{width:1440,height:1000},dpr:1}); const p=s.page;
const pj=JSON.parse(fs.readFileSync(`/tmp/orgb/portal-${tag}.json`,'utf8'));
await p.context().addCookies(pj.cookies.map(c=>{const [nv]=c.split(';'); const i=nv.indexOf('='); return {name:nv.slice(0,i),value:nv.slice(i+1),domain:host,path:'/'};}));
await p.goto(`https://${host}/invoices`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(6000);
console.log(tag,p.url(),(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,700));
await s.close();
