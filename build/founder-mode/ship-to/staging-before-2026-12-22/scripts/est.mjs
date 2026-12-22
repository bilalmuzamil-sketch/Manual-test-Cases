import * as S from './seedlib.mjs'; import fs from 'fs';
const ST=JSON.parse(fs.readFileSync('state.json')); await S.sess(); const W=ST['10005786'].records.wos.A;
const r=await S.call('POST','/api/work-orders/change-status',{id:W.id,status:'estimate'}); console.log(r.status, JSON.stringify(r.body).slice(0,200));
const v=await S.woView(W.id); const w=v.work_order; console.log(w.status, w.sub_total, w.total_tax_cost, w.total_cost); W.status=w.status; S.log({op:'woStatus',key:'10005786',to:'estimate',status:r.status,after:w.status}); fs.writeFileSync('state.json',JSON.stringify(ST,null,1));
