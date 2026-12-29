import {start} from '../q/ql.mjs'; const s=await start('st',{vp:{width:1440,height:1000},tag:'b'}); const log=(...a)=>console.log(...a);
const add=p=>p.getByRole('button',{name:/^Add \d+ Lines?/}).last();
const after=async(k,o)=>{ await o.p.waitForTimeout(7000); const t=(await o.plan()); log('==',k,(t.match(/Draft \d+ .*?(Added|Not added|Estimated)/g)||[]).join(' ; ').slice(0,700),'| alerts',await o.p.locator('[role=alert]').allInnerTexts()); await o.p.screenshot({path:`fast-${k}.png`}); };
const J={
 d1:async o=>{ for(const n of [2,3,6]) await o.T(`shopcoach_plan_line_${n}_tick`).click(); log('d1 button',await add(o.p).innerText()); await add(o.p).click(); },
 k5:async o=>{ const x=o.p.locator('[data-test-id^="shopcoach_part_remove_1_"]').first(); log('k5 removes',await x.getAttribute('data-test-id')); await x.click(); await add(o.p).click(); },
 k7:async o=>{ await o.p.getByText('Approve',{exact:true}).nth(1).click(); log('k7 button',await add(o.p).innerText()); await add(o.p).click(); },
 k2:async o=>{ await o.T('shopcoach_plan_line_2_remove').click(); await add(o.p).click(); },
};
await Promise.all(Object.keys(J).map(async k=>{ const o=await s.tab(s.W[k].id); await o.p.waitForTimeout(1500); try{ await J[k](o); }catch(e){ log(k,'ERR',e.message.slice(0,220)); } await after(k,o); })); process.exit(0)
