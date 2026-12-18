import fs from 'fs';
const [ENV,ROUNDS]=process.argv.slice(2); const R=Number(ROUNDS||3);
let api, ctx, mkApi;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b); return {status:r.status,body:r.body};}; ctx={comp:'853fbeb8-967b-44c8-abb8-f7843ac06301',veh:'8ed12a63-6b2c-4689-817f-122820ee2302',wp:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',contact:'aa03f16b-83dd-449d-a7b7-6c4723aeb890'}; }
else { const m=await import('/tmp/claude-0/s/603979787929/scratchpad/prodapi.mjs'); await m.login(); api=m.api; ctx={comp:'beba5672-52ad-4f1f-b6ec-fde498ab4d52',veh:'5e70301a-5026-459f-b100-2570415d694f',wp:'555206ea-2a33-4ca1-a29a-5431b0f7648c',contact:'f8d2cf2e-bda5-47c0-87c0-f866c04564d5'}; }
const cats=(await api('GET','/api/inventory/categories')).body; const cl=cats.data?.collection||cats.data; const cat=(cl.find(x=>/HD-Fasteners|Uncategorized/.test(x.label))||cl[0]).value;
const vend=(await api('GET','/api/parts-catalogue/vendors?pagination[page]=1&pagination[rowsPerPage]=5&pagination[sortBy]=&pagination[descending]=false&search=')).body.data.collection[0];
const newWO=async(tag)=>{ const id=(await api('POST','/api/work-orders/create',{company_id:ctx.comp,vehicle_id:ctx.veh,workplace_id:ctx.wp,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true})).body.data.work_order_id; await api('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:ctx.contact});
  const line=(await api('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-13947 '+tag,is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0,description:'ZZAUTOTEST'})).body.data.line_id; return {id,line}; };
let seq=0; const part=(w,cost)=>api('POST','/api/work-orders/part/make-request',{line:w.line,work_order:w.id,description:'ZZAUTOTEST SV-13947 part '+(++seq),quantity:1,part_source_type:'vendor',part_number:'ZZ13947-'+Date.now()%100000+'-'+seq,price:cost,sell_price:cost*2,cost,part_category_id:cat,vendor_id:vend.id});
const state=async(w)=>{ const r=(await api('POST','/api/inventory/orders/receive-view',{workOrderId:w.id})).body; const s=JSON.stringify(r); const pos=new Set(); const items=[]; 
  const walk=o=>{ if(Array.isArray(o)) o.forEach(walk); else if(o&&typeof o==='object'){ if(o.orderId||o.order_id) pos.add(o.orderId||o.order_id); for(const k in o) walk(o[k]); } }; walk(r); return {pos:[...pos],raw:s.length}; };
const poDetail=async(poId)=>{ const o=(await api('GET','/api/inventory/orders/'+poId)).body.data?.order||{}; return {number:o.number||o.order_number, items:(o.items||[]).length, total:o.total_price??o.totalPrice??o.total, itemsSum:(o.items||[]).reduce((a,i)=>a+Number(i.total_price??i.totalPrice??(Number(i.price||0)*Number(i.quantity||1))),0)}; };
const out=[];
for(let r=1;r<=R;r++){
  // A: existing PO, then 5 at once
  let w=await newWO('A'+r); const first=await part(w,10); const burst=await Promise.all([11,12,13,14,15].map(c=>part(w,c)));
  let st=await state(w); let d=await Promise.all(st.pos.map(poDetail)); const num=(await api('GET','/api/work-orders/view/'+w.id)).body.data.work_order.number;
  out.push({scen:'A existing PO + 5 at once',round:r,wo:num,first:first.status,burst:burst.map(b=>b.status),errors:burst.filter(b=>b.status>=300).map(b=>JSON.stringify(b.body).slice(0,140)),pos:d});
  // B: no PO yet, 5 at once
  w=await newWO('B'+r); const burst2=await Promise.all([21,22,23,24,25].map(c=>part(w,c)));
  st=await state(w); d=await Promise.all(st.pos.map(poDetail)); const num2=(await api('GET','/api/work-orders/view/'+w.id)).body.data.work_order.number;
  out.push({scen:'B no PO + 5 at once',round:r,wo:num2,burst:burst2.map(b=>b.status),errors:burst2.filter(b=>b.status>=300).map(b=>JSON.stringify(b.body).slice(0,140)),pos:d});
}
const w=await newWO('C'); const one=await part(w,30); const st=await state(w); const d=await Promise.all(st.pos.map(poDetail)); const num3=(await api('GET','/api/work-orders/view/'+w.id)).body.data.work_order.number;
out.push({scen:'C single part',wo:num3,status:one.status,pos:d});
for(const o of out) console.log(JSON.stringify(o));
fs.writeFileSync(`/home/user/Manual-test-Cases/build/sv13947-po-deadlock-2026-12-18/race-${ENV}-${Date.now()}.json`,JSON.stringify({vendor:vend.name,results:out},null,1));
