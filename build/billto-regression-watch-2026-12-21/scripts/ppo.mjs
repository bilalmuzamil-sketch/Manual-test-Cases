import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [,,tag,num,out]=process.argv; const P=tag==='P'; const host=P?'portal.shopview.com':'staging.portal.shopview.com'; const EV='/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/';
const cr=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const s=await open({env:P?'prod':'staging',dir:'/tmp/qabtp',...(P?{user:cr[0],pw:cr[1]}:{cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8'))}),vp:{width:1440,height:1000},dpr:2}); const p=s.page;
const pj=JSON.parse(fs.readFileSync(`/tmp/orgb/portal-${tag}.json`,'utf8'));
await p.context().addCookies(pj.cookies.map(c=>{const [nv]=c.split(';'); const i=nv.indexOf('='); return {name:nv.slice(0,i),value:nv.slice(i+1),domain:host,path:'/'};}));
const net=[]; p.on('response',async r=>{const m=r.request().method(); if(m!=='GET'&&r.url().includes(host)&&!/cdn-cgi/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,300)}catch(e){} net.push(r.status()+' '+m+' '+r.url().replace('https://'+host,'')+' -> '+b.replace(/\s+/g,' '));}});
await p.goto(`https://${host}/invoices`,{waitUntil:'domcontentloaded',timeout:60000}); await p.waitForTimeout(5000);
if(!P){ await p.hover('[aria-label="Batch payment information"]'); await p.waitForTimeout(1500); console.log('tip',(await p.evaluate(()=>[...document.querySelectorAll('[role="tooltip"],[data-state="delayed-open"],[data-state="instant-open"]')].map(e=>e.innerText).join(' || ')))); await p.screenshot({path:EV+out+'-helptip.png'}); }
await p.getByText(num,{exact:true}).first().click(); await p.waitForTimeout(5000);
const po='ZZPO'+'1234567890'.repeat(26).slice(0,252); console.log('len',po.length+0);
const inp=p.locator('input[placeholder="e.g. PO-12345"]'); await inp.fill(po+'XX'); console.log('typed len',(await inp.inputValue()).length);
await p.getByRole('button',{name:'Save'}).first().click(); await p.waitForTimeout(4000);
console.log('after text',(await p.evaluate(()=>document.body.innerText)).replace(/\s+/g,' ').match(/Purchase Order Reference.{0,300}/)?.[0]);
console.log('toasts',(await p.evaluate(()=>[...document.querySelectorAll('[role="status"],[data-sonner-toast],li[role],.text-red-500,.text-destructive,[role="alert"]')].map(e=>e.innerText).filter(Boolean).join(' || '))));
await p.screenshot({path:EV+out+'-po256.png'});
await p.reload({waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000); console.log('after reload len',(await inp.inputValue()).length);
console.log('net',net.join('\n')); await s.close();
