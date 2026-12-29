import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const J=JSON.parse(process.argv[2]); const s=await start('st',{dpr:2,vp:{width:1280,height:900},tag:'b'});
for(const [k,out,js] of J){ const R=Object.entries(js); const o=await s.tab(s.W[k].id); const p=o.p; await p.waitForTimeout(4500); await p.mouse.move(5,5);
await p.evaluate(R=>{ const w=document.createTreeWalker(document.body,4); let t; const seen={}; while(t=w.nextNode()){ const x=t.textContent.trim(),e=t.parentElement; const r=e.getBoundingClientRect(); if(!r.width||r.left<430) continue; for(const [a,b] of R) if(new RegExp(b).test(x)&&!seen[a]){ seen[a]=1; e.setAttribute('data-qa',a); } } },R);
console.log(await shotWithRects(p,out,Object.fromEntries(R.map(([k])=>[k,{sel:`[data-qa="${k}"]`}])),2)); } process.exit(0)
