// One impersonation on Production: Admin -> test technician -> Exit. Logs every switch request with its UTC time.
import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const PRE=process.argv[2]!=='go'; const R='../raw/';
const [u,pw]=fs.readFileSync('/tmp/prod/creds','utf8').trim().split('\n');
const [tu]=fs.readFileSync('/tmp/prod/creds.tptech','utf8').trim().split('\n');
const s=await open({env:'prod',dir:'/tmp/qa11171',user:u,pw,vp:{width:1600,height:1000},dpr:2}); const p=s.page;
const log=[]; p.on('response',async r=>{const x=new URL(r.url()); if(/switch-user|impersonat/.test(x.pathname)){ let b=''; try{b=(await r.text()).slice(0,1500)}catch(e){} log.push({utc:new Date().toISOString(),m:r.request().method(),st:r.status(),path:x.pathname,req:r.request().postData(),server_date:r.headers()['date'],body:b}); }});
const api=x=>p.evaluate(async x=>{const r=await fetch('https://api.shopview.com'+x,{credentials:'include',headers:{Accept:'application/json'}}); return {st:r.status,j:await r.json().catch(()=>null)}},x);
try{
 console.log('build',await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content));
 const st=await api('/api/staff?limit=500'); const L=st.j?.data?.staff||st.j?.data?.items||st.j?.data||[]; const arr=Array.isArray(L)?L:Object.values(L);
 const pick=e=>arr.filter(x=>(x.email||'').toLowerCase()===e.toLowerCase()).map(x=>({id:x.id,staff_id:x.staff_id,name:x.name||[x.first_name,x.last_name].join(' '),role:x.role_label||x.role,role_id:x.role_id,active:x.is_active}));
 const op=pick(u), tg=pick(tu); console.log('staff',st.st,arr.length,'operator',JSON.stringify(op),'target',JSON.stringify(tg),'target domain',tu.split('@')[1]);
 const ro=await api('/api/roles/'+op[0]?.role_id); console.log('role',ro.st,JSON.stringify(ro.j).slice(0,350));
 if(!PRE&&tg.length===1&&tg[0].active!==false){
  const t0=new Date().toISOString();
  await p.goto('https://app.shopview.com/impersonate-user/'+tg[0].id,{waitUntil:'commit'});
  await p.waitForSelector('[data-test-id="button_exit_impersonation"]',{timeout:40000}); await p.waitForLoadState('networkidle',{timeout:15000}).catch(()=>{}); await p.waitForTimeout(1500);
  const bar=(await p.locator('.impersonation-bar').innerText()).replace(/\s+/g,' '); console.log('BANNER',bar);
  await p.screenshot({path:R+'1-switched.png'}); fs.writeFileSync(R+'1-switched.rects.json',JSON.stringify(await p.evaluate(()=>{const b=e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]};return {bar:b(document.querySelector('.impersonation-bar span')),exit:b(document.querySelector('[data-test-id=button_exit_impersonation]'))}})));
  const t1=new Date().toISOString(); await p.click('[data-test-id="button_exit_impersonation"]');
  await p.waitForSelector('[data-test-id="button_exit_impersonation"]',{state:'detached',timeout:40000}).catch(()=>console.log('BAR STILL THERE'));
  await p.waitForTimeout(1500); await p.screenshot({path:R+'2-exited-early.png'});
  await p.waitForLoadState('networkidle',{timeout:15000}).catch(()=>{}); await p.waitForTimeout(1000);
  console.log('after exit bars',await p.locator('.impersonation-bar').count(),'url',p.url()); await p.screenshot({path:R+'3-exited.png'});
  const me=await api('/api/staff?limit=500'); console.log('admin list after exit',me.st);
  console.log('opened link',t0,'clicked exit',t1);
 }
 for(const l of log){ console.log(JSON.stringify({...l,body:l.body.slice(0,260)}).split(u).join('<admin>').split(tu).join('<tech>')); }
 if(!PRE) fs.writeFileSync(R+'requests.json',JSON.stringify(log.map(l=>({...l,body:undefined})),null,1));
}finally{ await s.close(); }
