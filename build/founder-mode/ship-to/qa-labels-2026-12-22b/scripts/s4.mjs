import {boot,obs,saveObs,st,saveSt} from './L.mjs';
const H=await boot(); const o=obs(); const S=st();
for(const key of ['woA','woB']){ const W=S[key]; const ln=W.lines[0].line_id;
  const r=await H.call('POST','/work-orders/lines/change',{work_order_id:W.id,line_id:ln,line_name:'ZZAUTOTEST fixed price line',fixed_price:1,fixed_line_total:100,fixed_line_labor_price:100,fixed_line_parts_price:0});
  const lines=(await H.call('GET','/work-orders/lines/'+W.id)).body?.data?.collection||[];
  const est=await H.call('POST','/work-orders/invoices/estimate',{work_order_id:W.id});
  const info={status:r.status,resp:JSON.stringify(r.body).slice(0,200),lines:lines.map(l=>({n:l.line_name,st:l.status,fix:l.fixed_price,tot:l.fixed_line_total})),estimate:est.status+' '+JSON.stringify(est.body).slice(0,300)};
  o.seed.push({t:new Date().toISOString(),op:'fixedPrice',key,number:W.number,...info}); saveObs(o); console.log(key,JSON.stringify(info).slice(0,900)); }
await H.b.browser.close();
