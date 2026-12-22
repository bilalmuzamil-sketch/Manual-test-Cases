import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
const APP='https://qb1.qa.shopview.com', API='https://sv13430api.qa.shopview.com/api', OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-mapping-2026-12-22', X='/tmp/claude-0/s/009377708766/scratchpad/qa13430/qb1';
fs.mkdirSync(X,{recursive:true});
const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'qb1',route:'/dashboard',key:'admin'});
const p=b.page; p.setDefaultTimeout(20000);
const call=(m,path,body,loc)=>p.evaluate(async({u,m,body,loc})=>{const o={method:m,credentials:'include',headers:{Accept:'application/json'}}; if(loc)o.headers['x-location-id']=loc; if(body!==undefined){o.headers['Content-Type']='application/json';o.body=JSON.stringify(body);} const r=await fetch(u,o); const t=await r.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:r.status,body:j??t.slice(0,300)};},{u:API+path,m,body,loc});
const R={marker:await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content), at:new Date().toISOString()};
const ws=(await call('GET','/staff/my-workplaces')).body?.data; const list=ws?.collection||ws||[];
R.locations=[];
for(const w of list){ const i=(await call('GET','/bookkeeping/integration',undefined,w.id)).body?.data||{}; fs.writeFileSync(`${X}/integration-${w.id.slice(0,8)}.json`,JSON.stringify(i,null,1));
  R.locations.push({id:w.id,name:w.name,country:w.country_code,timezone:w.timezone,connected:i.authUrl?'no (Connect offered)':(i.status?JSON.stringify(i.status).slice(0,120):'?'),groups:(i.collection||[]).map(g=>g.title+' ('+g.options.length+')')}); }
fs.writeFileSync(`${X}/r.json`,JSON.stringify(R,null,1)); console.log(JSON.stringify(R,null,1));
await b.browser.close();
