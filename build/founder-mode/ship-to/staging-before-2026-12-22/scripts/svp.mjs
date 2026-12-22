// private-session API helper: uses /tmp/cln-st/cookies.json (one sign-in at 11:22:08Z); never re-logs in
import fs from 'fs';
export const HD='b3c8c820-f815-4cf1-8938-10956c5ee71a';
const c=JSON.parse(fs.readFileSync('/tmp/cln-st/cookies.json','utf8'));
let S=Object.entries(c).map(([k,v])=>`${k}=${v}`).join('; ');
const UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36';
const H=()=>({Cookie:S,'User-Agent':UA,Accept:'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/'});
let CUR={wp:HD};
export async function api(_s, method, path, body){ const url=path.startsWith('http')?path:'https://api.staging.shopview.com'+path; const o={method,redirect:'manual',headers:H()}; if(body!==undefined){o.headers['Content-Type']='application/json'; o.body=JSON.stringify(body);} const r=await fetch(url,o); const t=await r.text(); let j=null; try{j=JSON.parse(t);}catch{} return {status:r.status, body:j??t}; }
export async function sess(key='admin', wp=HD, tz='America/Edmonton'){ CUR={wp,tz}; const c=await api(null,'POST','/api/iam/change-location',{workplace_id:wp,workplace_timezone:tz}); return {status:200, loc:c.status}; }
export async function call(method, path, body){ const r=await api(null, method, path, body); if(r.status===401) throw new Error('SESSION EXPIRED (401) on '+path); return r; }
export function must(r,label){ if(r.status>=300) throw new Error(label+' -> '+r.status+' '+JSON.stringify(r.body).slice(0,600)); return r.body; }
export async function raw(method,path,body){ return api(null,method,path,body); }
export async function switchUser(){ throw new Error('not used'); }
export function curWp(){ return CUR.wp; }
