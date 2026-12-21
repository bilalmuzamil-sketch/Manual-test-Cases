// node pinv.mjs <A|P> <invoiceNumber> <tag> : list help bubble, open invoice, try 256-char Customer PO
import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [,,tag,num,out]=process.argv; const P=tag==='P'; const host=P?'portal.shopview.com':'staging.portal.shopview.com'; const EV='/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/';
const cr=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=await open({env:P?'prod':'staging',dir:'/tmp/qabtp',...(P?{user:cr[0],pw:cr[1]}:{cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'))}),vp:{width:1440,height:1000},dpr:2}); const p=s.page;
const pj=JSON.parse(fs.readFileSync(`/tmp/orgb/portal-${tag}.json`,'utf8'));
await p.context().addCookies(pj.cookies.map(c=>{const [nv]=c.split(';'); const i=nv.indexOf('='); return {name:nv.slice(0,i),value:nv.slice(i+1),domain:host,path:'/'};}));
const net=[]; p.on('response',r=>{const m=r.request().method(); if(m!=='GET'&&r.url().includes(host)) net.push(r.status()+' '+m+' '+r.url().replace('https://'+host,'')+' '+(r.request().postData()||'').slice(0,120));});
await p.goto(`https://${host}/invoices`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(6000);
// help bubble near "Filter by Customer"
const lab=p.getByText('Filter by Customer',{exact:true}).first(); const lb=await lab.boundingBox(); console.log('filter label',JSON.stringify(lb));
const near=await p.evaluate(()=>{const l=[...document.querySelectorAll('*')].find(e=>e.childElementCount===0&&e.textContent.trim()==='Filter by Customer'); const box=l.parentElement.parentElement; return box.outerHTML.slice(0,1500);}); console.log('near',near.replace(/\s+/g,' '));
await p.screenshot({path:EV+out+'-list.png'});
await p.getByText(num,{exact:true}).first().click(); await p.waitForTimeout(6000); console.log('inv url',p.url());
console.log('inv text',(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').slice(0,1400));
const inputs=await p.$$eval('input,textarea',els=>els.filter(e=>e.offsetParent).map(e=>[e.name,e.id,e.placeholder,e.getAttribute('maxlength'),e.type].join('|'))); console.log('inputs',JSON.stringify(inputs));
await p.screenshot({path:EV+out+'-invoice.png',fullPage:true});
console.log('net',net.join('\n')); await s.close();
