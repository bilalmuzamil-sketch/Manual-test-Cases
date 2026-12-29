import {start} from '../q/ql.mjs'; const s=await start('st',{dpr:1,vp:{width:1100,height:1000},tag:'two'}); const id=s.W.hj_a.id; const a=await s.tab(id); console.log('send',await a.send('Replace the starter and the horn.'),await a.idle()); const b=await s.tab(id);
const H=o=>o.p.evaluate(()=>[1,2].map(n=>(document.querySelector(`[data-test-id="shopcoach_plan_line_${n}_hours"]`)||{textContent:'-'}).textContent.trim())); const show=async n=>console.log(n,'A',await H(a),'B',await H(b));
await show('start'); await a.edit(a.T('shopcoach_plan_line_1_hours'),'6'); await a.p.waitForTimeout(2500); await show('A set starter 6');
await b.edit(b.T('shopcoach_plan_line_2_hours'),'4'); await b.p.waitForTimeout(2500); await show('B set horn 4');
const u=b.p.getByRole('button',{name:/^Undo/}); console.log('B undo buttons',await u.count()); if(await u.count()){await u.first().click(); await b.p.waitForTimeout(3000);} await show('B undo first');
const u2=a.p.getByRole('button',{name:/^Undo/}); console.log('A undo buttons',await u2.count()); if(await u2.count()){await u2.first().click(); await a.p.waitForTimeout(3000);} await show('A undo first');
await a.p.reload(); await b.p.reload(); await a.p.waitForTimeout(5000); await b.p.waitForTimeout(3000); await show('reload'); console.log((await a.plan()).slice(0,500)); process.exit(0)
