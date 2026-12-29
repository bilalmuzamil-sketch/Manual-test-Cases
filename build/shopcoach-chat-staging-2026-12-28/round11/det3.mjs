// one order: last message + draft with Details open; prints text and shoots with marks
import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const [,,k,out,js]=process.argv; const M=JSON.parse(js); const s=await start('st',{dpr:2,vp:{width:1280,height:1000},tag:'dt'+k}); const o=await s.tab(s.W[k].id); const p=o.p; await p.getByText('Details',{exact:true}).last().waitFor({timeout:20000}); await p.waitForTimeout(1500);
await p.getByText('Details',{exact:true}).last().click(); await p.waitForTimeout(2500); await p.getByText(/Older truck/).last().scrollIntoViewIfNeeded().catch(()=>0); await p.waitForTimeout(500); await p.mouse.move(5,5);
console.log((await o.txt()).slice(-1500));
await p.evaluate(M=>{ for(const [n,r] of Object.entries(M)){ const w=document.createTreeWalker(document.querySelector('[data-test-id="shopcoach_chat_page"]'),4); let t,c; while(t=w.nextNode()) if(new RegExp(r).test(t.textContent.trim())&&t.parentElement.getBoundingClientRect().width) c=t.parentElement; c?.setAttribute('data-qa',n);} },M);
console.log(JSON.stringify(await shotWithRects(p,'/tmp/coach/n/'+out,Object.fromEntries(Object.keys(M).map(n=>[n,{sel:`[data-qa="${n}"]`}])),2))); process.exit(0)
