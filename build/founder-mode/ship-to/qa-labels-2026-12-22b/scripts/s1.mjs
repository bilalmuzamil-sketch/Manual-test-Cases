import {boot,obs,saveObs,st,saveSt} from './L.mjs';
const H=await boot(); const p=H.p; const o=obs(); const S=st(); o.marker=H.marker;
const coll=r=>r?.body?.data?.collection||r?.body?.data?.response?.collection||[];
const must=(r,w)=>{ if(r.status>=300) throw new Error(w+' '+r.status+' '+JSON.stringify(r.body).slice(0,300)); return r.body; };
const log=x=>{ o.seed.push({t:new Date().toISOString(),...x}); saveObs(o); };
const WP='f8a8b802-7780-4b16-bf10-343caeb616b2';
// customer + contact + asset (API)
if(!S.company){ const name='ZZAUTOTEST ST22b Shop'; const b=must(await H.call('POST','/customers/create',{name,notes:'ZZAUTOTEST Ship To label read 22 Dec 2026',credit_term:'Net 30',country_code:'CA',address_1:'1311 Bernard Avenue',city:'Kelowna',state_or_province:'British Columbia',postal_code:'V1Y 6N3'}),'customer'); S.company=b?.data?.id||b?.data?.company_id; log({op:'customer',name,id:S.company}); saveSt(S); }
if(!S.contact){ const b=must(await H.call('POST','/contacts/create',{company_id:S.company,first_name:'ZZAUTOTEST',last_name:'ST22b'}),'contact'); S.contact=b?.data?.id||b?.data?.contact_id; log({op:'contact',id:S.contact}); saveSt(S); }
if(!S.vehicle){ const b=must(await H.call('POST','/vehicles/create',{company_id:S.company,customer_id:S.contact,unit:'ZZAUTOTEST ST22b',vin:'1FTBR3U84RKA22220'}),'vehicle'); S.vehicle=b?.data?.id||b?.data?.vehicle_id; log({op:'vehicle',id:S.vehicle,resp:JSON.stringify(b).slice(0,200)}); saveSt(S); }
const canned=coll(await H.call('GET','/work-orders/canned-lines?limit=200')); const cl=canned.find(x=>Number(x.total_parts||0)===0 && Number(x.total||x.total_labor||x.price||0)>0)||canned.find(x=>Number(x.total_parts||0)===0); log({op:'canned',id:cl?.id,name:cl?.canned_line_name,keys:Object.keys(cl||{}).slice(0,20)});
async function wo(key,lines){ if(S[key]) return S[key];
  const b=must(await H.call('POST','/work-orders/create',{company_id:S.company,vehicle_id:S.vehicle,workplace_id:WP,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true,type:'service',mileage:1000}),'wo '+key);
  const id=b?.data?.id||b?.data?.work_order_id; const W={id,lines:[]};
  for(const done of lines){ const l=must(await H.call('POST',`/work-orders/${id}/lines/create-from-canned-line`,{canned_line_id:cl.id,status:'authorized'}),'line'); const line_id=l?.data?.line_id; const r={line_id,done};
    if(done){ r.story=(await H.call('POST','/work-orders/lines/change-story',{line_id,tech_story:'ZZAUTOTEST Ship To label read',work_order_id:id})).status; const c=await H.call('POST','/work-orders/lines/change-status',{line_id,status:'complete'}); r.complete=c.status+(c.status>=300?' '+JSON.stringify(c.body).slice(0,200):''); }
    W.lines.push(r); }
  const sts=[]; for(const s of ['approved','in_progress']){ const r=await H.call('POST','/work-orders/change-status',{id,status:s}); sts.push(s+':'+r.status+(r.status>=300?' '+JSON.stringify(r.body).slice(0,150):'')); }
  const v=await H.call('GET','/work-orders/view/'+id); W.number=v.body?.data?.work_order?.display_number||v.body?.data?.work_order?.number; W.statuses=sts; W.sub_total=v.body?.data?.work_order?.sub_total;
  S[key]=W; saveSt(S); log({op:'wo',key,...W}); return W; }
const A=await wo('woA',[true,false]);   // one completed line + one unfinished line
const B=await wo('woB',[true]);         // one completed line, for the discount window
console.log('A',JSON.stringify(A)); console.log('B',JSON.stringify(B));
// (h) part sale menu: open the newest part sale, open its action menu (look only)
const ps=await H.call('GET','/part-sales?'+new URLSearchParams({'pagination[page]':1,'pagination[rowsPerPage]':5,'pagination[sortBy]':'startDate','pagination[descending]':'true'}));
const psRow=(ps.body?.data?.part_sales||ps.body?.data?.collection||ps.body?.data?.work_orders||[])[0]; o.notes.partSaleList=ps.status+' '+JSON.stringify(ps.body).slice(0,200); saveObs(o);
await H.go('/parts/part-sales',6000);
await H.shot(o,'h1-part-sales-list.png','Parts → Part Sales list');
const firstRow=p.locator('tbody tr').first(); try{ await firstRow.click(); await H.wait(6000); }catch(e){ o.notes.psRowErr=String(e).slice(0,150); }
o.notes.partSaleUrl=p.url(); o.notes.partSaleHeaderButtons=await H.vis('main button');
const dd=p.locator('[data-test-id*=action i], button:has-text("Actions"), main button:has(i:text("more_vert"))').first();
try{ await dd.click(); await H.wait(1500); o.notes.partSaleMenu=await H.vis('.q-menu .q-item'); await H.shot(o,'h2-part-sale-actions-menu.png','A part sale opened, its actions menu open (nothing pressed in it)'); await p.keyboard.press('Escape'); }catch(e){ o.notes.psMenuErr=String(e).slice(0,150); }
saveObs(o); console.log(JSON.stringify(o.notes,null,1).slice(0,3000));
await H.b.browser.close();
