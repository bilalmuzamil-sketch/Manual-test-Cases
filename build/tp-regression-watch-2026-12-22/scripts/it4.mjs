// Item 4: Technician (no See Financial Data, can edit lines) changes a fixed line total in the Edit Line window
import fs from 'fs'; import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs';
const PROD=process.env.ENV==='prod', E=PROD?'prod':'stg', EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev';
const L=(...a)=>console.log(...a);
let s; for(const d of ['/tmp/qa4p','/tmp/qa4s','/tmp/qa4t']) fs.mkdirSync(d,{recursive:true});
if(PROD){ const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n'); s=await open({env:'prod',dir:'/tmp/qa4p',user:u,pw,vp:{width:1600,height:1000},dpr:2}); }
else s=await open({env:'staging',dir:'/tmp/qa4s',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'admin',vp:{width:1600,height:1000},dpr:2});
const A=async(m,p,b)=>{const x=await s.api(p,m==='GET'?null:{method:m,headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})}); return {st:x.status,j:x.json||x.text};};
const ws=(await A('GET','/api/staff/my-workplaces')).j; const wl=(ws.data?.collection||ws.data||ws); 
const WP=PROD? (wl.find(w=>/for ryan/i.test(w.name||w.label||''))) : (wl.find(w=>/heavy duty - 9919/i.test(w.name||w.label||'')));
const wpid=WP.id||WP.value, tz=WP.timezone||WP.workplace_timezone||'America/Edmonton'; L('workplace',WP.name||WP.label,wpid,tz);
L('loc',(await A('POST','/api/iam/change-location',{workplace_id:wpid,workplace_timezone:tz})).st);
const comp=PROD?'ac451dff-502d-4852-9587-49fa0e73369e':'9a07fe86-a669-4559-8e0d-6ed30df2e8f3';
const veh=((await A('GET','/api/vehicles?company_id='+comp)).j.data?.collection||[])[0]; L('vehicle',veh?.id);
const wo=await A('POST','/api/work-orders/create',{company_id:comp,vehicle_id:veh.id,workplace_id:wpid,start_date:new Date().toISOString().slice(0,10),is_vehicle_here:true}); const woId=wo.j.data?.id||wo.j.data?.work_order_id||wo.j.id; L('wo',wo.st,woId);
const ln=await A('POST','/api/work-orders/lines/create',{work_order_id:woId,line_name:'ZZAUTOTEST TP item4 fixed total',status:'authorized',fixed_line_total:100,fixed_line_labor_price:50,fixed_line_parts_price:50,is_diagnosis:false,is_authorized_to_repair:true,is_parts_required_are_authorized:true}); L('line',ln.st,JSON.stringify(ln.j).slice(0,160));
const lines=(await A('GET','/api/work-orders/lines/'+woId)).j.data.collection; const line=lines[0]; const lineId=line.line_id||line.id; L('wo#',line.work_order_display_number,'lineId',lineId,'fixed',line.fixed_line_total);
const pr=await A('POST','/api/work-orders/part/make-request',{work_order:woId,line:lineId,description:'ZZAUTOTEST TP item4 part',part_number:'ZZ4'+Date.now()%100000,quantity:1,part_source_type:'vendor',is_authorized:true,cost:10,sell_price:20}); L('part',pr.st);
const SUF=process.env.SUF||''; fs.writeFileSync(EV+`/${E}-item4${SUF}.json`,JSON.stringify({woId,lineId,wo:line.work_order_display_number}));
// become the Technician
let p=s.page; let t;
if(PROD){ await s.browser.close(); const [tu,tp]=fs.readFileSync('/tmp/prod/creds.tptech','utf8').trim().split('\n'); t=await open({env:'prod',dir:'/tmp/qa4t',user:tu,pw:tp,vp:{width:1600,height:1000},dpr:2}); p=t.page; s=t; }
else { t=await open({env:'staging',dir:'/tmp/qa4t',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),quick:'tech',vp:{width:1600,height:1000},dpr:2}); p=t.page; s=t; }
const me=(await A('GET','/api/auth/me')).j; const fe=(await A('GET','/api/auth/me/fe-permissions')).j?.data?.fe_permissions||[];
L('signed in as',me.data?.email||me.email||JSON.stringify(me).slice(0,80),'| seeFinancialData',fe.includes('seeFinancialData'),'| linesEdit',fe.includes('workOrderLinesCreateAndEdit'));
await p.evaluate(([wp,tz])=>{localStorage.setItem('location',wp);localStorage.setItem('timezone',tz);},[wpid,tz]);
const net=[]; p.on('request',r=>{ if(/lines\/change/.test(r.url())) net.push('REQ '+r.method()+' '+r.url().replace(/^https:\/\/[^/]+/,'')+' '+(r.postData()||'').slice(0,400)); });
p.on('response',async r=>{ if(/lines\/change/.test(r.url())){ let b=''; try{b=(await r.text()).slice(0,300)}catch(e){} net.push('RES '+r.status()+' '+b); } });
await p.goto(s.host.app+'/workorders/'+woId+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="line_title"]',{timeout:90000}); await p.waitForTimeout(2500);
L('row before',(await p.evaluate(id=>{const e=document.querySelector(`[data-test-id="line_total_cost_${id}"]`);return e?e.innerText:'(no total cell)'},lineId)));
await p.click('[data-test-id="line_title"]'); await p.waitForTimeout(3000);
const st=async()=>p.evaluate(()=>{const g=id=>{const e=document.querySelector(`[data-test-id="${id}"]`); if(!e) return null; const inp=e.tagName==='INPUT'?e:e.querySelector('input'); return {val:inp?inp.value:(e.innerText||'').trim().slice(0,40),dis:!!(inp&&(inp.disabled||inp.readOnly))||e.getAttribute('aria-disabled')==='true'||!!e.closest('.q-field--disabled,.q-field--readonly')};};
  return {dlg:(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,120),rate:g('select_labour_type'),total:g('input_fixed_line_total'),labor:g('input_labor_portion'),parts:g('input_parts_portion'),save:g('button_save_close')};});
L('dialog',JSON.stringify(await st()));
await shotWithRects(p,EV+`/${E}-item4${SUF}-dialog.png`,{total:{sel:'[data-test-id="input_fixed_line_total"]',closest:'label'},dlg:{sel:'.q-dialog .q-card'}},2);
const tf=p.locator('[data-test-id="input_fixed_line_total"]'); 
if(await tf.count()){ const inp=(await tf.evaluate(e=>e.tagName))==='INPUT'?tf:tf.locator('input');
  if(await inp.isEditable().catch(()=>false)){ await inp.click({clickCount:3}); await p.keyboard.type('120'); await p.keyboard.press('Tab'); await p.waitForTimeout(1200);
    L('after typing 120',JSON.stringify(await st()));
    await p.click('[data-test-id="button_save_close"]'); await p.waitForTimeout(4000);
    L('toast',await p.evaluate(()=>[...document.querySelectorAll('.q-notification')].map(e=>e.innerText.trim()).join(' | ')));
    L('dialog after save',(await p.evaluate(()=>(document.querySelector('.q-dialog')?.innerText||'none').replace(/\s+/g,' ').slice(0,200))));
    await shotWithRects(p,EV+`/${E}-item4${SUF}-after-save.png`,{dlg:{sel:'.q-dialog .q-card'}},2).catch(()=>{});
  } else L('total box is NOT editable for this user'); }
L(net.join('\n'));
await p.goto(s.host.app+'/workorders/'+woId+'/lines',{waitUntil:'domcontentloaded'}); await p.waitForSelector('[data-test-id="line_title"]',{timeout:90000}); await p.waitForTimeout(2500);
L('row after reload',(await p.evaluate(id=>{const e=document.querySelector(`[data-test-id="line_total_cost_${id}"]`);return e?e.innerText:'(no total cell)'},lineId)));
const l2=(await A('GET','/api/work-orders/lines/'+woId)).j.data.collection[0]; L('server fixed_line_total',l2.fixed_line_total,l2.fixed_line_labor_price??'',l2.fixed_line_parts_price??'');
await s.browser.close().catch(()=>{});
