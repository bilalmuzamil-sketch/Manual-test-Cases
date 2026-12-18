// seeds a WO with an authorized line + N vendor parts (one per vendor), orders them -> POs. env: staging (default) or prod
import fs from 'fs';
const ENV=process.argv[2]||'staging'; const NV=Number(process.argv[3]||1);
let api, ctx;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b); return {status:r.status,body:r.body};}; ctx={comp:'853fbeb8-967b-44c8-abb8-f7843ac06301',veh:'8ed12a63-6b2c-4689-817f-122820ee2302',wp:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',contact:'aa03f16b-83dd-449d-a7b7-6c4723aeb890'}; }
else { const m=await import('/tmp/claude-0/s/603979787929/scratchpad/prodapi.mjs'); await m.login(); api=m.api; ctx={comp:'beba5672-52ad-4f1f-b6ec-fde498ab4d52',veh:'5e70301a-5026-459f-b100-2570415d694f',wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',contact:'f8d2cf2e-bda5-47c0-87c0-f866c04564d5'}; }
const cats=(await api('GET','/api/inventory/categories')).body; const cl=(cats.data?.collection||cats.data||cats); const cat=cl.find(x=>/HD-Fasteners|Uncategorized/.test(x.label))||cl[0]; const catId=cat.value||cat.id;
const vend=(await api('GET','/api/parts-catalogue/vendors?pagination[page]=1&pagination[rowsPerPage]=20&pagination[sortBy]=&pagination[descending]=false&search=')).body.data.collection;
const vs=vend.slice(0,NV).map(v=>({id:v.id,name:v.name||v.company_name}));
const id=(await api('POST','/api/work-orders/create',{company_id:ctx.comp,vehicle_id:ctx.veh,workplace_id:ctx.wp,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true})).body.data.work_order_id;
await api('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:ctx.contact});
const lc=await api('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14000 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'});
const lineId=lc.body.data.line_id; const pos=[];
for(const [i,v] of vs.entries()){
  const mr=await api('POST','/api/work-orders/part/make-request',{line:lineId,work_order:id,description:'ZZAUTOTEST SV-14000 part '+(i+1),quantity:1,part_source_type:'vendor',part_number:'ZZ14000-'+Date.now()%100000+'-'+i,price:20,sell_price:40,cost:20,part_category_id:catId,vendor_id:v.id});
  const prId=mr.body.data?.part_request_id||mr.body.data?.id; if(!prId){console.log('make-request',mr.status,JSON.stringify(mr.body).slice(0,200)); continue;}
  const o=await api('POST','/api/work-orders/part/perform-request-status-action',{part_request_id:prId,action:'order'});
  pos.push({vendor:v.name,prId,order:o.body.data?.orderId||o.body.data?.order_id,st:o.status});
}
const w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order;
console.log('SEEDED',JSON.stringify({id,number:w.number,cat:cat.label||cat.name,pos}));
