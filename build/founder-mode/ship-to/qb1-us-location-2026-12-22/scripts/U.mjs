import {MASK} from './MASK.mjs';
import { bootOrigin } from '/home/user/Manual-test-Cases/build/testing-tools/qa-branch-boot.mjs';
import fs from 'fs';
export const APP='https://qb1.qa.shopview.com', API='https://sv13430api.qa.shopview.com/api';
export const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/qb1-us-location-2026-12-22', X='/tmp/claude-0/s/009377708766/scratchpad/us';
export const IST=process.env.INTUIT_STATE||'/tmp/intuit/qb-qa1us-state.json', QBO='https://sandbox.qbo.intuit.com';
export const red=t=>String(t).replace(/(Welcome|Good (?:morning|afternoon|evening)|Hi|Hello),?\s+[^!\n|]*!?/g,'$1, <name>').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>');
export const OBS=OUT+'/observations.json';
export const obs=()=>fs.existsSync(OBS)?JSON.parse(fs.readFileSync(OBS,'utf8')):{shots:[],steps:[]};
export const saveObs=o=>fs.writeFileSync(OBS,JSON.stringify(o,null,1));
export async function boot({intuit=false}={}){
  const b=await bootOrigin({app:APP,apiHost:'sv13430api.qa.shopview.com',ssoFile:'/tmp/cln-qa13430/sso.txt',label:'qb1',route:'/dashboard',key:'admin'});
  const p=b.page; p.setDefaultTimeout(20000);
  if(intuit){ const s=JSON.parse(fs.readFileSync(IST,'utf8')); await b.ctx.addCookies(s.cookies.filter(c=>/intuit\.com$/.test(c.domain.replace(/^\./,''))||/intuit/.test(c.domain))); }
  const H={b,p,ctx:b.ctx,
    marker: await p.evaluate(()=>document.querySelector('meta[name=app-version]')?.content),
    call:(m,path,body,loc)=>p.evaluate(async({u,m,body,loc})=>{const o={method:m,credentials:'include',headers:{Accept:'application/json'}}; if(loc)o.headers['x-location-id']=loc; if(body!==undefined){o.headers['Content-Type']='application/json';o.body=JSON.stringify(body);} const r=await fetch(u,o); const t=await r.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:r.status,body:j??t.slice(0,300)};},{u:API+path,m,body,loc}),
    async saveIntuit(){ const st=await b.ctx.storageState(); const keep={cookies:st.cookies.filter(c=>/intuit/.test(c.domain)),origins:st.origins.filter(o=>/intuit/.test(o.origin))}; fs.writeFileSync(IST,JSON.stringify(keep)); fs.chmodSync(IST,0o600); return keep.cookies.length; },
    async shot(o,name,what,opts={}){ // hide name/email on Intuit pages
      if(/intuit\.com/.test(p.url())) await p.evaluate(MASK).catch(()=>{});
      await p.screenshot({path:`${OUT}/${name}`,...opts}); o.shots.push({file:name,what,url:red(p.url()).slice(0,160),at:new Date().toISOString()}); saveObs(o); },
    text: async()=>red(await p.evaluate(()=>document.body.innerText)),
  };
  return H;
}
