import fs from 'fs';
const sso=fs.readFileSync('/tmp/qa-cookies/staging-2026-12-29-sso.txt','utf8').match(/sv_sso_session=([^;\s]+)/)[1];
const B='https://sv13755api.qa.shopview.com',A='https://sv13755.qa.shopview.com'; let C='sv_sso_session='+sso;
const h=()=>({Cookie:C,'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0.0.0',Accept:'application/json',Origin:A,Referer:A+'/'});
export async function call(m,p,b){const o={method:m,headers:h(),redirect:'manual',signal:AbortSignal.timeout(45000)}; if(b!==undefined){o.headers['Content-Type']='application/json';o.body=JSON.stringify(b);} const r=await fetch(B+p,o),t=await r.text(); let j;try{j=JSON.parse(t)}catch{j=t} return {status:r.status,body:j,ct:r.headers.get('content-type')};}
export function must(r,l){ if(r.status>=300) throw new Error(l+' '+r.status+' '+JSON.stringify(r.body).slice(0,600)); return r.body; }
export async function login(key='admin'){const r=await fetch(B+'/api/quick-login',{method:'POST',headers:{...h(),'Content-Type':'application/json'},body:JSON.stringify({key})}); const m=(r.headers.get('set-cookie')||'').match(/PHPSESSID=(?!deleted)([^;]+)/); C='sv_sso_session='+sso+'; PHPSESSID='+m[1]; return (await r.json());}
export const coll=r=>r.body?.data?.collection||r.body?.data?.response?.collection||r.body?.data||[];
