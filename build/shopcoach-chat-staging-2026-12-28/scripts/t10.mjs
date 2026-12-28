import {boot,run} from './cl.mjs'; const s=await boot({dpr:2}); const A=+process.argv[2]; const two=(k,a,b,c)=>async()=>{ let o; for(let z=0;z<3;z++){ o=await s.tab(k); if(await o.box().isVisible().catch(()=>false)) break; await o.p.close(); } const R=[o.w.n]; R.push('1> '+a+' '+await o.send(a)+' '+await o.idle(45000)); R.push('   '+(await o.plan()).slice(0,520)); for(const m of [b,c].filter(Boolean)){ R.push('> '+m+' '+await o.send(m)+' '+await o.idle(40000)); const t=await o.txt(); const i=t.lastIndexOf(m); R.push('   reply '+t.slice(i+m.length,i+m.length+260)); R.push('   plan '+(await o.plan()).slice(0,520)); } R.push(o.errs.join(' ; ')); await o.p.screenshot({path:`t3-${k}.png`}); return R; };
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
await run([
 ['splitshot', async()=>{ const o=await s.tab(132); await o.idle(4000); const p=o.p; await p.evaluate(()=>{ const c=[...document.querySelectorAll('[data-test-id="shopcoach_message_coach"]')].at(-1); c.id='zC'; c.scrollIntoView({block:'center'}); }); await p.waitForTimeout(700); await shotWithRects(p,'split.png',{c:{sel:'#zC'},li:{sel:'#zC li'},chg:{sel:'[data-test-id="shopcoach_inline_change"]'}},2); return [await p.locator('#zC').innerText()]; }],
 ['split3', two(137,'Replace the rear shocks. Replace the rear air springs.','Combine them into one line','Split them into two lines')],
 ['split one', two(138,'Replace the starter and clean the battery terminals','Split the battery terminal work into its own line','Rename the starter draft to Starter job')],
 ['stale', two(139,'Rear differential fluid change, 18 quarts of 75W-90','Make it 14 quarts')],
 ['stale2', two(140,'Change the engine oil with 44 quarts of 15W-40','Make it 40 quarts')],
]); process.exit(0);
