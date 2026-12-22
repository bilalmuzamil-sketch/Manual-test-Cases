import fs from 'fs'; import {boot} from './a.mjs'; import {PROD,BASE,EV} from './lib.mjs';
const WP='555206ea-2a33-4ca1-a29a-5431b0f7648c', WO='ad2d83ac-2f22-4406-8f1e-e0c766caa8a1'; const SF=EV+'/prod-ft.json'; const st=JSON.parse(fs.readFileSync(SF)); const save=()=>fs.writeFileSync(SF,JSON.stringify(st,null,1));
const s=await boot(WP); const L=(...a)=>console.log(...a);
const cats=(await s.A('GET','/api/inventory/categories')).j.data.collection; L('cats',cats.length);
if(!st.exCat){ const r=await s.A('POST','/api/parts-catalogue/add-category',{name:'ZZAUTOTEST TP tax exempt '+Date.now().toString().slice(-5),isTaxExempt:true}); L('addcat',r.status,JSON.stringify(r.j).slice(0,200)); st.exCat=r.j.data?.id||r.j.data?.category_id||r.j.data; save(); }
const unc='00e200b1-59fe-4c4a-88a1-952a6d38fee0';
if(!st.line2){ const r=await s.A('POST','/api/work-orders/lines/create',{work_order_id:WO,line_name:'ZZAUTOTEST TP C1 tax split',is_diagnosis:false,is_authorized_to_repair:false,is_parts_required_are_authorized:false,status:'authorization_required',fixed_line_total:100.01,fixed_line_labor_price:10,fixed_line_parts_price:90.01,description:'ZZAUTOTEST'}); L('line2',r.status,JSON.stringify(r.j).slice(0,150)); st.line2=r.j.data?.line_id; save(); }
if(!st.parts2){ st.parts2=[];
 for(const [pn,cost,cat] of [['ZZC1-TA',100,unc],['ZZC1-TB',40,st.exCat]]){ const r=await s.A('POST','/api/work-orders/part/make-request',{work_order:WO,line:st.line2,description:pn,part_number:pn,quantity:1,part_source_type:'vendor',is_authorized:false,part_category_id:cat,cost,sell_price:cost}); L('part',pn,r.status,JSON.stringify(r.j).slice(0,120)); st.parts2.push(r.j.data?.id); }
 save(); }
const ls=(await s.A('GET','/api/work-orders/lines/'+WO)).j.data.collection; for(const l of ls){ L(l.line_name,l.status,'flt',l.fixed_line_total,'parts',l.total_parts_sell_price); for(const pr of l.part_requests||[]) L('  ',pr.part_number,'sell',pr.sell_price,'cost',pr.cost); }
await s.close();
