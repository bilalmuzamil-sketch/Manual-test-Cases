import fs from 'fs'; import {boot} from './a.mjs';
const PO='3017c6ec-561f-4657-a98d-fc14f8b180c0', W='d1303a47-97bd-4fd0-a5ac-33f478d0e88d';
const s=await boot('555206ea-2a33-4ca1-a29a-5431b0f7648c');
const v=await s.A('POST','/api/inventory/orders/receive-view',{orderIds:[PO]}); const g=v.j.data.vendors[0]; const po=g.purchaseOrders[0]; const it=po.items[0];
console.log('vendor',g.vendorId,'item keys',Object.keys(it).join(','));
const body={vendor_id:g.vendorId,invoice_number:'ZZ3INV106097',invoice_date:new Date().toISOString().slice(0,10),note:'',total:0,tax:0,items:[{id:it.orderItemId,order_item_id:it.orderItemId,part_request_id:it.partRequestId,cost:0,quantity:1,received_quantity:1,description:it.description,part_number:it.partNumber,line_id:it.lineId,sell_price:it.sellPrice,work_order_id:W,order_id:PO,order_number:it.orderNumber}]};
const r=await s.A('POST','/api/orders/receive-requested-parts',body); console.log('receive',r.status,JSON.stringify(r.j).slice(0,300));
await s.close();
