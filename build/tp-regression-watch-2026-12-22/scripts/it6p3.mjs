import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c'); const p=s.page; const L=(...a)=>console.log(...a);
const net=[]; p.on('response',async r=>{ if(/\/api\//.test(r.url())&&/pric|sell|rule|make-request/i.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,250)}catch(e){} net.push(r.status()+' '+r.request().method()+' '+r.url().replace(/^https:\/\/[^/]+/,'').slice(0,110)+' '+(r.request().postData()||'').slice(0,200)+' -> '+b);} });
const before=JSON.parse(fs.readFileSync(EV+'/prod-item6-default-matrix-before.json','utf8')); const MID=before.id;
const listDef=async()=>(await s.A('GET','/api/pricing-rules/list?')).j.data.collection.find(m=>m.id===MID);
const W='d1303a47-97bd-4fd0-a5ac-33f478d0e88d';
try{
  await p.goto(BASE+'/administration/pricing',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
  await p.click(`[data-test-id="button_edit_matrix_${MID}"]`); await p.waitForTimeout(2500);
  await p.click('[data-test-id="button_delete_rule_0"]'); await p.waitForTimeout(800);
  await p.click('[data-test-id="button_save_close"]'); await p.waitForTimeout(3500);
  L('toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
  L('default now',JSON.stringify(await listDef()));
  await p.goto(BASE+'/workorders/'+W+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="button_add_part"]',{timeout:90000}); await p.waitForTimeout(2500);
  await p.locator('[data-test-id="button_add_part"]').first().click(); await p.waitForTimeout(1500);
  const sel=p.locator('[data-test-id="select_inline_part_number"]'); await sel.click(); await p.keyboard.type('ZZ6E'+String(Date.now()).slice(-5)); await p.waitForTimeout(1200); await p.keyboard.press('Enter'); await p.waitForTimeout(800);
  const fill=async(id,v)=>{ const el=p.locator(`[data-test-id="${id}"]`).first(); const inp=(await el.evaluate(e=>e.tagName))==='INPUT'?el:el.locator('input').first(); await inp.click(); await inp.fill(v); };
  await fill('input_inline_part_description','ZZAUTOTEST TP item6 empty default'); await fill('input_inline_part_quantity','1'); await fill('input_inline_part_cost','10'); await p.keyboard.press('Tab'); await p.waitForTimeout(2500);
  const sp=await p.locator('[data-test-id="input_inline_part_sell_price"]').first().evaluate(e=>(e.tagName==='INPUT'?e:e.querySelector('input')).value);
  L('sell price box after cost 10:',sp,'| toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
  await shotWithRects(p,EV+'/prod-item6-empty-default-row.png',{row:{sel:'[data-test-id="inline_part_row"]'}},2).catch(()=>{});
  await p.locator('[data-test-id="button_save_inline_part"]').click(); await p.waitForTimeout(4000);
  L('after save toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
} catch(e){ L('ERR',e.message.slice(0,200)); }
finally{
  await p.goto(BASE+'/administration/pricing',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(6000);
  await p.click(`[data-test-id="button_edit_matrix_${MID}"]`); await p.waitForTimeout(2500);
  const has=await p.locator('[data-test-id="button_delete_rule_0"]').count();
  if(!has){ const r=before.rules[0]; const f=async(id,v)=>{ const el=p.locator(`[data-test-id="${id}"]`); const inp=(await el.evaluate(e=>e.tagName))==='INPUT'?el:el.locator('input'); await inp.click(); await inp.fill(String(v)); };
    await f('input_rule_min_cost',r.min_cost); await f('input_rule_max_cost',r.max_cost); await f('input_rule_markup',Number(r.markup)); await p.keyboard.press('Tab'); await p.waitForTimeout(500);
    await p.click('[data-test-id="button_add_rule"]'); await p.waitForTimeout(800); }
  await p.click('[data-test-id="button_save_close"]'); await p.waitForTimeout(3500);
  const now=await listDef(); L('RESTORED',JSON.stringify(now)); const a=before.rules.map(x=>[x.type,x.min_cost,x.max_cost,x.markup,x.margin].join('|')).join(), b=(now.rules||[]).map(x=>[x.type,x.min_cost,x.max_cost,x.markup,x.margin].join('|')).join(); L('restore matches before (rule values):',a===b, a,'vs',b, '| categories same:',JSON.stringify(now.categories)===JSON.stringify(before.categories), '| name same:',now.name===before.name);
  L(net.join('\n')); await s.close();
}
