import fs from 'fs';
const [ENV,TAG]=process.argv.slice(2); let api;
if(ENV==='staging'){ const m=await import('/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs'); const {sessCookie:c}=await m.login('admin'); await m.changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles'); api=async(mt,p,b)=>{const r=await m.api(c,mt,p,b??undefined); return {status:r.status,body:r.body};}; }
else { const m=await import('./prodapi.mjs'); await m.login(); api=m.api; }
const seed=JSON.parse(fs.readFileSync(`../ev/seed-${ENV}-${TAG}.json`,'utf8'));
const o=(await api('GET','/api/inventory/orders/'+seed.orderId)).body.data.order; console.log('item keys',Object.keys(o.items[0]).join(','), JSON.stringify(o.items[0]).slice(0,500));
const rv=await api('POST','/api/inventory/orders/receive-view',{orderIds:[seed.orderId]}); console.log('receive-view',JSON.stringify(rv.body).slice(0,1200));
