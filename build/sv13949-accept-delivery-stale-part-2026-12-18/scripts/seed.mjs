// seeds parts A (cost 5) and B (cost 7), qty 0, and a PO whose one line is linked to A (as picking A leaves it). env staging|prod, tag
import fs from 'fs';
const ENV=process.argv[2]||'staging'; const TAG=process.argv[3]||'x'; let api;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};}; }
else { const m=await import('./prodapi.mjs'); await m.login(); api=m.api; }
const S=x=>JSON.stringify(x).slice(0,300);
const cl=((await api('GET','/api/inventory/categories')).body.data); const cat=(cl.collection||cl).find(x=>/HD-Fasteners|Uncategorized/.test(x.label))||(cl.collection||cl)[0];
const bin=(await api('GET','/api/inventory/bin-locations')).body.data.binLocations.find(b=>b.isDefault)||null;
const stamp=String(Date.now()%1000).padStart(3,"0"); const pre=`ZZ49${TAG}${stamp}`;
const mk=async(letter,cost)=>{ const r=await api('POST','/api/inventory/parts/create',{part_number:`${pre}-${letter}`,description:`Part ${letter} ZZAUTOTEST SV-13949`,category_id:cat.value||cat.id,quantity:0,cost,purchase_price:cost,sell_price:20,tags:[],bins:[{id:bin.id,quantity:0,isDefault:true}]}); if(r.status!==201) throw new Error('create '+letter+' '+S(r.body)); return {id:r.body.data.part_id,number:`${pre}-${letter}`,cost}; };
const A=await mk('A',5), B=await mk('B',7);
const vend=(await api('GET','/api/parts-catalogue/vendors?pagination[page]=1&pagination[rowsPerPage]=20&pagination[sortBy]=&pagination[descending]=false&search=')).body.data.collection; const v=vend[0];
const o=await api('POST','/api/inventory/orders/create',{vendor_id:v.id,items:[{id:A.id,part_id:A.id,is_core:false,part_number:A.number,quantity:1,price:25,description:"Part A ZZAUTOTEST SV-13949"}]});
if(o.status!==201) throw new Error('order '+S(o.body)); const orderId=o.body.data.order_id;
const od=(await api('GET','/api/inventory/orders/'+orderId)).body.data.order;
const it=od.items[0];
const out={env:ENV,tag:TAG,pre,A,B,vendor:v.name||v.company_name,orderId,orderNumber:od.number||od.order_number,item:{id:it.id||it.order_item_id,part_id:it.part_id,part_number:it.part_number,price:it.price}};
console.log('SEEDED',JSON.stringify(out)); fs.writeFileSync(`../ev/seed-${ENV}-${TAG}.json`,JSON.stringify(out,null,1));
