import {login,api} from './prodapi.mjs';
await login();
for(const id of ['a918abc1-d81a-4e45-aad1-1769dc0bfdd4','81492295-7dd5-4f6a-b557-d2b72ebc00df']){ const r=await api('POST','/api/work-orders/change-contact',{work_order_id:id,contact_id:'f8d2cf2e-bda5-47c0-87c0-f866c04564d5'}); const w=(await api('GET','/api/work-orders/view/'+id)).body.data.work_order; console.log(w.number,w.status_value,'contact',r.status); }
