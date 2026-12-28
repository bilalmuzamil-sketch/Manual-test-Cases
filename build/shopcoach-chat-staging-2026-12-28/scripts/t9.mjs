import {boot,run} from './cl.mjs'; const s=await boot(); const A=+process.argv[2]; const two=(k,a,b,c)=>async()=>{ let o; for(let z=0;z<3;z++){ o=await s.tab(k); if(await o.box().isVisible().catch(()=>false)) break; await o.p.close(); } const R=[o.w.n]; R.push('1> '+a+' '+await o.send(a)+' '+await o.idle(45000)); R.push('   '+(await o.plan()).slice(0,520)); for(const m of [b,c].filter(Boolean)){ R.push('> '+m+' '+await o.send(m)+' '+await o.idle(40000)); const t=await o.txt(); const i=t.lastIndexOf(m); R.push('   reply '+t.slice(i+m.length,i+m.length+260)); R.push('   plan '+(await o.plan()).slice(0,520)); } R.push(o.errs.join(' ; ')); await o.p.screenshot({path:`t3-${k}.png`}); return R; };
const one=(k,m)=>async()=>{ const o=await s.tab(k); const R=[o.w.n+' '+await o.send(m)+' '+await o.idle(45000)]; await o.p.getByText(/^Optional parts/).last().click().catch(()=>{}); await o.p.waitForTimeout(700); const q=await o.plan(); R.push(q.slice(q.indexOf('Draft 1'),q.indexOf('Draft 1')+520)); return R; };
await run([
 ['F1', one(133,'Oil change, 40 quarts')],
 ['F2', one(134,'Change the coolant, 12 gallons')],
 ['F3', one(135,'Rear differential fluid change, 18 quarts of 75W-90')],
 ['F4', one(136,'A/C recharge, 2.5 pounds of R134a')],
 ['add', async()=>{ const o=await s.tab(118); await o.idle(4000); const b=o.p.getByRole('button',{name:/^Add \d+ Lines?$/}).last(); const l=await b.innerText(); await b.click(); await o.p.waitForTimeout(9000); const j=JSON.stringify((await s.api('/api/work-orders/lines/'+o.w.id)).json); return [o.w.n+' '+l, [...j.matchAll(/"(line_name|description|part_description|quantity)":("[^"]{0,60}"|[\d.]+)/g)].map(m=>m[1]+'='+m[2]).join(' ').slice(0,900)]; }],
]); process.exit(0);
