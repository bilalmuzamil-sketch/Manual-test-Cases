import fs from 'fs';
const ENV=process.argv[2]||'staging'; let api;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};}; }
else { const m=await import('./prodapi.mjs'); await m.login(); api=m.api; }
const S=x=>JSON.stringify(x).slice(0,500);
const cats=(await api('GET','/api/inventory/categories')).body; const cl=(cats.data?.collection||cats.data||cats); const cat=cl.find(x=>/HD-Fasteners|Uncategorized/.test(x.label))||cl[0]; console.log('cat',S(cat));
const bl=(await api('GET','/api/inventory/bin-locations')).body; console.log('bins',S(bl)); const bins=(bl.data?.binLocations||[]); const bin=bins[0]; const binId=bin?.id||bin?.value;
const n='ZZ13949P-'+Date.now()%1000000;
const r=await api('POST','/api/inventory/parts/create',{part_number:n,description:'ZZAUTOTEST SV-13949 probe',category_id:cat.value||cat.id,quantity:0,cost:5,purchase_price:5,sell_price:10,tags:[],bins:[{id:binId,quantity:0,isDefault:true}]});
console.log('create',r.status,S(r.body));
const l=await api('GET','/api/inventory/parts?search='+n); console.log('list',l.status,S(l.body));
