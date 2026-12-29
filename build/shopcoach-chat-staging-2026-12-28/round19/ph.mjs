import {start} from '../q/ql.mjs'; const s=await start('st',{dpr:2,vp:{width:390,height:844},tag:'ph'}); const o=await s.tab(s.W['fq_a'].id); const p=o.p; await p.waitForTimeout(9000);
console.log(p.url(), await p.evaluate(()=>({sw:document.documentElement.scrollWidth,w:innerWidth, wide:[...document.querySelectorAll('[class*=shopcoach] *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+1}).map(e=>e.className+'|'+e.textContent.slice(0,30)).slice(0,8)})));
await p.screenshot({path:'ph1.png'}); 
for(const [n,y] of [['ph2',-700],['ph3',-1400],['ph4',-2100]]){ await p.mouse.move(195,400); await p.mouse.wheel(0,y/1); await p.waitForTimeout(900); await p.screenshot({path:n+'.png'}); }
process.exit(0)
