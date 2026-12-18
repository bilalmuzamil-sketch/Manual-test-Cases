// 2x re-capture with exact DOM boxes (Rule 131). args: ENV PO_ID PO_NUMBER
import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const [ENV,PO,NUM]=process.argv.slice(2); const OUT='/home/user/Manual-test-Cases/build/sv13947-po-deadlock-2026-12-18/ev2';
const DPR=2; const opts={env:ENV,dir:'/tmp/qa13947c'+ENV,vp:{width:1440,height:900},dpr:DPR};
if(ENV==='staging') opts.cookies=JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')); else { const [u,p]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); opts.user=u; opts.pw=p; }
const s=await open(opts); const p=s.page;
if(ENV==='staging') await p.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})}); localStorage.setItem('location','41369a91-00f8-4cef-95e3-cd0fe3cdaea3');localStorage.setItem('timezone','America/Los_Angeles');localStorage.setItem('country_code','US');});
console.log('MARKER',JSON.stringify(await s.marker()), new Date().toISOString());
const R=(b)=>[b.x*DPR,b.y*DPR,(b.x+b.width)*DPR,(b.y+b.height)*DPR];
// ---- list
await s.go('/parts/orders'); await p.waitForTimeout(3500);
const sb=await p.evaluate(()=>{const i=[...document.querySelectorAll('input')].find(x=>/search/i.test(x.getAttribute('placeholder')||'')); if(!i) return null; const r=i.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2};});
if(sb){ await p.mouse.click(sb.x,sb.y); await p.keyboard.type(NUM); await p.waitForTimeout(3500); }
await p.evaluate(w=>{const r=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(w)); r&&r.scrollIntoView({block:'center'});},NUM); await p.waitForTimeout(800);
const L=await p.evaluate(w=>{const ths=[...document.querySelectorAll('th')]; const hi=ths.findIndex(h=>/total cost/i.test(h.innerText)); const r=[...document.querySelectorAll('tr')].find(t=>t.innerText.includes(w)); const tds=[...r.querySelectorAll('td')];
 const rr=x=>{const b=x.getBoundingClientRect();return {x:b.x,y:b.y,width:b.width,height:b.height};};
 // the total value: text node in the Total Cost column cell
 const cell=tds[hi]; let tv=null; const rng=document.createRange(); const tw=document.createTreeWalker(cell,NodeFilter.SHOW_TEXT); let n; while(n=tw.nextNode()){ if(/\$/.test(n.textContent)){ rng.selectNodeContents(n); tv=rng.getBoundingClientRect(); break; } }
 return {headers:ths.map(h=>h.innerText.trim()), hi, row:rr(r), cell:rr(cell), value:{x:tv.x,y:tv.y,width:tv.width,height:tv.height}, header:rr(ths[hi]), number:rr(tds[0]), text:r.innerText.replace(/\s+/g,' ')};},NUM);
console.log('LIST',JSON.stringify({headers:L.headers,text:L.text}));
await p.screenshot({path:`${OUT}/${ENV}-list.png`});
fs.writeFileSync(`${OUT}/${ENV}-list.json`,JSON.stringify({row:R(L.row),cell:R(L.cell),value:R(L.value),header:R(L.header)},null,1));
// ---- order page
await s.go('/order/'+PO); await p.waitForTimeout(4500);
const P=await p.evaluate(()=>{const rr=x=>{const b=x.getBoundingClientRect();return {x:b.x,y:b.y,width:b.width,height:b.height};};
 const tb=[...document.querySelectorAll('table')].find(t=>/total cost/i.test(t.innerText)); tb.scrollIntoView({block:'center'}); return true;});
await p.waitForTimeout(800);
const P2=await p.evaluate(()=>{const rr=x=>{const b=x.getBoundingClientRect();return {x:b.x,y:b.y,width:b.width,height:b.height};};
 const tb=[...document.querySelectorAll('table')].find(t=>/total cost/i.test(t.innerText)); const ths=[...tb.querySelectorAll('th')]; const hi=ths.findIndex(h=>/total cost/i.test(h.innerText));
 const rows=[...tb.querySelectorAll('tbody tr')].filter(r=>r.querySelectorAll('td').length>hi);
 const cells=rows.map(r=>r.querySelectorAll('td')[hi]); const vals=cells.map(c=>c.innerText.trim());
 const xs=cells.map(c=>c.getBoundingClientRect()); const col={x:Math.min(...xs.map(b=>b.x)),y:Math.min(...xs.map(b=>b.y))}; col.width=Math.max(...xs.map(b=>b.right))-col.x; col.height=Math.max(...xs.map(b=>b.bottom))-col.y;
 return {headers:ths.map(h=>h.innerText.trim()), vals, col, table:rr(tb), header:rr(ths[hi]), body:document.body.innerText.replace(/\s+/g,' ').slice(0,900)};});
console.log('PAGE',JSON.stringify({headers:P2.headers,vals:P2.vals}));
console.log('BODY',P2.body);
await p.screenshot({path:`${OUT}/${ENV}-page.png`});
fs.writeFileSync(`${OUT}/${ENV}-page.json`,JSON.stringify({col:R(P2.col),table:R(P2.table),header:R(P2.header)},null,1));
await s.browser.close();
