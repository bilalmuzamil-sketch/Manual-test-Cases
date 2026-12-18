const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles');
const api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};};
const cl=(await api('GET','/api/inventory/categories')).body.data; const cat=(cl.collection||cl).find(x=>/HD-Fasteners/.test(x.label));
const bin=(await api('GET','/api/inventory/bin-locations')).body.data.binLocations[0];
const pn='ZZ49C'+String(Date.now()%1000).padStart(3,'0');
const r=await api('POST','/api/inventory/parts/create',{part_number:pn,description:'Part C with core ZZAUTOTEST SV-13949',category_id:cat.value,quantity:0,cost:9,purchase_price:9,sell_price:20,core_charge:3,tags:[],bins:[{id:bin.id,quantity:0,isDefault:true}]});
console.log('create',r.status,JSON.stringify(r.body).slice(0,300));
const l=await api('GET','/api/inventory/parts?search='+pn); console.log('list',JSON.stringify((l.body.data.collection||[]).map(x=>({pn:x.part_number,id:x.id,is_core:x.is_core,core_part_id:x.core_part_id,core_charge:x.core_charge}))));
console.log('PN',pn);
