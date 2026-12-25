import * as S from './seedlib.mjs'; import fs from 'fs';
const ST=JSON.parse(fs.readFileSync('state.json','utf8')); await S.sess(); const K='PR-S9-62',R=ST[K].records; const x=process.argv[2]; const off={A:0,B:1,C:2}[x];
const d=new Date(Date.now()-off*864e5);
try{ const r=await S.receiveMulti([R[x].order],R.vendorId,'96201',{date:d}); console.log('OK',JSON.stringify(r).slice(0,300)); R[x].savedAt=new Date().toISOString(); R[x].invoiceDate=d.toISOString().slice(0,10); fs.writeFileSync('state.json',JSON.stringify(ST,null,1)); }catch(e){ console.log('ERR',String(e).slice(0,700)); }
const c=(await S.call('GET','/api/inventory/deliveries?search=96201&limit=20')).body?.data; console.log(JSON.stringify((c?.collection||c?.response?.collection||[]).slice(0,5)).slice(0,1500));
