import {start} from '../q/ql.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await start('st',{dpr:2,vp:{width:1440,height:1000},tag:'b'}); const o=await s.tab(s.W.w1.id,false); await o.p.getByText('Finance',{exact:true}).first().click(); await o.p.waitForTimeout(4500); await o.p.getByText(/^\s*Water pump gasket\s*$/).last().scrollIntoViewIfNeeded(); await o.p.waitForTimeout(700);
for(const n of [0,1,2]) console.log(n, await (await import('/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs')).rects(o.p,{a:{text:/^\$787\.24$/,nth:n}},2));
await shotWithRects(o.p,'/tmp/coach/n/P2.png',{name:{text:/^Replace water pump$/},desc:{text:/no charge to the customer/i},amt:{text:/^\$787\.24$/,nth:1}},2); process.exit(0)
