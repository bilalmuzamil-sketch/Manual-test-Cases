// chat shot without needing a plan; marks {name: regex text (last match)}
import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,k,out,js]=process.argv; const M=JSON.parse(js); const s=await start('st',{dpr:2,vp:{width:1280,height:+(process.env.VH||900)},tag:'r54'+k}); const o=await s.tab(s.W[k].id); const p=o.p;
await p.getByText(new RegExp(Object.values(M)[0])).last().waitFor({timeout:35000}); await p.waitForTimeout(2000); await p.mouse.move(5,5);
await p.evaluate(M=>{ for(const [n,r] of Object.entries(M)){ const w=document.createTreeWalker(document.body,4); let t,c; while(t=w.nextNode()) if(new RegExp(r).test(t.textContent.trim())&&t.parentElement.getBoundingClientRect().width) c=t.parentElement; if(!c) c=[...document.querySelectorAll("input,textarea")].find(i=>new RegExp(r).test(i.value||"")&&i.getBoundingClientRect().width); c?.setAttribute("data-qa",n);} },M);
const R=await shotWithRects(p,'/tmp/coach/r54/'+out,Object.fromEntries(Object.keys(M).map(n=>[n,{sel:`[data-qa="${n}"]`}])),2); console.log(JSON.stringify(R)); process.exit(0)
