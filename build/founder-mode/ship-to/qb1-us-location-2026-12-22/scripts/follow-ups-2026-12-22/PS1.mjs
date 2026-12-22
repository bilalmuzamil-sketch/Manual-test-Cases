import {boot,X} from './U.mjs'; import fs from 'fs';
const H=await boot(); const p=H.p; const SD='b3c8c820-f815-4cf1-8938-10956c5ee71a'; const SF=X+'/ps-state.json';
const S=fs.existsSync(SF)?JSON.parse(fs.readFileSync(SF)):{}; const save=()=>fs.writeFileSync(SF,JSON.stringify(S,null,1));
const C=async(m,path,body)=>{ const r=await H.call(m,path,body,SD); if(r.status>=300) throw new Error(path+' '+r.status+' '+JSON.stringify(r.body).slice(0,400)); return r.body; };
try{
 if(!S.company){ const b=await C('POST','/customers/create',{name:'ZZAUTOTEST ST-QBCA PartSale',notes:'ZZAUTOTEST Ship To part sale QuickBooks check 22 Dec 2026',credit_term:'Net 30',country_code:'CA',address_1:'275 Rue Notre-Dame Est',city:'Montréal',state_or_province:'Quebec',postal_code:'H2Y 1C6'}); S.company=b.data.id||b.data.company_id; save(); }
 if(!S.contact){ const b=await C('POST','/contacts/create',{company_id:S.company,first_name:'ZZAUTOTEST',last_name:'QBCA PartSale'}); S.contact=b.data.id||b.data.contact_id; save(); }
 if(!S.ps){ const b=await C('POST','/part-sales',{customer_id:S.contact,company_id:S.company,contact_id:null,vehicle_id:null,mileage:null,engine_hours:null,licence_plate:null,vin:null}); S.psRaw=JSON.stringify(b).slice(0,300); S.ps=(b.data||[])[0]?.id||b.data?.id||b.data?.work_order_id; save(); }
 const v=(await C('GET','/work-orders/view/'+S.ps)).data.work_order; S.number=v.display_number; S.status=v.status; S.wp=v.workplace_id||v.work_place_id; save();
 if(!S.ship){ const b=await C('POST',`/work-orders/${S.ps}/ship-to`,{mode:'one_off',name:'ZZAUTOTEST QBCA PS Yard',address_1:'1435 Ellis Street',address_2:'Unit 5',city:'Kelowna',state_or_province:'British Columbia',postal_code:'V1Y 2A3',country_code:'CA',save_to_customer:false}); S.ship=JSON.stringify(b.data?.ship_to||b.data).slice(0,300); save(); }
 if(!S.line){ const l=await C('GET','/work-orders/lines/'+S.ps); S.line=(l.data?.collection||[])[0]?.line_id; save(); }
 if(!S.pr){ const cat=(await C('GET','/inventory/parts?search=4--N66-HYD003&limit=5')).data.collection.find(x=>x.part_number==='4--N66-HYD003'); S.part={id:cat.id,cat:cat.category,cost:cat.purchase_price,name:cat.name}; const r=await C('POST','/work-orders/part/make-request',{line:S.line,work_order:S.ps,description:cat.name.trim(),part_number:'4--N66-HYD003',quantity:1,part_source_type:'inventory',part_category_id:cat.category,inventory_part_id:cat.id,inventory_part:cat.id,cost:cat.purchase_price,sell_price:100}); S.pr=r.data?.id; save(); }
 const v2=(await C('GET','/work-orders/view/'+S.ps)).data.work_order; S.after={status:v2.status,sub:v2.sub_total,tax:v2.total_tax_cost,total:v2.total_cost,ship:v2.ship_to?.name,ss:v2.shop_supplies_cost}; save();
 await p.goto('https://qb1.qa.shopview.com/dashboard'); await p.waitForTimeout(3000);
 for(const r of ['/part-sales/'+S.ps,'/partsales/'+S.ps,'/parts/part-sales/'+S.ps]){ await p.goto('https://qb1.qa.shopview.com'+r); await p.waitForTimeout(7000); if(!/404|not found/i.test(await p.evaluate(()=>document.body.innerText.slice(0,500)))){ S.route=p.url(); break; } }
 S.btns=await p.evaluate(()=>[...document.querySelectorAll('[data-test-id]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-test-id')+':'+(e.innerText||'').replace(/\s+/g,' ').slice(0,30)).filter(x=>/button|link|tab/.test(x)).slice(0,80)); save();
}catch(e){ S.err=String(e).slice(0,500); save(); }
console.log(JSON.stringify(S,null,1).slice(0,4000)); await H.b.browser.close();
