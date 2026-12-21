import {boot} from './a.mjs'; import fs from 'fs'; import {EV} from './lib.mjs';
const st=JSON.parse(fs.readFileSync(EV+'/prod-state.json'));
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c');
const base={work_order:st.wo,line:st.line,description:'22',part_number:'0022',part_category_id:'00e200b1-59fe-4c4a-88a1-952a6d38fee0',vendor_id:null,cost:20,sell_price:180,inventory_part_id:'1a6c795d-6793-4abb-a961-4cf752a66751',part_source_type:'inventory',quantity:1};
for(const [n,b] of [['nocore',base],['qtystr',{...base,quantity:'1'}],['min',{work_order:st.wo,line:st.line,description:'22',quantity:1,part_source_type:'inventory',inventory_part_id:base.inventory_part_id,part_number:'0022',part_category_id:base.part_category_id}]]){
 const r=await s.A('POST','/api/work-orders/part/make-request',b); console.log(n,r.status,JSON.stringify(r.j).slice(0,200)); if(r.status<300) break; }
await s.close();
