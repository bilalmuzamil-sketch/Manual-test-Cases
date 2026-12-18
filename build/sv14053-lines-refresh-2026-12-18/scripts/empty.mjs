import {login,changeLocation,api} from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
const {sessCookie:c}=await login('admin'); await changeLocation(c,'41369a91-00f8-4cef-95e3-cd0fe3cdaea3','America/Los_Angeles');
const id=(await api(c,'POST','/api/work-orders/create',{company_id:'853fbeb8-967b-44c8-abb8-f7843ac06301',vehicle_id:'8ed12a63-6b2c-4689-817f-122820ee2302',workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true})).body.data.work_order_id;
const w=(await api(c,'GET','/api/work-orders/view/'+id)).body.data.work_order; console.log('EMPTY',id,w.number,w.status_value);
