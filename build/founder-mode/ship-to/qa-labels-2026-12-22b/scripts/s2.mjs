import {boot,obs,saveObs,st,saveSt} from './L.mjs';
const H=await boot(); const o=obs(); const S=st();
for(const key of ['woA','woB']){ const W=S[key]; const ln=W.lines[0].line_id;
  const r=await H.call('POST','/work-orders/lines/change-tech-time',{work_order_id:W.id,line_id:ln,tech_time:60});
  const v=await H.call('GET','/work-orders/view/'+W.id); const w=v.body?.data?.work_order||{};
  W.techTime={status:r.status,resp:JSON.stringify(r.body).slice(0,150)}; W.sub_total=w.sub_total; W.total=w.total_cost??w.total; W.status=w.status; saveSt(S);
  o.seed.push({t:new Date().toISOString(),op:'techTime60min',key,number:W.number,status:r.status,sub_total:w.sub_total,total:W.total}); saveObs(o);
  console.log(key,W.number,r.status,JSON.stringify(r.body).slice(0,150),'sub',w.sub_total,'total',W.total,w.status); }
await H.b.browser.close();
