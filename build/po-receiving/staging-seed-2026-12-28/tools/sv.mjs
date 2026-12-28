import { login, api, changeLocation } from '/home/user/Manual-test-Cases/build/testing-tools/staging-admin.mjs';
export const HD='b3c8c820-f815-4cf1-8938-10956c5ee71a';
let S=null; let CUR={wp:HD,tz:'America/Edmonton'};
export async function sess(key='admin', wp=HD, tz='America/Edmonton'){ CUR={wp,tz}; const l=await login(key); S=l.sessCookie; const c=await changeLocation(S, wp, tz); return {status:l.status, loc:c.status, user:l.data}; }
export async function call(method, path, body){ let r=await api(S, method, path, body); if(r.status===401||r.status===409){ await sess('admin',CUR.wp,CUR.tz); r=await api(S, method, path, body);} return r; }
export function must(r, label){ if(r.status>=300) { throw new Error(label+' -> '+r.status+' '+JSON.stringify(r.body).slice(0,600)); } return r.body; }
// impersonate: POST switch-user and adopt any rotated PHPSESSID
export async function switchUser(userId){
  const r=await fetch('https://api.staging.shopview.com/api/switch-user',{method:'POST',redirect:'manual',headers:{Cookie:S,'Content-Type':'application/json',Accept:'application/json',Origin:'https://app.staging.shopview.com',Referer:'https://app.staging.shopview.com/','User-Agent':'Mozilla/5.0'},body:JSON.stringify({user_id:userId})});
  const sc=r.headers.get('set-cookie')||''; const m=sc.match(/PHPSESSID=(?!deleted)([^;]+)/); if(m){ S=S.split('; ').filter(p=>!p.startsWith('PHPSESSID=')).concat('PHPSESSID='+m[1]).join('; '); }
  return {status:r.status, rotated:!!m};
}
export async function raw(method,path,body){ return api(S,method,path,body); }

export function curWp(){ return CUR.wp; }
