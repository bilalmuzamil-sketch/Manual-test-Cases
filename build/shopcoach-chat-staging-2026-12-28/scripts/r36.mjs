import {boot,run,W,names} from './cl.mjs'; const s=await boot(); const J=k=>JSON.stringify; 
await run([
['57',async()=>{ const o=await s.tab(57); await o.idle(20000); await o.p.waitForTimeout(2500); return [(await o.txt()).slice(0,1100)]; }],
['59',async()=>{ const o=await s.tab(59); await o.idle(20000); await o.p.waitForTimeout(2500); return [(await o.txt()).slice(0,900)]; }],
['58 lower scope',async()=>{ const o=await s.tab(58); await o.p.waitForTimeout(2000); await o.send('Only the front axle of the trailer'); await o.idle(30000); return [(await o.plan()).slice(0,420)]; }],
['56 add as customer part',async()=>{ const o=await s.tab(56); await o.p.waitForTimeout(2000); await o.T('shopcoach_plan_line_1_details').click(); await o.p.waitForTimeout(1500); return [(await o.txt()).slice(0,700)]; }]]); await s.browser.close();
