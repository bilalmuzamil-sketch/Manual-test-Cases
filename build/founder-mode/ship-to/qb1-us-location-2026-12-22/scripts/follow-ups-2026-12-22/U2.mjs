// env: KEY, CNAME, OWN (a1|city|state|zip), SHIP (name|a1|a2|city|state|zip), TAX (ShopView tax name), CREDIT=1
import {boot,obs,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const o=obs(); const US='fa9c21cd-8dcb-433f-9823-0644aae803ea'; const K=process.env.KEY; const SF=X+`/${K}-state.json`;
const S=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(S,null,1));
const C=async(m,path,body)=>{ const r=await H.call(m,path,body,US); if(r.status>=300) throw new Error(path+' '+r.status+' '+JSON.stringify(r.body).slice(0,300)); return r.body; };
const dlg=async()=>(await p.evaluate(()=>[...document.querySelectorAll('.q-dialog')].map(d=>d.innerText.replace(/\s+/g,' ')).join(' || '))).slice(0,1500);
const [oa1,ocity,ost,ozip]=process.env.OWN.split('|'); const [sn,sa1,sa2,scity,sst,szip]=process.env.SHIP.split('|');
try{
  for(let t=0;t<2;t++){ await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(5000); await p.locator('[data-test-id=profile_menu_button]').click(); await p.waitForTimeout(1200); const it=p.locator('.q-menu .q-item',{hasText:'Change Location'}).first(); const ml=(await it.innerText()).replace(/\s+/g,' '); if(/ZZAUTOTEST Ship To US/.test(ml)){ await p.keyboard.press('Escape'); break; } await it.click(); await p.waitForTimeout(2000); await p.getByText('ZZAUTOTEST Ship To US',{exact:true}).locator('visible=true').first().click(); await p.waitForTimeout(7000); }
  if(!S.tax){ const t=await C('GET','/taxes?pagination[rowsPerPage]=100'); S.tax=(t.data.collection.find(x=>x.name===process.env.TAX)||{}).id; if(!S.tax) throw new Error('no tax '+process.env.TAX); save(); }
  if(!S.company){ const b=await C('POST','/customers/create',{name:process.env.CNAME,notes:'ZZAUTOTEST Ship To QuickBooks US check 22 Dec 2026',credit_term:'Net 30',country_code:'US',address_1:oa1,city:ocity,state_or_province:ost,postal_code:ozip}); S.company=b.data.id||b.data.company_id; save(); }
  if(!S.contact){ const b=await C('POST','/contacts/create',{company_id:S.company,first_name:'ZZAUTOTEST',last_name:K}); S.contact=b.data.contact_id||b.data.id; save(); }
  if(!S.vehicle){ const b=await C('POST','/vehicles/create',{company_id:S.company,customer_id:S.contact,unit:'ZZAUTOTEST '+K,vin:'1FTBR3U84RKA'+String(Date.now()).slice(-5)}); S.vehicle=b.data.id; save(); }
  if(!S.wo){ const b=await C('POST','/work-orders/create',{company_id:S.company,vehicle_id:S.vehicle,workplace_id:US,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true,type:'service',mileage:1000}); S.wo=b.data.work_order_id||b.data.id; save(); await C('POST','/work-orders/change-contact',{work_order_id:S.wo,contact_id:S.contact}); }
  if(!S.ship){ const b=await C('POST',`/work-orders/${S.wo}/ship-to`,{mode:'one_off',name:sn,address_1:sa1,address_2:sa2||'',city:scity,state_or_province:sst,postal_code:szip,country_code:'US',phone:'',tax_id:S.tax,save_to_customer:false}); S.ship=1; save(); }
  if(!S.line){ const l=await C('POST','/work-orders/lines/create',{work_order_id:S.wo,line_name:'ZZAUTOTEST '+K+' Labor',description:'ZZAUTOTEST labor for the Ship To QuickBooks check',status:'authorized',is_authorized_to_repair:true,is_diagnosis:false,is_parts_required_are_authorized:true,is_warranty:false,time_estimate:1,fixed_price:1,fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0}); S.line=l.data.line_id; save();
    await C('POST','/work-orders/lines/change-story',{line_id:S.line,tech_story:'ZZAUTOTEST labor',work_order_id:S.wo}); await C('POST','/work-orders/lines/change-status',{line_id:S.line,work_order_id:S.wo,status:'complete'}); }
  const v0=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.woNumber=v0.display_number; S.shipTo=v0.ship_to; S.pre={total:v0.total_cost,tax:v0.total_tax_cost}; save();
  if(!S.invoiced){ await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/lines`); await p.waitForTimeout(9000);
    if(await p.locator('[data-test-id=button_mark_reviewed]:visible').count()){ await p.locator('[data-test-id=button_mark_reviewed]').click(); await p.waitForTimeout(5000); }
    await p.locator('[data-test-id=button_create_invoice_header]').click(); await p.waitForTimeout(9000); S.afterCreate=await dlg(); S.invoiced=1; save(); }
  const v1=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.inv={status:v1.status,total:v1.total_cost,tax:v1.total_tax_cost,balance:v1.invoice_balance}; save();
  if(process.env.CREDIT==='1' && !S.credited){ await p.goto(`https://qb1.qa.shopview.com/workorders/${S.wo}/finance`); await p.waitForTimeout(9000);
    await p.locator('[data-test-id=button_wo_invoice_menu]').click(); await p.waitForTimeout(1500); await p.locator('.q-menu .q-item').filter({hasText:/^\s*Issue Credit\s*$/}).first().click(); await p.waitForTimeout(4000);
    const parts=p.locator('[data-test-id=checkbox_credit_memo_type_parts]'); if(await parts.count() && (await parts.getAttribute('aria-checked'))==='true'){ await parts.click(); await p.waitForTimeout(1000); }
    const amt=p.locator('.q-dialog input[aria-label="Amount"]').first(); if(await amt.count()) await amt.fill('100');
    await p.locator('[data-test-id=radio_credit_memo_outcome_hold]').click(); await p.waitForTimeout(1000);
    const rs=p.locator('[data-test-id=input_credit_memo_reason]').first(); const ri=(await rs.locator('input,textarea').count())?rs.locator('input,textarea').first():rs; await ri.fill('ZZAUTOTEST store credit, Ship To QuickBooks check');
    await p.waitForTimeout(1500); S.cr=await dlg(); await p.locator('[data-test-id=button_confirm_dialog]').click(); await p.waitForTimeout(9000); S.credited=1; save(); }
  const v2=(await C('GET','/work-orders/view/'+S.wo)).data.work_order; S.credits=v2.invoiceCredits; save();
  await p.waitForTimeout(20000); S.unexported=((await H.call('GET','/bookkeeping/unexported-items?limit=50',undefined,US)).body?.data?.collection||[]).map(i=>[i.number,i.typeLabel,i.customer,(i.errorMessage||'').slice(0,200)]); save();
}catch(e){ S.err=String(e).slice(0,400); save(); }
console.log(JSON.stringify(S,null,1).slice(0,3000)); await H.b.browser.close();
