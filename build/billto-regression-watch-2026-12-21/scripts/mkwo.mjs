import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const { sessCookie:s } = await login('admin'); await changeLocation(s,'b3c8c820-f815-4cf1-8938-10956c5ee71a');
const sd=new Date().toISOString().slice(0,19).replace('T',' ');
const r=await api(s,'POST','/api/work-orders/create',{company_id:'f24e3397-0c37-4fee-8e9f-251ee71d9114',vehicle_id:'caa8d7b2-9b76-496c-9ea0-db466aab8c24',workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',start_date:sd,is_vehicle_here:true});
const id=r.body.data.work_order_id; const v=await api(s,'GET','/api/work-orders/view/'+id); const w=v.body.data.work_order||v.body.data; console.log(id,w.number,w.display_number,w.status,w.company_name,'billto',w.bill_to_company_name);
