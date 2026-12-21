// node pview.mjs <A|P> <path> <tag>  : open a portal page signed in, print text + links + data-test-ids
import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [,,tag,path,shot]=process.argv; const P=tag==='P'; const host=P?'portal.shopview.com':'staging.portal.shopview.com';
const s=await open({env:P?'prod':'staging',dir:'/tmp/qabtp',...(P?{user:fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n')[0],pw:fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n')[1]}:{cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'))}),vp:{width:1440,height:1000},dpr:2}).catch(e=>{console.log('open',e.message);process.exit(1)}); const p=s.page;
const pj=JSON.parse(fs.readFileSync(`/tmp/orgb/portal-${tag}.json`,'utf8'));
await p.context().addCookies(pj.cookies.map(c=>{const [nv]=c.split(';'); const i=nv.indexOf('='); return {name:nv.slice(0,i),value:nv.slice(i+1),domain:host,path:'/'};}));
await p.goto(`https://${host}${path}`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(7000);
console.log('url',p.url()); console.log('text',(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,1800));
console.log('links',JSON.stringify(await p.$$eval('a[href]',a=>[...new Set(a.map(x=>x.getAttribute('href')))].slice(0,60))));
if(shot) await p.screenshot({path:`/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/${shot}.png`,fullPage:true});
await s.close();
