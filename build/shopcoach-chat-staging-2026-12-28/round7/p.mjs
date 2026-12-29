import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1280,height:900},tag:'b'}); const id=s.W.t9_p3.id; const o=await s.tab(id); const p=o.p; await p.waitForTimeout(1500);
console.log(await shotWithRects(p,'/tmp/coach/n/R1.png',{msg:{text:/^Replace the left mirror, our/}},2)); console.log((await o.plan()).slice(0,300)); await p.getByRole('button',{name:/^Add \d+ Line/}).last().click(); await p.waitForTimeout(8000);
const q=await s.tab(id,false); const f=q.p; await f.getByText('Finance',{exact:true}).first().click(); await f.waitForTimeout(5500); await f.mouse.move(800,700); await f.mouse.wheel(0,420); await f.waitForTimeout(1000);
console.log(await shotWithRects(f,'/tmp/coach/n/R2.png',{d:{text:/^\s*Our tech broke it\.?\s*$/},n:{text:/^\s*Replace the left mirror\s*$/}},2)); process.exit(0)
