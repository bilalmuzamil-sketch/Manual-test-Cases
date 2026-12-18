// staging seed at Heavy Duty: N completed WOs ($amounts fixed labor line), invoiced unless "noinv". args: N amounts(comma) [noinv]
import fs from 'fs';
import {login,api,changeLocation} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const HD='b3c8c820-f815-4cf1-8938-10956c5ee71a';
const {sessCookie:c}=await login('admin'); await changeLocation(c,HD);
const A=(m,p,b)=>api(c,m,p,b); const S=x=>JSON.stringify(x).slice(0,240);
const N=Number(process.argv[2]||1), amts=(process.argv[3]||'100').split(',').map(Number), noinv=process.argv[4]==='noinv';
let pick=null; try{pick=JSON.parse(fs.readFileSync((process.env.PICKFILE||'../ev/pick.json'),'utf8'));}catch(e){}
if(!pick){ const cs=(await A('GET','/api/customers/only-with-contacts?pagination[page]=1&pagination[rowsPerPage]=60')).body; const list=cs.data?.collection||cs.data||[];
 for(const c0 of list){ const id=c0.id||c0.value, name=c0.name||c0.label; if(/BT-|Payer|Test-SV|Fleet|ZZ/i.test(name)) continue;
  const vl=(await A('GET','/api/vehicles?company_id='+id)).body.data; const v=(vl?.collection||vl?.vehicles||vl||[]); if(!v.length) continue;
  const cl=(await A('GET',`/api/customers/${id}/contacts?pagination[page]=1&pagination[rowsPerPage]=5`)).body.data; const ct=(cl?.collection||cl?.contacts||cl||[]); if(!ct.length) continue;
  pick={comp:id,name,veh:v[0].id,contact:ct[0].id}; break; }
 fs.writeFileSync((process.env.PICKFILE||'../ev/pick.json'),JSON.stringify(pick)); }
console.log('pick',S(pick));
const made=[]; const d=new Date().toISOString().slice(0,10);
for(let k=0;k<N;k++){ const amt=amts[k%amts.length];
 const cr=await A('POST','/api/work-orders/create',{company_id:pick.comp,vehicle_id:pick.veh,workplace_id:HD,start_date:d,is_vehicle_here:true}); const id=cr.body?.data?.work_order_id; if(!id){console.log('create',cr.status,S(cr.body));break;}
 await A('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:pick.contact});
 const ln=await A('POST','/api/work-orders/lines/create',{work_order_id:id,line_name:'ZZAUTOTEST SV-14155 line',is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true,status:'authorized',fixed_line_total:amt,fixed_line_labor_price:amt,fixed_line_parts_price:0,description:'ZZAUTOTEST'}); const lineId=ln.body?.data?.line_id;
 await A('POST','/api/work-orders/change-mileage',{work_order_id:id,mileage:'12345'}); await A('POST','/api/work-orders/change-engine-hours',{work_order_id:id,engine_hours:'120'});
 await A('POST','/api/work-orders/lines/change-story',{line_id:lineId,tech_story:'ZZAUTOTEST work done',work_order_id:id});
 await A('POST','/api/work-orders/lines/change-status',{line_id:lineId,status:'complete',workOrderId:id});
 let w=(await A('GET','/api/work-orders/view/'+id)).body.data.work_order;
 if(w.status_value!=='complete'){ for(const st of ['approved','in_progress','ready_for_review','complete']) await A('POST','/api/work-orders/change-status',{id,status:st}); w=(await A('GET','/api/work-orders/view/'+id)).body.data.work_order; }
 let inv=null; if(!noinv){ const iv=await A('POST','/api/invoices/create',{work_order_id:id,issue_date:d,due_date:d}); inv=iv.body?.data; if(iv.status>=300) console.log('inv',iv.status,S(iv.body)); w=(await A('GET','/api/work-orders/view/'+id)).body.data.work_order; }
 const row={id,number:w.number,status:w.status_value,amt,total:w.total_price??w.totalPrice,invoice_id:inv?.invoice_id,cust_acct:inv?.customer_account_id}; console.log('MADE',S(row)); made.push(row);}
const f='../ev/seeded.json'; let all=[]; try{all=JSON.parse(fs.readFileSync(f,'utf8'));}catch(e){} fs.writeFileSync(f,JSON.stringify(all.concat(made),null,1));
