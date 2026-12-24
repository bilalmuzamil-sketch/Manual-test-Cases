// real customer browser on the portal; one stored session per person
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const {chromium}=pkg; import fs from 'fs';
export const P='https://shopview-portal-feature-branch-xn74b9.laravel.cloud'; export const PW=fs.readFileSync('/tmp/sv12577/pw','utf8').trim();
export const em=t=>`<mailbox>+sv12577${t}@<domain>`;
export async function person(name,{dpr=1,dir='/tmp/qa60'}={}){ const st=`/tmp/sv12577/prof/${name}.json`;
  const b=await chromium.launch({headless:true,proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy},args:['--no-sandbox','--ignore-certificate-errors']});
  const ctx=await b.newContext({viewport:{width:1440,height:950},deviceScaleFactor:dpr,ignoreHTTPSErrors:true,...(fs.existsSync(st)?{storageState:st}:{})}); const p=await ctx.newPage(); p.setDefaultTimeout(9000);
  const reqs=[]; p.on('response',r=>{ if(r.request().method()!=='GET') reqs.push([r.request().method(),r.status(),r.url().replace(P,'').slice(0,150),(r.request().postData()||'').slice(0,300)]); });
  const s={b,ctx,p,reqs,name, async settle(ms=1000){ await p.waitForLoadState('networkidle',{timeout:12000}).catch(()=>{}); await p.waitForTimeout(ms); },
    async go(u){ await p.goto(u.startsWith('http')?u:P+u,{waitUntil:'domcontentloaded',timeout:60000}); await s.settle(); return p.url(); },
    async text(n=1500){ return (await p.locator('body').innerText()).replace(/\s+/g,' ').slice(0,n); },
    async props(u){ const r=await p.evaluate(async u=>{const r=await fetch(u,{headers:{Accept:'text/html'}});return {st:r.status,url:r.url,t:await r.text()}},u); const i=r.t.lastIndexOf('type="application/json">'); if(i<0) return {st:r.st,url:r.url,raw:r.t.slice(0,300)}; const d=JSON.parse(r.t.slice(i+24,r.t.indexOf('</script>',i))); return {st:r.st,url:r.url,component:d.component,props:d.props}; },
    async shot(n){ await p.screenshot({path:`/tmp/sv12577/shots/${n}.png`}); },
    async save(){ await ctx.storageState({path:st}); fs.chmodSync(st,0o600); }, async close(){ await s.save(); await b.close(); } };
  return s; }
