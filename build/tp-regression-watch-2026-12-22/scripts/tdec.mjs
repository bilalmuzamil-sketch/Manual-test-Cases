// ENV=prod|staging node tdec.mjs <cost>   : new WO + line, Request part with a typed cost, preview vs saved
import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const C=PROD?{wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',company:'ac451dff-502d-4852-9587-49fa0e73369e',vehicle:'00279fda-8db8-4592-9ef7-0483e2f0f945'}:{wp:'b3c8c820-f815-4cf1-8938-10956c5ee71a',company:'f24e3397-0c37-4fee-8e9f-251ee71d9114',vehicle:'caa8d7b2-9b76-496c-9ea0-db466aab8c24'};
const E=PROD?'prod':'stg'; const cost=process.argv[2]||'1.005'; const SF=EV+`/${E}-tdec.json`; const st=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(C.wp); const p=s.page; const L=(...a)=>console.log(...a);
if(!st.wo){ const r=await s.A('POST','/api/work-orders/create',{company_id:C.company,vehicle_id:C.vehicle,workplace_id:C.wp,start_date:new Date().toISOString().slice(0,19).replace('T',' '),is_vehicle_here:true}); st.wo=r.j.data.work_order_id; save(); L('wo',st.wo); }
const lines=async()=>(await s.A('GET','/api/work-orders/lines/'+st.wo)).j.data.collection;
await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000);
if(!st.line){ if(!(await p.locator('[data-test-id="select_line_canned_line"]').isVisible().catch(()=>false))){ await p.click('[data-test-id="button_new_line"]'); await p.waitForTimeout(2000); }
  const f=p.locator('[data-test-id="select_line_canned_line"]'); await f.click(); await f.type('ZZAUTOTEST TP three-decimal cost'); await p.keyboard.press('Enter'); await p.waitForTimeout(600); await p.keyboard.press('Escape');
  await p.fill('[data-test-id="input_line_description"]','ZZAUTOTEST cost check');
  await p.click('[data-test-id="select_labour_type"]'); await p.waitForTimeout(800); await p.locator('.q-menu .q-item').first().click(); await p.waitForTimeout(500);
  await p.fill('[data-test-id="input_time_estimate"]','1'); await p.fill('[data-test-id="input_tech_time"]','1');
  await p.click('[data-test-id="button_save_close"]'); await p.waitForTimeout(5000);
  st.line=(await lines())[0].line_id; save(); await s.A('POST','/api/work-orders/lines/change-status',{line_id:st.line,status:'authorized',workOrderId:st.wo});
  await p.goto(`${BASE}/workorders/${st.wo}/lines`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000); }
// line kebab -> Request part
await p.locator('[data-test-id="button_add_part"]').first().click(); await p.waitForTimeout(3000);
const pn='ZZ3D'+Date.now().toString().slice(-6); const inline=await p.locator('[data-test-id="inline_part_row"]').isVisible().catch(()=>false); L('inline',inline);
const P=inline?{d:'input_inline_part_description',q:'input_inline_part_quantity',c:'input_inline_part_cost',s:'input_inline_part_sell_price',save:'button_save_inline_part'}:{d:'input_workorder_part_description',q:'input_workorder_part_quantity',c:'input_part_cost',s:'input_workorder_part_sell_price',save:'button_workorder_part_save'};
if(inline){ const n=p.locator('[data-test-id="select_inline_part_number"]'); await n.click(); await n.type(pn); await p.waitForTimeout(1500); await p.keyboard.press('Enter'); await p.waitForTimeout(800); await p.keyboard.press('Escape'); }
else { const n=p.locator('[data-test-id="select_part"]'); await n.click(); await n.type(pn); await p.waitForTimeout(1500); await p.keyboard.press('Enter'); await p.waitForTimeout(800); await p.keyboard.press('Escape'); }
await p.fill(`[data-test-id="${P.d}"]`,'ZZAUTOTEST three-decimal cost '+cost);
await p.fill(`[data-test-id="${P.q}"]`,'1');
await p.keyboard.press("Escape"); const c=p.locator(`[data-test-id="${P.c}"]`); await c.focus(); await p.keyboard.press("Control+A"); await p.keyboard.press("Backspace"); await c.type(cost,{delay:80}); await p.waitForTimeout(3000);
const shownCost=await c.inputValue(); const sell=await p.locator(`[data-test-id="${P.s}"]`).inputValue();
L('typed cost shows',JSON.stringify(shownCost),'sell preview',sell); st.preview={cost:shownCost,sell,pn,inline}; save();
await p.screenshot({path:EV+`/${E}-tdec-01-before-save.png`});
await p.keyboard.press("Escape"); await p.locator(`[data-test-id="${P.save}"]`).dispatchEvent("click"); await p.waitForTimeout(6000);

const pr=(await lines())[0].part_requests.find(x=>x.part_number===pn)||(await lines())[0].part_requests.slice(-1)[0];
L('saved',JSON.stringify({cost:pr.cost,sell_price:pr.sell_price,margin:pr.margin,pn:pr.part_number})); st.saved={cost:pr.cost,sell:pr.sell_price,pn:pr.part_number}; save();
await p.goto(`${BASE}/workorders/${st.wo}/parts`,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(7000); await p.screenshot({path:EV+`/${E}-tdec-02-parts.png`});
L('url',p.url()); await s.close();
