import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1280,height:1250},tag:'b'}); const o=await s.tab(s.W.vu_4.id); const p=o.p; await p.waitForTimeout(4000);
await p.getByText(/^Optional parts/).first().click(); await p.mouse.move(900,20); await p.waitForTimeout(1800);
await p.evaluate(()=>{ const w=document.createTreeWalker(document.body,4); let t,sd=0; const q=(e,n)=>e.setAttribute('data-qa',n); while(t=w.nextNode()){ const x=t.textContent.trim(),e=t.parentElement; if(!e.getBoundingClientRect().width) continue; if(/^Replace the doser$/.test(x)&&!sd++) q(e,'m'); if(x==='None'&&e.getBoundingClientRect().left>430) q(e,'y'); if(/^DEF doser$/.test(x)) q(e,'o'); } });
console.log(await shotWithRects(p,'/tmp/coach/n/U1.png',Object.fromEntries(['m','y','o'].map(k=>[k,{sel:`[data-qa="${k}"]`}])),2)); process.exit(0)
