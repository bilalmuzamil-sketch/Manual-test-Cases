import {start} from '../q/ql.mjs'; import fs from 'fs';
const s=await start('st',{dpr:2,vp:{width:1280,height:1150},tag:'e'}); const o=await s.tab(s.W.e13s1.id); const p=o.p; const T0=Date.now(); const lg=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(0)+'s',...a);
lg(await o.send('Both front headlights are dim, diagnose them. Also replace the rear U-joint.')); lg(await o.idle(150000)); lg(await o.plan()); await p.screenshot({path:'pic/s1-before.png'});
lg(await o.send('Make the headlight diagnosis 1 hour, and add a grease fitting to the U-joint line.')); lg(await o.idle(100000)); await p.waitForTimeout(1500); lg(await o.plan()); await p.screenshot({path:'pic/s1-after.png'}); process.exit(0)
