import { hiDpi } from './lib.mjs'; import { go, uiReceive, impersonate, exitImpersonation } from './shot.mjs';
const [oid,inv,item,qty,uid]=process.argv.slice(2);
const b=await hiDpi('/dashboard'); const p=b.page;
try{ await p.evaluate(async()=>{ await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'})}); }); await p.reload(); await p.waitForTimeout(3000);
 if(uid){ const w=await impersonate(p,uid); const bar=await p.evaluate(()=>document.body.innerText.match(/Account Access Mode:?\s*([^\n]*)/)?.[1]); console.log(JSON.stringify(w.who),bar); if(!bar) throw new Error('not signed in as the other user'); }
 console.log(JSON.stringify(await uiReceive(p,oid,inv,{qty:item!=='-'?{[item]:qty}:{}})).slice(0,1500)); await p.screenshot({path:'recv-'+inv+'.png'});
}catch(e){console.log('ERR',String(e).slice(0,400)); await p.screenshot({path:'recv-'+inv+'.png'});} finally{ if(uid) await exitImpersonation(p).catch(()=>{}); await b.browser.close(); }
