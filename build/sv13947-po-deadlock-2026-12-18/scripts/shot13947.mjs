import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [ENV,PO,WO]=process.argv.slice(2); const OUT='/home/user/Manual-test-Cases/build/sv13947-po-deadlock-2026-12-18/ev'; fs.mkdirSync(OUT,{recursive:true});
const opts={env:ENV,dir:'/tmp/qa13947'+ENV,vp:{width:1440,height:1000}};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const s=await open(opts); const p=s.page;
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})}); localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
console.log('MARKER',JSON.stringify(await s.marker()));
await s.go('/order/'+PO); await p.waitForTimeout(4000);
const txt=await p.evaluate(()=>document.body.innerText.replace(/\s+/g,' ').slice(0,1500)); console.log('PO PAGE',txt);
await p.screenshot({path:`${OUT}/${ENV}-po-page.png`,fullPage:true});
await s.go('/parts/orders'); await p.waitForTimeout(3500);
const sb=await p.evaluate(()=>{const i=[...document.querySelectorAll('input')].find(x=>/search/i.test(x.getAttribute('placeholder')||'')||/search/i.test(x.closest('[data-test-id]')?.getAttribute('data-test-id')||'')); if(!i) return null; const r=i.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,ph:i.getAttribute('placeholder')};});
console.log('search box',JSON.stringify(sb)); if(sb){ await p.mouse.click(sb.x,sb.y); await p.keyboard.type(process.argv[5]); await p.waitForTimeout(3500); }
const want=process.argv[5]; const rowInfo=await p.evaluate(w=>{const r=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(w)); if(!r) return null; r.scrollIntoView({block:'center'}); const b=r.getBoundingClientRect(); return {text:r.innerText.replace(/\s+/g,' '),y:b.y,h:b.height};},want);
await p.waitForTimeout(800); const rowInfo2=await p.evaluate(w=>{const r=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(w)); if(!r) return null; const b=r.getBoundingClientRect(); return {text:r.innerText.replace(/\s+/g,' '),x:b.x,y:b.y,w:b.width,h:b.height};},want);
console.log('ROW',JSON.stringify(rowInfo2)); fs.writeFileSync(`${OUT}/${ENV}-po-list-row.json`,JSON.stringify(rowInfo2));
const hdr=await p.evaluate(()=>[...document.querySelectorAll('th')].map(h=>h.innerText.trim()).join(' | ')); console.log('HEADERS',hdr);
await p.screenshot({path:`${OUT}/${ENV}-po-list.png`});
await s.browser.close();
