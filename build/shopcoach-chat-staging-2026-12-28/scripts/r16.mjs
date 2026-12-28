import {boot,run,W} from './cl.mjs'; const s=await boot(); const flat=x=>x.replace(/\s+/g,' '); const est=async(o,n)=>flat(await o.T('shopcoach_plan_line_'+n).innerText().catch(()=>'(gone)')).match(/^.{0,60}|Changed .{0,40}|Estimated.{0,45}/g).join(' ~ ');
const go=(k,a,b)=>[`${k} ${b}`,async()=>{ const o=await s.tab(k); const R=[]; await o.send(a); await o.idle(35000); R.push('A '+await est(o,1)); await o.p.screenshot({path:`r16-${k}a.png`}); await o.send(b); R.push(await o.idle(35000)); await o.p.waitForTimeout(1500); R.push('C '+await est(o,1)); R.push((await o.txt()).slice(-190)); await o.p.screenshot({path:`r16-${k}b.png`}); return R; }];
await run([ ['37 last reply',async()=>{ const o=await s.tab(37); return [(await o.txt()).slice(-420)]; }],
go(38,'Replace the water pump','Also replace the thermostat on that job'),
go(39,'Replace the radiator','Add replacing the upper and lower radiator hoses to that job'),
go(40,'Replace the alternator','It takes 1 hour longer because of rust'),
]); await s.browser.close();
