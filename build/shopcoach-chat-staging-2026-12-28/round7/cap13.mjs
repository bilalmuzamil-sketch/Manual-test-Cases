import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,k,out,js]=process.argv; const R=Object.entries(JSON.parse(js)).map(([a,b])=>[a,b]);
const s=await start('st',{dpr:2,vp:{width:1280,height:+(process.env.VH||1500)},tag:'b'}); const o=await s.tab(s.W[k].id); const p=o.p; await p.waitForTimeout(5000); await p.mouse.move(5,5);
await p.evaluate(R=>{ const w=document.createTreeWalker(document.body,4); let t; const seen={}; while(t=w.nextNode()){ const x=t.textContent.trim(),e=t.parentElement; const r=e.getBoundingClientRect(); if(!r.width||r.left<430) continue; for(const [a,b] of R) if(new RegExp(b).test(x)&&!seen[a]){ seen[a]=1; e.setAttribute('data-qa',a); } } },R);
console.log((await o.txt()).slice(-1100)); console.log(await shotWithRects(p,out,Object.fromEntries(R.map(([k])=>[k,{sel:`[data-qa="${k}"]`}])),2)); process.exit(0)
