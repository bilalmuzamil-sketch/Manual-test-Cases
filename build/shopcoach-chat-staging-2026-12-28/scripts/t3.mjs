import {boot,run} from './cl.mjs'; const s=await boot(); const A=+process.argv[2]; const two=(k,a,b,c)=>async()=>{ let o; for(let z=0;z<3;z++){ o=await s.tab(k); if(await o.box().isVisible().catch(()=>false)) break; await o.p.close(); } const R=[o.w.n]; R.push('1> '+a+' '+await o.send(a)+' '+await o.idle(45000)); R.push('   '+(await o.plan()).slice(0,520)); for(const m of [b,c].filter(Boolean)){ R.push('> '+m+' '+await o.send(m)+' '+await o.idle(40000)); const t=await o.txt(); const i=t.lastIndexOf(m); R.push('   reply '+t.slice(i+m.length,i+m.length+260)); R.push('   plan '+(await o.plan()).slice(0,520)); } R.push(o.errs.join(' ; ')); await o.p.screenshot({path:`t3-${k}.png`}); return R; };
await run([
 ['A', two(A,'Replace the front brake pads','Add 2 cans of brake cleaner and set tech hours to 1.5')],
 ['B', two(A+1,'Replace the alternator','Set tech hours to 1 and add a drive belt')],
 ['C', two(A+2,'Replace the water pump','Remove the gasket and set tech hours to 5')],
 ['D', two(A+3,'Replace the starter','Make the hours 3 and add 4 zip ties')],
]); process.exit(0);
