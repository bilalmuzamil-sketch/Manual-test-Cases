import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
export const APP='https://sv13430.qa.shopview.com', API='https://sv13430api.qa.shopview.com';
export const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qa-labels-2026-12-22b';
export const OBS=OUT+'/observations.json', STATE='/tmp/claude-0/s/009377708766/scratchpad/qa13430/state22b.json';
export const obs=()=>fs.existsSync(OBS)?JSON.parse(fs.readFileSync(OBS,'utf8')):{env:APP,shots:[],seed:[],settings:[],notes:{}};
export const saveObs=o=>fs.writeFileSync(OBS,JSON.stringify(o,null,1));
export const st=()=>fs.existsSync(STATE)?JSON.parse(fs.readFileSync(STATE,'utf8')):{};
export const saveSt=s=>fs.writeFileSync(STATE,JSON.stringify(s,null,1));
export async function boot(){
  const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'sv13430',route:'/dashboard',key:'admin'});
  const p=b.page; p.setDefaultTimeout(15000);
  const H={b,p,
    marker: await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content),
    async call(method,path,body){ return p.evaluate(async({u,method,body})=>{ const o={method,credentials:'include',headers:{Accept:'application/json'}}; if(body!==undefined){o.headers['Content-Type']='application/json'; o.body=JSON.stringify(body);} const r=await fetch(u,o); const t=await r.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:r.status, body:j??t.slice(0,300)}; },{u:API+'/api'+path,method,body}); },
    async wait(ms=3000){ await p.waitForTimeout(ms); try{await p.waitForLoadState('networkidle',{timeout:8000})}catch{} },
    async go(route,ms=6000){ await p.goto(APP+route,{waitUntil:'domcontentloaded'}); await H.wait(ms); },
    async shot(o,name,what,opts={}){ await p.screenshot({path:`${OUT}/${name}`,...opts}); o.shots.push({file:name,what,url:p.url().replace(APP,''),at:new Date().toISOString(),marker:H.marker}); saveObs(o); },
    async vis(sel){ return p.evaluate(s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent).map(e=>((e.getAttribute('data-test-id')||'')+' = '+(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim()).slice(0,140)),sel); },
  };
  return H;
}
